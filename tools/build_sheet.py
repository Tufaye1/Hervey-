"""Merge lead JSON files, score, dedupe, and build the TRUMAN acquisition spreadsheet.

Usage: python3 tools/build_sheet.py <leads_dir> <outreach.json> <out_dir>
"""
import csv
import json
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

LEADS_DIR, OUTREACH, OUT_DIR = (Path(p) for p in sys.argv[1:4])
OVERRIDES = Path(__file__).with_name("overrides.json")

COLUMNS = [
    "Lead ID", "Company name", "Website", "Industry", "Country", "Company size",
    "Funding or revenue information", "Decision-maker name", "Job title",
    "LinkedIn profile", "Public business email", "Alternative contact channel",
    "Buying signal", "Buying signal date", "Evidence URL", "Identified business problem",
    "Recommended TRUMAN service", "Proposed offer", "Estimated deal value (USD)",
    "Budget confidence", "Lead score", "Priority", "Personalized opening line",
    "Outreach email", "LinkedIn message", "Follow-up message", "Outreach status",
    "Next action", "Notes", "Segment", "Score breakdown", "Contact verification",
]

CAPS = {"intent": 30, "fit": 20, "budget": 20, "access": 15, "timing": 10, "partnership": 5}


def norm(name):
    return re.sub(r"[^a-z0-9]", "", (name or "").lower().replace("ltd", "").replace("inc", ""))


def priority(score):
    if score >= 85:
        return "Hot"
    if score >= 70:
        return "High priority"
    if score >= 50:
        return "Nurture"
    return "Low priority"


def contact_verification(r):
    parts = []
    parts.append("Decision-maker named in public source" if r.get("decision_maker") and not r["decision_maker"].lower().startswith(("unknown", "n/a", "role")) else "Decision-maker NOT identified")
    parts.append("LinkedIn URL seen in search results" if r.get("linkedin") else "No LinkedIn URL verified")
    parts.append("Email seen in public source" if r.get("public_email") else "No public email verified - do not guess")
    return "; ".join(parts)


def load():
    rows = []
    for f in sorted(LEADS_DIR.glob("*.json")):
        try:
            data = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            print(f"!! could not parse {f}: {e}")
            continue
        for r in data:
            r["_file"] = f.stem
            rows.append(r)
    return rows


def main():
    rows = load()
    olist = json.loads(OUTREACH.read_text()) if OUTREACH.exists() else []
    outreach = {norm(o["company"]): o for o in olist}
    ov = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    ov = {norm(k): v for k, v in ov.items()}
    dmp_path = LEADS_DIR.parent / "dm_patch.json"
    dmp = {norm(k): v for k, v in json.loads(dmp_path.read_text()).items()} if dmp_path.exists() else {}
    seen = {}
    for r in rows:
        pt = dmp.get(norm(r.get("company")))
        if pt:
            for k in ("decision_maker", "title", "linkedin", "website", "public_email"):
                if pt.get(k) and (not r.get(k) or k in ("decision_maker", "title") and any(w in (r.get("decision_maker") or "").lower() for w in ("not ", "role", "unknown", "surname"))):
                    r[k] = pt[k]
            r["notes"] = (r.get("notes") or "") + f" | DM lookup ({pt.get('confidence','')}): {pt.get('source_url','')}"
        o_ = ov.get(norm(r.get("company")))
        if o_:
            if o_.get("drop"):
                continue
            for k, d in (o_.get("score_delta") or {}).items():
                r.setdefault("scores", {})[k] = max(0, int(r["scores"].get(k, 0) or 0) + d)
            for k, v in (o_.get("set") or {}).items():
                r[k] = v
            if o_.get("note"):
                r["notes"] = (r.get("notes") or "") + " | REVIEW: " + o_["note"]
        s = r.get("scores") or {}
        score = sum(min(int(s.get(k, 0) or 0), cap) for k, cap in CAPS.items())
        r["_score"] = score
        key = norm(r.get("company"))
        if not key:
            continue
        if key in seen:
            prev = seen[key]
            keep, drop = (r, prev) if score > prev["_score"] else (prev, r)
            keep["notes"] = (keep.get("notes") or "") + f" | Also found in {drop['_file']} research: {drop.get('buying_signal','')} ({drop.get('evidence_url','')})"
            seen[key] = keep
        else:
            seen[key] = r
    leads = sorted(seen.values(), key=lambda r: (-r["_score"], r.get("company", "")))

    out = []
    for i, r in enumerate(leads, 1):
        lid = f"TR-{i:03d}"
        s = r.get("scores") or {}
        o = outreach.get(norm(r.get("company")), {})
        templated = not o
        opener = o.get("opener") or (f"[Template - verify first] {r.get('observation','')}" if r.get("observation") else "")
        email = f"Subject: {o['subject']}\n\n{o['email']}" if o else ""
        li = f"CONNECT: {o['li_connect']}\n\nDM: {o['li_dm']}" if o else ""
        fu = f"FOLLOW-UP 1: {o['followup1']}\n\nFOLLOW-UP 2: {o['followup2']}" if o else ""
        if templated:
            status = "Not contacted - research only"
            nxt = "Verify signal + find contact, then personalize (score <70: nurture)" if r["_score"] < 70 else "Personalize outreach using opener; verify contact"
        else:
            status = "Draft ready - NOT sent"
            nxt = "Founder review, then send. " + o.get("next_action", "")
        out.append({
            "Lead ID": lid,
            "_rank": o.get("rank", 999),
            "Company name": r.get("company", ""),
            "Website": r.get("website", ""),
            "Industry": r.get("industry", ""),
            "Country": r.get("country", ""),
            "Company size": r.get("company_size", ""),
            "Funding or revenue information": r.get("funding_or_revenue", ""),
            "Decision-maker name": r.get("decision_maker", ""),
            "Job title": r.get("title", ""),
            "LinkedIn profile": r.get("linkedin", ""),
            "Public business email": r.get("public_email", ""),
            "Alternative contact channel": r.get("alt_contact", ""),
            "Buying signal": r.get("buying_signal", ""),
            "Buying signal date": r.get("signal_date", ""),
            "Evidence URL": r.get("evidence_url", ""),
            "Identified business problem": r.get("problem", ""),
            "Recommended TRUMAN service": r.get("service", ""),
            "Proposed offer": r.get("offer", ""),
            "Estimated deal value (USD)": r.get("deal_value_usd", ""),
            "Budget confidence": r.get("budget_confidence", ""),
            "Lead score": r["_score"],
            "Priority": priority(r["_score"]),
            "Personalized opening line": opener,
            "Outreach email": email,
            "LinkedIn message": li,
            "Follow-up message": fu,
            "Outreach status": status,
            "Next action": nxt,
            "Notes": r.get("notes", ""),
            "Segment": r.get("segment", ""),
            "Score breakdown": " / ".join(f"{k} {min(int(s.get(k,0) or 0),c)}/{c}" for k, c in CAPS.items()),
            "Contact verification": contact_verification(r),
        })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "leads_scored.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    with open(OUT_DIR / "TRUMAN_Customer_Acquisition_Engine.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)

    wb = Workbook()
    ws = wb.active
    ws.title = "Pipeline"
    write_table(ws, COLUMNS, out)
    dv = DataValidation(type="list", formula1='"Not contacted - research only,Draft ready - NOT sent,Sent,Replied,Call booked,Proposal sent,Won,Lost,Nurture"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"AA2:AA{len(out)+1}")

    top = sorted([r for r in out if r["Outreach email"]], key=lambda r: r["_rank"])[:20]
    ws2 = wb.create_sheet("Top 20")
    write_table(ws2, COLUMNS, top)

    seg = wb.create_sheet("Summary")
    seg.append(["Metric", "Value"])
    seg.append(["Total companies (deduped)", len(out)])
    for p in ["Hot", "High priority", "Nurture", "Low priority"]:
        seg.append([f"Priority: {p}", sum(1 for r in out if r["Priority"] == p)])
    seg.append(["With dated buying signal + evidence URL", sum(1 for r in out if r["Evidence URL"] and r["Buying signal date"])])
    seg.append(["With named decision-maker", sum(1 for r in out if "NOT identified" not in r["Contact verification"])])
    seg.append(["With verified public email", sum(1 for r in out if r["Public business email"])])
    seg.append(["With LinkedIn URL", sum(1 for r in out if r["LinkedIn profile"])])
    seg.append(["Personalized drafts ready", len(top)])
    seg.append(["Pipeline value, score>=70 (USD, est.)", sum(int(r["Estimated deal value (USD)"] or 0) for r in out if r["Lead score"] >= 70)])
    seg.append([])
    seg.append(["Segment", "Count"])
    counts = {}
    for r in out:
        counts[r["Segment"]] = counts.get(r["Segment"], 0) + 1
    for k, v in sorted(counts.items(), key=lambda x: -x[1]):
        seg.append([k, v])
    seg.column_dimensions["A"].width = 45
    seg.column_dimensions["B"].width = 18
    for c in seg[1]:
        c.font = Font(bold=True)

    sc = wb.create_sheet("Scoring model")
    for row in [
        ["Criterion", "Max points", "How to score"],
        ["Immediate buying intent", 30, "30 = explicit public request for agency/partner/RFP; 18-24 = funding + hiring for the exact role; 12-18 = funding or launch only"],
        ["Service compatibility", 20, "How directly the need maps to a TRUMAN lead offer"],
        ["Budget capacity", 20, "Funding raised / revenue / stated budget vs $12k floor"],
        ["Decision-maker accessibility", 15, "Named founder/exec + public channel = high; unknown contact = low"],
        ["Timing and urgency", 10, "Signal in last 30 days, deadline, launch date"],
        ["Long-term partnership potential", 5, "Retainer / repeat-work likelihood"],
        [],
        ["85-100", "Hot lead"], ["70-84", "High priority"], ["50-69", "Nurture"], ["<50", "Low priority"],
        [],
        ["Note", "Scores were assigned by research agents from public search results only (company websites could not be opened from this session). Treat as provisional; re-score after verifying."],
    ]:
        sc.append(row)
    sc.column_dimensions["A"].width = 32
    sc.column_dimensions["C"].width = 110
    for c in sc[1]:
        c.font = Font(bold=True)

    ft = wb.create_sheet("Funnel tracker")
    ft.append(["Week starting", "Qualified prospects", "Touches sent", "Conversations (replies)", "Discovery calls", "Proposals", "Paying customers", "Revenue won (USD)", "Notes"])
    for wk in ["2026-12-19", "2026-12-28", "2027-01-04", "2027-01-11", "2027-01-18", "2027-01-25"]:
        ft.append([wk])
    for i in range(1, 10):
        ft.column_dimensions[get_column_letter(i)].width = 20
    for c in ft[1]:
        c.font = Font(bold=True)

    wb.move_sheet("Summary", offset=-2)
    wb.save(OUT_DIR / "TRUMAN_Customer_Acquisition_Engine.xlsx")
    print(f"leads={len(out)} top20={len(top)}")
    for r in out[:40]:
        print(r["Lead ID"], r["Lead score"], r["Priority"], "|", r["Company name"], "|", r["Country"], "|", r["Segment"], "|", r["Decision-maker name"])


def write_table(ws, cols, rows):
    ws.append(cols)
    hdr = PatternFill("solid", fgColor="1F2937")
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = hdr
        c.alignment = Alignment(wrap_text=True, vertical="top")
    fills = {"Hot": "FEE2E2", "High priority": "FEF3C7", "Nurture": "E0F2FE", "Low priority": "F3F4F6"}
    for r in rows:
        ws.append([r[c] for c in cols])
        pr = ws.cell(row=ws.max_row, column=cols.index("Priority") + 1)
        pr.fill = PatternFill("solid", fgColor=fills.get(r["Priority"], "FFFFFF"))
    widths = {"Lead ID": 9, "Company name": 24, "Buying signal": 50, "Identified business problem": 45, "Personalized opening line": 50,
              "Outreach email": 70, "LinkedIn message": 50, "Follow-up message": 50, "Notes": 60, "Evidence URL": 40}
    for i, c in enumerate(cols, 1):
        ws.column_dimensions[get_column_letter(i)].width = widths.get(c, 18)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the pipeline: one stage per row, checkers beside their stage, panel at the end.
Edit the STAGES list and re-run: python3 make_pipeline_svg.py > pipeline.svg"""
STAGES = [
    ("1", "Envelope", "the entry interview, the branch, the depth tier",
     ["profile.py --check"]),
    ("2", "Question", "interview-me, brainstorming, hypothesis-generation",
     ["research-question-audit"]),
    ("3", "Prior art", "originality check, literature review, gap finder",
     ["citation-audit", "citation-forensics"]),
    ("4", "Design", "metric-choice, experimental-design, power-analysis",
     ["data-leakage-audit"]),
    ("5", "Run", "launch, tracking, cluster runs, reproducible envs",
     ["experiment-audit", "baseline-comparison-audit", "experiment-forensics"]),
    ("6", "Analysis", "statistics, interpret-results, evidence-ledger",
     ["number-audit", "figure-check", "consistency-audit"]),
    ("7", "Write", "scientific-writing, abstract, related work, polish",
     ["slop-scan", "repro-check", "verify-claims"]),
    ("8", "Review panel", "eight reviewers and a decision seat",
     []),
    ("9", "Ship", "venue, page limit, camera-ready, artefacts",
     ["preflight", "preflight-check"]),
]
SEATS = ["section", "statistics", "novelty", "reproducibility", "figures", "citations", "writing", "decision"]
INK, MUTED, LINE, FILL, ACCENT, PANEL, PANEL_LINE = "#0f172a", "#64748b", "#cbd5e1", "#f8fafc", "#b45309", "#eef2ff", "#c7d2fe"
W, TOP, ROW, BOXW, BOXH = 820, 30, 88, 360, 62
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{{H}}" viewBox="0 0 {W} {{H}}" '
       'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">']
body = []
y = TOP
for i, (num, title, sub, checks) in enumerate(STAGES):
    body.append(f'<rect x="30" y="{y}" width="{BOXW}" height="{BOXH}" rx="9" fill="{FILL}" stroke="{LINE}"/>')
    body.append(f'<circle cx="58" cy="{y+BOXH/2}" r="13" fill="{INK}"/>')
    body.append(f'<text x="58" y="{y+BOXH/2+4.5}" text-anchor="middle" font-size="12.5" font-weight="600" fill="#ffffff">{num}</text>')
    body.append(f'<text x="82" y="{y+26}" font-size="15" font-weight="650" fill="{INK}">{title}</text>')
    body.append(f'<text x="82" y="{y+45}" font-size="10.8" fill="{MUTED}">{sub}</text>')
    body.append(f'<line x1="{30+BOXW}" y1="{y+BOXH/2}" x2="{30+BOXW+18}" y2="{y+BOXH/2}" stroke="{LINE}" stroke-dasharray="3 3"/>')
    for j, c in enumerate(checks):
        body.append(f'<text x="{30+BOXW+26}" y="{y+BOXH/2-4+j*15}" font-size="11.2" fill="{ACCENT}">{c}</text>')
    nxt = y + BOXH
    if num == "8":
        # the panel: eight seats and a decision, in the row itself
        nxt += 8
        body.append(f'<rect x="30" y="{nxt}" width="{W-60}" height="42" rx="8" fill="{PANEL}" stroke="{PANEL_LINE}"/>')
        x = 42
        for s in SEATS:
            w = 12 + len(s) * 6.1
            fill = "#4338ca" if s == "decision" else "#ffffff"
            stroke = "#4338ca"
            body.append(f'<rect x="{x:.0f}" y="{nxt+9}" width="{w:.0f}" height="24" rx="12" fill="{fill}" stroke="{stroke}"/>')
            body.append(f'<text x="{x+w/2:.0f}" y="{nxt+25}" text-anchor="middle" font-size="10.6" '
                        f'fill="{"#ffffff" if s=="decision" else "#3730a3"}">{s}</text>')
            x += w + 8
        nxt += 42
    if i < len(STAGES) - 1:
        next_top = y + ROW + (50 if num == "8" else 0)
        body.append(f'<line x1="210" y1="{nxt}" x2="210" y2="{next_top-7}" stroke="{INK}" stroke-width="1.4"/>')
        body.append(f'<path d="M206 {next_top-13} L210 {next_top-6} L214 {next_top-13}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    y += ROW + (50 if num == "8" else 0)
H = y + 18
body.append(f'<text x="30" y="{H-6}" font-size="10.5" fill="{MUTED}">Every stage has a doer and a checker. A number in the paper that cannot be traced to results, runs or a table is a bug.</text>')
svg = "\n".join(out).replace("{H}", str(H)) + "\n" + "\n".join(body) + "\n</svg>\n"
print(svg)

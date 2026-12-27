"""Draws the factory graph: python3 assets/draw_graph.py writes assets/factory.svg"""
from html import escape
from pathlib import Path

INK, GREY = "#1c2333", "#667085"
KINDS = {  # fill, stroke
    "agent": ("#f1eafe", "#7c3aed"),
    "check": ("#e5f0ff", "#2563eb"),
    "human": ("#ffe8e6", "#d92d20"),
    "place": ("#e4f7ec", "#079455"),
    "plain": ("#ffffff", "#98a2b3"),
}
out = []


def text(x, y, value, size=15, color=INK, weight=400, anchor="middle"):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" '
               f'text-anchor="{anchor}">{escape(value)}</text>')


def box(x, y, w, h, kind, title, *lines):
    fill, stroke = KINDS[kind]
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    top = y + (h - 21 * len(lines)) / 2 + 6
    text(x + w / 2, top, title, 18, stroke if kind != "plain" else INK, 700)
    for i, line in enumerate(lines):
        text(x + w / 2, top + 22 + 21 * i, line, 14.5)


def arrow(points, label="", at=None, color=INK, dashed=False):
    path = "M" + " L".join(f"{x} {y}" for x, y in points)
    dash = ' stroke-dasharray="7 6"' if dashed else ""
    head = {INK: "ink", "#d92d20": "red", "#079455": "green", GREY: "grey"}[color]
    out.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2.2"{dash} marker-end="url(#{head})"/>')
    if label:
        text(*at, label, 14.5, color, 600)


# Row 1, left to right
box(60, 170, 170, 130, "plain", "Reports", "Slack, Sentry,", "users, developers")
box(290, 170, 210, 130, "agent", "1. Triage agent", "real or not?", "drops duplicates")
box(560, 170, 230, 130, "agent", "2. Refinement agent", "scope, size, priority,", "acceptance criteria")
box(850, 170, 200, 130, "check", "3. Prioritizer", "most urgent first")
box(1110, 170, 250, 130, "agent", "4. Implementer x N", "CLAUDE.md, skills, MCP", "own worktree each")
for a, b in ((230, 290), (500, 560), (790, 850), (1050, 1110)):
    arrow([(a, 235), (b - 3, 235)])
box(870, 62, 160, 54, "human", "Kill switch")
arrow([(950, 116), (950, 167)], color="#d92d20")

# Row 2, right to left
box(790, 400, 570, 130, "check", "5. Quality pipeline",
    "lint and types, complexity, duplicates, dead code,", "end to end tests, before and after screenshots")
box(510, 400, 190, 130, "plain", "6. Pull request", "small, with proof")
box(170, 400, 250, 130, "agent", "7. AI reviewer", "architecture, shortcuts,", "redundant state")
arrow([(1180, 300), (1180, 397)])
arrow([(1310, 400), (1310, 303)], "failed: try again", (1385, 356), "#d92d20", True)
arrow([(1360, 465), (1425, 465), (1425, 512)], color="#d92d20", dashed=True)
box(1385, 515, 110, 64, "human", "Engineer", "3 fails")
arrow([(790, 465), (703, 465)])
arrow([(510, 465), (423, 465)])

# Row 3, left to right
out.append('<path d="M295 595 L395 660 L295 725 L195 660 Z" fill="#fff" stroke="#1c2333" stroke-width="2"/>')
text(295, 657, "Blast", 17, INK, 700)
text(295, 677, "radius?", 17, INK, 700)
arrow([(295, 530), (295, 592)])
box(570, 605, 200, 110, "place", "8. Staging", "critical tests")
box(840, 605, 210, 110, "agent", "9. QA agent", "acts like a customer")
box(1120, 605, 220, 110, "place", "10. Production", "ticket closed")
arrow([(395, 660), (567, 660)], "low: auto merge", (480, 648), "#079455")
arrow([(770, 660), (837, 660)])
arrow([(1050, 660), (1117, 660)])
arrow([(295, 725), (295, 797)], "high", (322, 765), "#d92d20")
box(180, 800, 230, 100, "check", "Rules proof", "e.g. never pay twice")
box(490, 800, 200, 100, "human", "Engineer review", "approves or rejects")
arrow([(410, 850), (487, 850)])
arrow([(670, 800), (670, 718)])
box(1120, 800, 220, 100, "check", "Observability", "where do bugs cluster?")
arrow([(1230, 715), (1230, 797)])
arrow([(1230, 900), (1230, 950), (30, 950), (30, 235), (57, 235)], "feedback loop: production problems come back as new reports", (760, 940), GREY, True)

text(60, 70, "The agentic software factory", 34, INK, 800, "start")
for i, (kind, name) in enumerate((("agent", "AI agent"), ("check", "Fixed check"), ("human", "Human"), ("place", "Environment"))):
    x = 62 + i * 150
    out.append(f'<rect x="{x}" y="97" width="18" height="18" rx="5" fill="{KINDS[kind][0]}" stroke="{KINDS[kind][1]}" stroke-width="2"/>')
    text(x + 27, 111, name, 15, GREY, 500, "start")

heads = "".join(
    f'<marker id="{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
    for n, c in (("ink", INK), ("red", "#d92d20"), ("green", "#079455"), ("grey", GREY)))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1520 990" font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif" '
       f'role="img" aria-label="The agentic software factory, from bug report to production"><defs>{heads}</defs>'
       f'<rect width="1520" height="990" rx="20" fill="#fbfbfd"/>{"".join(out)}</svg>\n')
Path(__file__).with_name("factory.svg").write_text(svg)

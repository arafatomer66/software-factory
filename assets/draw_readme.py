"""Draws the README banner and terminal: python3 assets/draw_readme.py"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
SANS = "Inter, Segoe UI, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BG, WHITE, SOFT = "#0d1020", "#f5f6ff", "#a3a9c7"
PURPLE, BLUE, RED, GREEN = "#a78bfa", "#60a5fa", "#fb8b84", "#4ade80"


def text(x, y, value, size, color=WHITE, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(value)}</text>'


def save(name, width, height, label, font, body, background=BG):
    (HERE / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="{font}" role="img" '
        f'aria-label="{escape(label)}"><rect width="{width}" height="{height}" rx="22" fill="{background}"/>{"".join(body)}</svg>\n')


def banner():
    body = [
        '<defs><radialGradient id="g" cx="82%" cy="10%" r="75%"><stop offset="0" stop-color="#4c2fb0" stop-opacity=".55"/>'
        '<stop offset="1" stop-color="#0d1020" stop-opacity="0"/></radialGradient></defs>'
        '<rect width="1280" height="440" rx="22" fill="url(#g)"/>',
        text(70, 132, "Software Factory", 72, weight=800, extra='letter-spacing="-2"'),
        text(72, 184, "How to set one up in your company", 30, SOFT),
        text(72, 222, "Agents do the repeat work, checks catch the mistakes, your people approve the risky parts.", 20, SOFT),
    ]
    stations = [("Triage", PURPLE), ("Ticket", PURPLE), ("Code", PURPLE), ("Checks", BLUE), ("Review", PURPLE),
                ("Engineer", RED), ("Staging", GREEN), ("Released", GREEN)]
    step, y = 145, 335
    body.append(f'<path d="M92 {y}H{92 + step * 7}" stroke="#3a4066" stroke-width="3"/>')
    for i, (name, color) in enumerate(stations):
        x = 92 + step * i
        body.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{BG}" stroke="{color}" stroke-width="3"/>'
                    f'<circle cx="{x}" cy="{y}" r="7" fill="{color}"/>')
        body.append(text(x, y + 52, name, 18, weight=600, extra='text-anchor="middle"'))
    save("banner.svg", 1280, 440, "Software Factory. How to set one up in your company.", SANS, body)


def terminal():
    lines = [
        ("$ python3 -m factory demo", WHITE),
        ("", WHITE),
        ("T-002  triage    duplicate. Same missing zero as T-001.", SOFT),
        ("T-003  triage    not_a_bug. A color preference.", SOFT),
        ("T-005  quality   attempt 1 all checks passed", GREEN),
        ("T-005  rules     Rule holds in all 1000 cases", GREEN),
        ("T-005  review    waiting for an engineer", PURPLE),
        ("T-006  quality   attempt 1 failed. test also passes on the old code", RED),
        ("T-006  quality   attempt 2 failed. exact_tax is never used, delete it", RED),
        ("T-006  quality   attempt 3 failed. protected file changed, undo it", RED),
        ("T-006  escalate  stuck after 3 attempts", PURPLE),
        ("T-001  staging   all checks passed", GREEN),
        ("T-001  release   merged to main, ticket closed", GREEN),
    ]
    body = [f'<circle cx="{34 + 24 * i}" cy="32" r="7" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840"))]
    body += [text(32, 82 + 29 * i, value, 17.5, color, extra='xml:space="preserve"') for i, (value, color) in enumerate(lines)]
    save("terminal.svg", 960, 460, "The demo running in a terminal, shortened", MONO, body)


banner()
terminal()


def cost():
    """Grouped bars from cost-run.json, two real runs over the same six reports."""
    run = json.loads((HERE / "cost-run.json").read_text())["cost_usd"]
    mixed, opus = run["mixed"], run["opus"]
    total, total_opus = sum(mixed.values()), sum(opus.values())
    ink, grey, blue, orange = "#191919", "#666666", "#257de0", "#f47230"
    body = [
        text(40, 56, f"Mixed models cost {1 - total / total_opus:.0%} less, with the same result", 25, ink, 700),
        text(40, 84, "Agent cost by job for the six demo reports, one run each, at API prices", 15.5, grey),
    ]
    for x, color, name in ((40, blue, f"Mixed models, ${total:.2f} in total"), (310, orange, f"Opus for everything, ${total_opus:.2f} in total")):
        body.append(f'<rect x="{x}" y="105" width="13" height="13" rx="3" fill="{color}"/>' + text(x + 21, 117, name, 15, ink, 600))
    scale, left = 640 / max([*mixed.values(), *opus.values()]), 190
    jobs = [("triage", "Triage", "Haiku"), ("refine", "Tickets", "Sonnet"), ("implement", "Code", "Opus"),
            ("review", "Review", "Opus"), ("qa", "QA", "Sonnet")]
    for i, (key, name, model) in enumerate(jobs):
        y = 146 + 62 * i
        body.append(text(left - 16, y + 18, name, 16, ink, 600, 'text-anchor="end"'))
        body.append(text(left - 16, y + 37, f"mixed: {model}", 13, grey, extra='text-anchor="end"'))
        for value, color, top in ((mixed[key], blue, y), (opus[key], orange, y + 22)):
            w = max(value * scale, 2)
            r = min(4, w / 2)
            body.append(f'<path d="M{left} {top}h{w - r:.1f}q{r} 0 {r} {r}v{20 - 2 * r}q0 {r} -{r} {r}h-{w - r:.1f}z" fill="{color}"/>')
            label = f"${value:.2f}" if value >= 0.01 else "under $0.01"
            body.append(text(round(left + w + 9), top + 15, label, 14, ink))
    body.append(f'<path d="M{left} 138V440" stroke="#c2c2c2"/>')
    save("cost.svg", 960, 470, f"Mixed models cost ${total:.2f} and Opus for everything ${total_opus:.2f} for six reports", SANS, body, "#fbfbfd")


cost()

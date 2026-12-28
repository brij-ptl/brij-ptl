"""Generates original AI Systems Laboratory SVG assets for the GitHub profile README.

Pure Python standard library — zero external dependencies.
All SVGs are GitHub-compatible, dark-theme ready, and readable with animations paused.
"""
import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

BG = "#07090f"
PANEL = "#0b101b"
BORDER = "#1e293b"
GRID = "#111827"
CYAN = "#00e5ff"
BLUE = "#3b82f6"
VIOLET = "#8b5cf6"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
DIM = "#64748b"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def corner_brackets(w: int, h: int, pad: int = 14, arm: int = 16, col: str = CYAN) -> str:
    x0, y0, x1, y1 = pad, pad, w - pad, h - pad
    return (
        f'<g fill="none" stroke="{col}" stroke-opacity="0.65" stroke-width="1.4">'
        f'<path d="M{x0} {y0+arm}V{y0}H{x0+arm}"/>'
        f'<path d="M{x1-arm} {y0}H{x1}V{y0+arm}"/>'
        f'<path d="M{x0} {y1-arm}V{y1}H{x0+arm}"/>'
        f'<path d="M{x1-arm} {y1}H{x1}V{y1-arm}"/>'
        f'</g>'
    )


def build_neural_sphere(cx: float, cy: float, R: float, n_pts: int = 44, frames: int = 24, seconds: int = 28) -> str:
    pts = []
    for i in range(n_pts):
        y = 1 - 2 * (i + 0.5) / n_pts
        r = math.sqrt(max(0.0, 1 - y * y))
        a = i * math.pi * (3 - math.sqrt(5))
        pts.append((r * math.cos(a), y, r * math.sin(a)))

    edge_set = set()
    for i in range(n_pts):
        nearest = sorted(range(n_pts), key=lambda k: math.dist(pts[i], pts[k]))[1:4]
        for j in nearest:
            edge_set.add(tuple(sorted((i, j))))
    edges = sorted(edge_set)

    def proj(p, angle):
        x, y, z = p
        x, z = x * math.cos(angle) + z * math.sin(angle), -x * math.sin(angle) + z * math.cos(angle)
        tilt = 0.34
        y, z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
        k = 3.1 / (3.1 - z)
        return cx + x * R * k, cy + y * R * k, (z + 1) / 2

    all_frames = [[proj(p, 2 * math.pi * f / frames) for p in pts] for f in range(frames + 1)]

    def animate(attr: str, vals: list[str]) -> str:
        return f'<animate attributeName="{attr}" dur="{seconds}s" repeatCount="indefinite" values="{";".join(vals)}"/>'

    def edge_paths(subset):
        return ["".join(f"M{fr[i][0]:.1f} {fr[i][1]:.1f}L{fr[j][0]:.1f} {fr[j][1]:.1f}" for i, j in subset) for fr in all_frames]

    all_d = edge_paths(edges)
    pulse_d = edge_paths(edges[::6])

    parts = [
        f'<circle cx="{cx}" cy="{cy}" r="{R*1.45:.1f}" fill="url(#sphereGlow)"/>',
        # Outer measurement ring with ticks
        f'<circle cx="{cx}" cy="{cy}" r="{R*1.26:.1f}" fill="none" stroke="{BORDER}" stroke-width="1" stroke-dasharray="3 7"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{R*1.08:.1f}" fill="none" stroke="{BLUE}" stroke-opacity="0.22" stroke-width="0.9"/>',
        # Core lattice
        f'<circle cx="{cx}" cy="{cy}" r="{R*0.36:.1f}" fill="none" stroke="{CYAN}" stroke-opacity="0.32" stroke-width="1"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{R*0.12:.1f}" fill="{CYAN}" fill-opacity="0.55"/>',
        # Mesh edges
        f'<path fill="none" stroke="{BLUE}" stroke-opacity="0.24" stroke-width="0.95" d="{all_d[0]}">{animate("d", all_d)}</path>',
        # Travelling signal pulses
        f'<path fill="none" stroke="{CYAN}" stroke-opacity="0.85" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="8 86" d="{pulse_d[0]}">'
        f'{animate("d", pulse_d)}'
        f'<animate attributeName="stroke-dashoffset" from="94" to="0" dur="3.2s" repeatCount="indefinite"/></path>',
    ]

    # Nodes with varied sizes and depth opacity
    for i in range(n_pts):
        xs = [f"{fr[i][0]:.1f}" for fr in all_frames]
        ys = [f"{fr[i][1]:.1f}" for fr in all_frames]
        base_r = 2.6 if i % 7 == 0 else (1.9 if i % 3 == 0 else 1.2)
        rs = [f"{base_r * (0.7 + 0.75 * fr[i][2]):.1f}" for fr in all_frames]
        ops = [f"{0.22 + 0.78 * max(0.0, min(1.0, fr[i][2])):.2f}" for fr in all_frames]
        col = VIOLET if i % 7 == 0 else (CYAN if i % 2 == 0 else BLUE)
        parts.append(
            f'<circle fill="{col}" cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" opacity="{ops[0]}">'
            + animate("cx", xs)
            + animate("cy", ys)
            + animate("r", rs)
            + animate("opacity", ops)
            + "</circle>"
        )

    # Orbital telemetry rings
    for rx, ry, rot, col, dur in ((1.38, 0.36, -16, CYAN, 10), (1.28, 0.48, 28, VIOLET, 14)):
        a, b = R * rx, R * ry
        d = f"M{cx-a:.1f} {cy}a{a:.1f} {b:.1f} 0 1 0 {2*a:.1f} 0a{a:.1f} {b:.1f} 0 1 0 {-2*a:.1f} 0"
        parts.append(
            f'<g transform="rotate({rot} {cx} {cy})">'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="0.24" stroke-width="0.9"/>'
            f'<circle r="2.8" fill="{col}"><animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></circle>'
            f'</g>'
        )

    return "".join(parts)


def build_hero_desktop() -> None:
    w, h = 1200, 390
    traces = (
        f'<g fill="none" stroke="{CYAN}" stroke-opacity="0.11" stroke-width="1">'
        f'<path d="M58 318H310L342 286H520"/>'
        f'<path d="M58 334H260L284 358H620"/>'
        f'<path d="M620 74H710L736 100"/>'
        f'<circle cx="520" cy="286" r="3" fill="{CYAN}" fill-opacity="0.35"/>'
        f'<circle cx="620" cy="358" r="2.5" fill="{VIOLET}" fill-opacity="0.45"/>'
        f'<circle cx="620" cy="74" r="2.5" fill="{BLUE}" fill-opacity="0.45"/>'
        f'</g>'
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Brij Patel — AI Engineering &amp; Machine Learning Systems">
  <defs>
    <radialGradient id="sphereGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="{VIOLET}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="leftGlow" cx="15%" cy="45%" r="45%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="labGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M36 0H0V36" fill="none" stroke="#ffffff" stroke-opacity="0.032" stroke-width="1"/>
    </pattern>
    <linearGradient id="accentRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="{BLUE}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frameClip"><rect width="{w}" height="{h}" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#frameClip)">
    <rect width="{w}" height="{h}" fill="{BG}"/>
    <rect width="{w}" height="{h}" fill="url(#labGrid)"/>
    <rect width="{w}" height="{h}" fill="url(#leftGlow)"/>
    <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1"/>
    {traces}
    {corner_brackets(w, h)}

    <!-- Top telemetry strip -->
    <g font-family="{MONO}" font-size="11" letter-spacing="1.4">
      <circle cx="64" cy="48" r="3.5" fill="{CYAN}"/>
      <text x="78" y="52" fill="{CYAN}">AI_SYSTEMS_LAB</text>
      <text x="220" y="52" fill="{DIM}">//</text>
      <text x="244" y="52" fill="{MUTED}">BRIJ-PTL</text>
      <text x="1136" y="52" fill="{DIM}" text-anchor="end">NODE_TOPOLOGY · 44×3</text>
      <line x1="58" y1="68" x2="1142" y2="68" stroke="{BORDER}" stroke-opacity="0.7"/>
    </g>

    <!-- Neural sphere structure -->
    {build_neural_sphere(910, 212, 118, n_pts=44, frames=24, seconds=28)}

    <!-- Identity typography -->
    <text x="58" y="168" font-family="{SANS}" font-size="76" font-weight="700" fill="{TEXT}" letter-spacing="-2">Brij Patel</text>
    <rect x="58" y="188" width="220" height="2" fill="url(#accentRule)"/>
    <text x="58" y="220" font-family="{MONO}" font-size="15" font-weight="500" fill="{CYAN}" letter-spacing="1.1">AI ENGINEERING · MACHINE LEARNING · LLM SYSTEMS</text>
    <text x="58" y="256" font-family="{SANS}" font-size="19" fill="{MUTED}">Building practical intelligent systems — from data pipelines</text>
    <text x="58" y="282" font-family="{SANS}" font-size="19" fill="{MUTED}">and model evaluation to FastAPI services and interfaces.</text>

    <!-- Bottom metadata line -->
    <g font-family="{MONO}" font-size="11" letter-spacing="1">
      <text x="58" y="352" fill="{DIM}">FOCUS</text>
      <text x="114" y="352" fill="{MUTED}">ML · DEEP LEARNING · NLP · TRANSFORMERS · AGENTIC AI</text>
      <text x="1142" y="352" fill="{DIM}" text-anchor="end">GUJARAT, IN</text>
    </g>
  </g>
</svg>'''
    (ASSETS / "hero-lab.svg").write_text(svg, encoding="utf-8")


def build_hero_mobile() -> None:
    w, h = 600, 500
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Brij Patel — AI Engineering &amp; Machine Learning Systems">
  <defs>
    <radialGradient id="sphereGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="{VIOLET}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="labGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.032" stroke-width="1"/>
    </pattern>
    <linearGradient id="accentRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frameClip"><rect width="{w}" height="{h}" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#frameClip)">
    <rect width="{w}" height="{h}" fill="{BG}"/>
    <rect width="{w}" height="{h}" fill="url(#labGrid)"/>
    <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1"/>
    {corner_brackets(w, h, pad=12, arm=14)}

    <g font-family="{MONO}" font-size="10.5" letter-spacing="1.2">
      <circle cx="42" cy="38" r="3" fill="{CYAN}"/>
      <text x="54" y="42" fill="{CYAN}">AI_SYSTEMS_LAB // BRIJ-PTL</text>
      <line x1="36" y1="54" x2="564" y2="54" stroke="{BORDER}" stroke-opacity="0.7"/>
    </g>

    {build_neural_sphere(300, 190, 96, n_pts=34, frames=20, seconds=26)}

    <text x="36" y="368" font-family="{SANS}" font-size="56" font-weight="700" fill="{TEXT}" letter-spacing="-1.5">Brij Patel</text>
    <rect x="36" y="382" width="180" height="2" fill="url(#accentRule)"/>
    <text x="36" y="410" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{CYAN}" letter-spacing="0.8">AI ENGINEERING · ML · LLM SYSTEMS</text>
    <text x="36" y="440" font-family="{SANS}" font-size="16" fill="{MUTED}">Building practical intelligent systems from data</text>
    <text x="36" y="463" font-family="{SANS}" font-size="16" fill="{MUTED}">pipelines and models to APIs and interfaces.</text>
  </g>
</svg>'''
    (ASSETS / "hero-lab-mobile.svg").write_text(svg, encoding="utf-8")


def arch_diagram(filename: str, title: str, subtitle: str, nodes: list[tuple[str, str, str]], accent: str = CYAN) -> None:
    """Renders a clean horizontal dark-lab architecture diagram SVG."""
    w, h = 960, 168
    pad_x = 34
    gap = 28
    n = len(nodes)
    box_w = (w - 2 * pad_x - (n - 1) * gap) / n
    box_h = 74
    box_y = 66

    boxes_svg = []
    for i, (label, sub, col) in enumerate(nodes):
        x = pad_x + i * (box_w + gap)
        boxes_svg.append(
            f'<rect x="{x:.1f}" y="{box_y}" width="{box_w:.1f}" height="{box_h}" rx="8" fill="{PANEL}" stroke="{col}" stroke-opacity="0.48" stroke-width="1.2"/>'
            f'<rect x="{x:.1f}" y="{box_y}" width="{box_w:.1f}" height="3" rx="1.5" fill="{col}" fill-opacity="0.75"/>'
            f'<text x="{x + box_w/2:.1f}" y="{box_y + 32}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{TEXT}" text-anchor="middle">{html.escape(label)}</text>'
            f'<text x="{x + box_w/2:.1f}" y="{box_y + 53}" font-family="{MONO}" font-size="10.2" fill="{MUTED}" text-anchor="middle">{html.escape(sub)}</text>'
        )
        if i < n - 1:
            ax0 = x + box_w + 3
            ax1 = x + box_w + gap - 5
            ay = box_y + box_h / 2
            boxes_svg.append(
                f'<line x1="{ax0:.1f}" y1="{ay:.1f}" x2="{ax1:.1f}" y2="{ay:.1f}" stroke="{accent}" stroke-opacity="0.6" stroke-width="1.4"/>'
                f'<polygon points="{ax1:.1f},{ay-4:.1f} {ax1+6:.1f},{ay:.1f} {ax1:.1f},{ay+4:.1f}" fill="{accent}" fill-opacity="0.75"/>'
            )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
  <rect width="{w}" height="{h}" rx="10" fill="{BG}"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="none" stroke="{BORDER}"/>
  <g font-family="{MONO}" font-size="10.5" letter-spacing="1.2">
    <circle cx="34" cy="28" r="3" fill="{accent}"/>
    <text x="46" y="32" fill="{accent}">{title}</text>
    <text x="{w-34}" y="32" fill="{DIM}" text-anchor="end">{subtitle}</text>
    <line x1="34" y1="45" x2="{w-34}" y2="45" stroke="{BORDER}" stroke-opacity="0.7"/>
  </g>
  {"".join(boxes_svg)}
</svg>'''
    (ASSETS / filename).write_text(svg, encoding="utf-8")


def build_divider_and_footer() -> None:
    # Minimal hairline divider
    div = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 18" width="1200" height="18" aria-hidden="true">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{BORDER}" stop-opacity="1"/>
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.7"/>
      <stop offset="75%" stop-color="{BORDER}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="9" x2="1200" y2="9" stroke="url(#divGrad)" stroke-width="1"/>
  <circle cx="600" cy="9" r="2.5" fill="{CYAN}"/>
</svg>'''
    (ASSETS / "divider-lab.svg").write_text(div, encoding="utf-8")

    # Closing footer bookend
    w, h = 1200, 108
    footer = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Brij Patel — AI Systems Engineering">
  <defs>
    <pattern id="fg" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M36 0H0V36" fill="none" stroke="#ffffff" stroke-opacity="0.025" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="{w}" height="{h}" rx="10" fill="{BG}"/>
  <rect width="{w}" height="{h}" rx="10" fill="url(#fg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="none" stroke="{BORDER}"/>
  {corner_brackets(w, h, pad=10, arm=12)}
  <text x="600" y="48" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{CYAN}" text-anchor="middle">BRIJ PATEL  //  AI SYSTEMS ENGINEERING</text>
  <text x="600" y="72" font-family="{SANS}" font-size="13.5" fill="{MUTED}" text-anchor="middle">Machine Learning  ·  Explainability  ·  Backend Inference  ·  Advancing toward LLMs &amp; Agentic AI</text>
</svg>'''
    (ASSETS / "footer-lab.svg").write_text(footer, encoding="utf-8")


if __name__ == "__main__":
    build_hero_desktop()
    build_hero_mobile()
    arch_diagram(
        "arch-nidaan.svg",
        "NIDAAN+  //  SYSTEM FLOW",
        "3 PUBLIC · 13 SYNTHETIC DEMO MODULES",
        [
            ("Next.js / TS UI", "Dashboard · Admin · History", BLUE),
            ("FastAPI Service", "Auth · Routing · Inference", CYAN),
            ("OCR & Symptom Engine", "Report OCR · Rule Checker", VIOLET),
            ("ML Modules (16)", "scikit-learn Classifiers", CYAN),
            ("Explainability", "SHAP Feature Attributions", BLUE),
        ],
    )
    arch_diagram(
        "arch-medisphere.svg",
        "MEDISPHERE  //  SERVICE SEPARATION",
        "TRAINING PIPELINE WRITTEN · MODELS UNTRAINED",
        [
            ("Next.js Frontend", "Patient & Platform UI", BLUE),
            ("FastAPI Core API", "Booking · Stock · Payments", CYAN),
            ("PostgreSQL 16", "SQLAlchemy · Migrations", BLUE),
            ("AI models/ Suite", "OCR · Training · Eval", VIOLET),
        ],
        accent=VIOLET,
    )
    arch_diagram(
        "arch-credit.svg",
        "FINSPHERE  //  CREDIT SCORING PIPELINE",
        "5,000 SYNTHETIC SAMPLES · 5-TIER RISK",
        [
            ("Synthetic Data", "13 Raw Financial Inputs", BLUE),
            ("Feature Eng.", "+8 Ratios & Scores (21)", CYAN),
            ("Model Selection", "LR · DT · RF · XGBoost", VIOLET),
            ("FastAPI + SQLite", "model.pkl · finsphere.db", CYAN),
            ("Next.js Dashboard", "Scoring & Simulation UI", BLUE),
        ],
    )
    build_divider_and_footer()
    for p in sorted(ASSETS.glob("*.svg")):
        print(f"{p.name}: {p.stat().st_size:,} bytes")

"""Draw the language donut for the profile README.

Shares are bytes of code in public repositories, so stored notebook
outputs and the website template do not swamp the real code:
  R      - SpaCCI (R/) and CRT-power-binary-GLMM
  Python - code cells of the BMI-6334 notebooks (outputs excluded)
  C++    - SpaCCI's Rcpp source (src/)
Update the byte counts below and rerun:  python scripts/make_language_chart.py
"""
import math

LANGS = [("R", 120737 + 40137), ("Python", 106289), ("C++", 16319)]
THEMES = {
    "light": dict(series=["#257de0", "#f47230", "#00b894"], gap="#ffffff", text="#1f2328", sub="#59636e"),
    "dark":  dict(series=["#338ced", "#e76624", "#00a888"], gap="#0d1117", text="#e6edf3", sub="#9198a1"),
}
W, H, CX, CY, RO, RI = 440, 170, 85, 85, 72, 46


def arc(a0, a1):
    """Donut segment path between angles a0 and a1 (radians, 0 = 12 o'clock, clockwise)."""
    def pt(r, a):
        return CX + r * math.sin(a), CY - r * math.cos(a)
    large = 1 if a1 - a0 > math.pi else 0
    (x0, y0), (x1, y1) = pt(RO, a0), pt(RO, a1)
    (x2, y2), (x3, y3) = pt(RI, a1), pt(RI, a0)
    return (f"M{x0:.2f},{y0:.2f} A{RO},{RO} 0 {large} 1 {x1:.2f},{y1:.2f} "
            f"L{x2:.2f},{y2:.2f} A{RI},{RI} 0 {large} 0 {x3:.2f},{y3:.2f} Z")


def svg(theme):
    t = THEMES[theme]
    total = sum(b for _, b in LANGS)
    pct = [round(100 * b / total) for _, b in LANGS]
    pct[0] += 100 - sum(pct)  # make the labels add up to 100
    parts, a = [], 0.0
    for (name, b), color in zip(LANGS, t["series"]):
        a1 = a + 2 * math.pi * b / total
        parts.append(f'<path d="{arc(a, a1)}" fill="{color}" stroke="{t["gap"]}" stroke-width="2" stroke-linejoin="round"><title>{name}: {round(100*b/total)}%</title></path>')
        a = a1
    font = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
           '<title id="t">Languages in my code</title>',
           '<desc id="d">' + ", ".join(f"{n} {p}%" for (n, _), p in zip(LANGS, pct)) + "</desc>",
           *parts,
           f'<text x="{CX}" y="{CY - 2}" text-anchor="middle" font-family="{font}" font-size="13" font-weight="600" fill="{t["text"]}">Code</text>',
           f'<text x="{CX}" y="{CY + 14}" text-anchor="middle" font-family="{font}" font-size="11" fill="{t["sub"]}">by language</text>']
    lx, ly = 190, 48
    out.append(f'<text x="{lx}" y="24" font-family="{font}" font-size="14" font-weight="600" fill="{t["text"]}">Languages in my code</text>')
    for i, ((name, _), p, color) in enumerate(zip(LANGS, pct, t["series"])):
        y = ly + i * 30
        out.append(f'<rect x="{lx}" y="{y - 9}" width="12" height="12" rx="3" fill="{color}"/>')
        out.append(f'<text x="{lx + 20}" y="{y + 1}" font-family="{font}" font-size="14" fill="{t["text"]}">{name}</text>')
        out.append(f'<text x="{lx + 150}" y="{y + 1}" text-anchor="end" font-family="{font}" font-size="14" font-weight="600" fill="{t["text"]}">{p}%</text>')
    out.append(f'<text x="{lx}" y="{ly + 3*30 + 4}" font-family="{font}" font-size="11" fill="{t["sub"]}">Share of code in my public repos</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for theme in THEMES:
        with open(f"assets/languages-{theme}.svg", "w") as f:
            f.write(svg(theme))
    print("wrote assets/languages-light.svg and assets/languages-dark.svg")

"""The Human Balance mark: a balanced figure. A coral head, teal arms held out in a shallow curve, a navy body
standing on one short base. Writes mark.svg, mark-on-dark.svg and mark-white.svg (same shapes, same order, only the
fills change). Run: python3 brands/the-human-balance/assets/make_mark.py

The previous mark, a goniometer, is in previous-goniometer/.
"""
import math
from pathlib import Path

HERE = Path(__file__).parent

HEAD = ((256.0, 118.0), 46.0)                 # centre, radius
ARMS = ((256.0, 40.0), 210.0, 52.0, 222.0, 318.0)   # circle centre, radius, thickness, from and to angle (degrees)
BODY = ((256.0, 236.0), (256.0, 404.0), 62.0)  # top, bottom, thickness
BASE = ((186.0, 446.0), (326.0, 446.0), 34.0)

FILLS = {
    # On light grounds the head is the deeper coral: #FF7759 is 2.4:1 on clinic white, #E8553A is 3.3:1.
    "mark.svg": {"head": "#E8553A", "arms": "#0E7C7B", "body": "#1F2B4A", "base": "#1F2B4A"},
    "mark-on-dark.svg": {"head": "#FF7759", "arms": "#6FD3C9", "body": "#F1F5F6", "base": "#F1F5F6"},
    "mark-white.svg": {"head": "#FFFFFF", "arms": "#FFFFFF", "body": "#FFFFFF", "base": "#FFFFFF"},
}


def pt(c, r, deg):
    a = math.radians(deg)
    return c[0] + r * math.cos(a), c[1] - r * math.sin(a)


def capsule(pid, a, b, t, fill):
    length = math.dist(a, b)
    ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
    return (f'  <rect id="{pid}" x="{a[0] - t / 2:.1f}" y="{a[1] - t / 2:.1f}" width="{length + t:.1f}" height="{t:.1f}" '
            f'rx="{t / 2:.1f}" transform="rotate({-ang:.1f} {a[0]:.1f} {a[1]:.1f})" fill="{fill}"/>')


def arc_band(pid, c, r, t, a0, a1, fill):
    """A band along a circle from angle a0 to a1 (counter-clockwise, degrees), with round ends."""
    ro, ri = r + t / 2, r - t / 2
    large = 1 if (a1 - a0) % 360 > 180 else 0
    o0, o1, i1, i0 = pt(c, ro, a0), pt(c, ro, a1), pt(c, ri, a1), pt(c, ri, a0)
    d = (f"M {o0[0]:.1f} {o0[1]:.1f} A {ro:.1f} {ro:.1f} 0 {large} 0 {o1[0]:.1f} {o1[1]:.1f} "
         f"A {t / 2:.1f} {t / 2:.1f} 0 0 0 {i1[0]:.1f} {i1[1]:.1f} "
         f"A {ri:.1f} {ri:.1f} 0 {large} 1 {i0[0]:.1f} {i0[1]:.1f} "
         f"A {t / 2:.1f} {t / 2:.1f} 0 0 0 {o0[0]:.1f} {o0[1]:.1f} Z")
    return f'  <path id="{pid}" d="{d}" fill="{fill}"/>'


def svg(f):
    (hc, hr), (ac, ar, at, a0, a1), (b0, b1, bt), (g0, g1, gt) = HEAD, ARMS, BODY, BASE
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">',
        f'  <circle id="head" cx="{hc[0]:.1f}" cy="{hc[1]:.1f}" r="{hr:.1f}" fill="{f["head"]}"/>',
        arc_band("arms", ac, ar, at, a0, a1, f["arms"]),
        capsule("body", b0, b1, bt, f["body"]),
        capsule("base", g0, g1, gt, f["base"]),
        "</svg>",
        "",
    ])


if __name__ == "__main__":
    for name, fills in FILLS.items():
        (HERE / name).write_text(svg(fills))
        print("wrote", HERE / name)

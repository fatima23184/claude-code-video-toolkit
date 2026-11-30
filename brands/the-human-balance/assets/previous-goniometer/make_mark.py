"""The Human Balance mark: a goniometer. A teal arm opened 120 degrees from a navy arm, joined at a pivot with a
hole, and a coral pulse balanced in the angle. Writes mark.svg, mark-on-dark.svg and mark-white.svg (same shapes,
same order, only the fills change). Superseded by the balanced figure (2026-11-30); kept for the goniometer ident. Run: python3 brands/the-human-balance/assets/previous-goniometer/make_mark.py
"""
import math
from pathlib import Path

HERE = Path(__file__).parent
T = 64.0                    # arm thickness (round ends)
ARM_LEN = 196.0             # pivot to the centre of each arm's round end
OPEN = 120.0                # degrees the moving arm stands open
PIVOT_R, HOLE_R = 46.0, 15.0
PULSE_R, PULSE_DIST = 30.0, 128.0
SAFE_R = 226.0              # every point within this radius of the centre, so a round avatar cuts nothing


def _place():
    """Pivot position that centres the mark's outline in the 512 box, checked against the circle crop."""
    ends = [(0.0, 0.0), (ARM_LEN, 0.0), (ARM_LEN * math.cos(math.radians(OPEN)), -ARM_LEN * math.sin(math.radians(OPEN)))]
    xs = [x + d for x, _ in ends for d in (-T / 2, T / 2)]
    ys = [y + d for _, y in ends for d in (-T / 2, T / 2)]
    px, py = 256 - (min(xs) + max(xs)) / 2, 256 - (min(ys) + max(ys)) / 2
    far = max(math.hypot(px + x - 256, py + y - 256) + T / 2 for x, y in ends)
    assert far <= SAFE_R, f"mark reaches {far:.0f} px from the centre (limit {SAFE_R})"
    return px, py


P = _place()

FILLS = {
    # On light grounds the pulse is a deeper coral: #FF7759 is 2.4:1 on clinic white, #E8553A is 3.3:1.
    "mark.svg": {"fixed": "#1F2B4A", "moving": "#0E7C7B", "pivot": "#1F2B4A", "pulse": "#E8553A"},
    "mark-on-dark.svg": {"fixed": "#F1F5F6", "moving": "#6FD3C9", "pivot": "#F1F5F6", "pulse": "#FF7759"},
    "mark-white.svg": {"fixed": "#FFFFFF", "moving": "#FFFFFF", "pivot": "#FFFFFF", "pulse": "#FFFFFF"},
}


def arm(pid, angle, length, fill):
    x, y = P[0] - T / 2, P[1] - T / 2
    return (f'  <rect id="{pid}" x="{x:.1f}" y="{y:.1f}" width="{length + T:.1f}" height="{T:.1f}" rx="{T / 2:.1f}" '
            f'transform="rotate({-angle:.1f} {P[0]:.1f} {P[1]:.1f})" fill="{fill}"/>')


def circle_path(cx, cy, r, clockwise):
    sweep = 1 if clockwise else 0
    return (f"M {cx - r:.1f} {cy:.1f} A {r:.1f} {r:.1f} 0 1 {sweep} {cx + r:.1f} {cy:.1f} "
            f"A {r:.1f} {r:.1f} 0 1 {sweep} {cx - r:.1f} {cy:.1f} Z")


def svg(f):
    mid = math.radians(OPEN / 2)
    pulse = (P[0] + PULSE_DIST * math.cos(mid), P[1] - PULSE_DIST * math.sin(mid))
    pivot = circle_path(*P, PIVOT_R, True) + " " + circle_path(*P, HOLE_R, False)
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">',
        arm("fixed-arm", 0, ARM_LEN, f["fixed"]),
        arm("moving-arm", OPEN, ARM_LEN, f["moving"]),
        f'  <path id="pivot" d="{pivot}" fill-rule="evenodd" fill="{f["pivot"]}"/>',
        f'  <circle id="pulse" cx="{pulse[0]:.1f}" cy="{pulse[1]:.1f}" r="{PULSE_R:.1f}" fill="{f["pulse"]}"/>',
        "</svg>",
        "",
    ])


if __name__ == "__main__":
    for name, fills in FILLS.items():
        (HERE / name).write_text(svg(fills))
        print("wrote", HERE / name)

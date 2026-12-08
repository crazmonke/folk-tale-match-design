"""공통 도구: 색, SVG 문서, 그라디언트, 빛/그림자, 한지 질감.

모든 그림은 왼쪽 위에서 빛이 오고, 먹색 외곽선을 써요 (명세서 2절, 5절 A).
"""
import math

INK = "#2E2A27"      # 먹
HANJI = "#F1EAD9"    # 백(한지)
BLUE = "#3E5C76"     # 청
RED = "#B5523B"      # 적
YEL = "#D9A441"      # 황
JADE = "#3F7A5C"     # 옥색(보조 버튼)
GOLD = "#E8B53A"

BLOCK = {
    "red": "#C8352B", "yellow": "#F2C230", "green": "#4E9A3A",
    "blue": "#3A6FD1", "purple": "#8A4FC4",
}


# ---------- 색 ----------
def _rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _hex(r, g, b):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in (r, g, b))


def mix(a, b, t):
    ra, rb = _rgb(a), _rgb(b)
    return _hex(*[x + (y - x) * t for x, y in zip(ra, rb)])


def lighten(c, t):
    return mix(c, "#FFFFFF", t)


def darken(c, t):
    return mix(c, "#000000", t)


def desat(c, t):
    r, g, b = _rgb(c)
    l = 0.3 * r + 0.59 * g + 0.11 * b
    return _hex(r + (l - r) * t, g + (l - g) * t, b + (l - b) * t)


# ---------- 도형 ----------
def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def pts(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def smooth(points, closed=True, t=0.5):
    """점들을 지나는 부드러운 곡선 (Catmull-Rom → 베지어)."""
    n = len(points)
    if n < 3:
        return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in points)
    d = f"M{f(points[0][0])},{f(points[0][1])}"
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = points[(i - 1) % n] if (closed or i > 0) else points[0]
        p1 = points[i]
        p2 = points[(i + 1) % n]
        p3 = points[(i + 2) % n] if (closed or i + 2 < n) else points[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f" C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d + ("Z" if closed else "")


def polar(cx, cy, rfun, n=120, rot=0.0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n + rot
        r = rfun(a)
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def poly_path(points):
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in points) + "Z"


def star_points(cx, cy, ro, ri, n=5, rot=-math.pi / 2):
    p = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = rot + math.pi * i / n
        p.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return p


def ink(w, color=INK):
    return f'stroke="{color}" stroke-width="{f(w)}" stroke-linejoin="round" stroke-linecap="round"'


# ---------- 문서 ----------
class S:
    """SVG 문서 하나. defs에 그라디언트·필터를 모으고 id를 자동으로 붙여요."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.defs = []
        self.n = 0

    def id(self, p="d"):
        self.n += 1
        return f"{p}{self.n}"

    def _stops(self, stops):
        out = []
        for s in stops:
            o, c = s[0], s[1]
            op = s[2] if len(s) > 2 else 1
            out.append(f'<stop offset="{f(o)}" stop-color="{c}" stop-opacity="{f(op)}"/>')
        return "".join(out)

    def linear(self, stops, x1=0, y1=0, x2=0, y2=1, user=False):
        i = self.id("lg")
        units = ' gradientUnits="userSpaceOnUse"' if user else ""
        self.defs.append(f'<linearGradient id="{i}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"{units}>{self._stops(stops)}</linearGradient>')
        return f"url(#{i})"

    def radial(self, stops, cx=0.35, cy=0.3, r=0.85, fx=None, fy=None, user=False):
        i = self.id("rg")
        units = ' gradientUnits="userSpaceOnUse"' if user else ""
        fxy = f' fx="{f(fx)}" fy="{f(fy)}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"{fxy}{units}>{self._stops(stops)}</radialGradient>')
        return f"url(#{i})"

    def clip(self, markup):
        i = self.id("cp")
        self.defs.append(f'<clipPath id="{i}">{markup}</clipPath>')
        return f"url(#{i})"

    def mask(self, markup):
        i = self.id("mk")
        self.defs.append(f'<mask id="{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{self.w}" height="{self.h}">{markup}</mask>')
        return f"url(#{i})"

    def blur(self, sd):
        i = self.id("bl")
        self.defs.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{f(sd)}"/></filter>')
        return f"url(#{i})"

    def glow(self, sd, color, op=0.9):
        i = self.id("gw")
        self.defs.append(
            f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%">'
            f'<feGaussianBlur in="SourceAlpha" stdDeviation="{f(sd)}" result="b"/>'
            f'<feFlood flood-color="{color}" flood-opacity="{f(op)}"/><feComposite in2="b" operator="in" result="g"/>'
            f'<feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
        return f"url(#{i})"

    def paper(self, strength=0.13, freq=0.85, seed=7, tint=(0.45, 0.36, 0.25)):
        """한지 질감: 원래 그림 위에 섬유 잡음을 얹어요."""
        i = self.id("pp")
        r, g, b = tint
        self.defs.append(
            f'<filter id="{i}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{f(freq)} {f(freq * 0.55)}" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} 0 0 0 {f(strength * 4)} {f(-strength * 1.3)}" result="t"/>'
            f'<feComposite in="t" in2="SourceAlpha" operator="in" result="tt"/>'
            f'<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="tt"/></feMerge></filter>')
        return f"url(#{i})"

    def shade(self, shape, bbox, hi=0.55, lo=0.3):
        """왼쪽 위 빛, 오른쪽 아래 그늘을 도형 안에만 얹어요."""
        x, y, w, h = bbox
        cp = self.clip(shape)
        g = self.radial([(0, "#FFFFFF", hi), (0.45, "#FFFFFF", 0), (0.75, "#000000", 0), (1, "#000000", lo)],
                        cx=x + w * 0.32, cy=y + h * 0.28, r=max(w, h) * 0.85, user=True)
        return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{g}" clip-path="{cp}"/>'

    def doc(self, body, bg=None):
        bgr = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}"><defs>{"".join(self.defs)}</defs>{bgr}{body}</svg>')


def ground_shadow(cx, cy, rx, ry, op=0.28):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{INK}" opacity="{f(op)}"/>'


def gloss(cx, cy, rx, ry, rot=-30, op=0.6):
    return (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="#FFFFFF" opacity="{f(op)}" '
            f'transform="rotate({rot} {f(cx)} {f(cy)})"/>')


def sparkle(cx, cy, r, color="#FFFFFF", op=1.0):
    p = [(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy), (cx + r * 0.22, cy + r * 0.22),
         (cx, cy + r), (cx - r * 0.22, cy + r * 0.22), (cx - r, cy), (cx - r * 0.22, cy - r * 0.22)]
    return f'<path d="{poly_path(p)}" fill="{color}" opacity="{f(op)}"/>'


def group(name, body, extra=""):
    """레이어 이름이 보이는 그룹 (원본 SVG를 열면 레이어처럼 보여요)."""
    return f'<g id="{name}" data-layer="{name}"{extra}>{body}</g>'

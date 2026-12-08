"""A. 퍼즐 보드: 일반 블록, 특수 블록, 장애물, 보드 바닥."""
import math
from common import *

OL = 15  # 512px 기준 외곽선 (명세서: 14~16px)


# ---------- A-1 일반 블록 (지름 약 410px) ----------
def red(s):
    body = '<ellipse cx="256" cy="262" rx="148" ry="196"/>'
    out = ground_shadow(256, 462, 120, 18)
    out += f'<ellipse cx="256" cy="262" rx="148" ry="196" fill="{s.radial([(0, "#E8584A"), (0.6, "#C8352B"), (1, "#7E1A14")], cx=.38, cy=.32, r=.8)}"/>'
    # 주름
    for d in ["M190,200 C215,260 200,330 220,390", "M300,170 C285,240 315,300 295,380", "M250,300 C262,340 248,380 260,420"]:
        out += f'<path d="{d}" fill="none" stroke="#7E1A14" stroke-width="9" opacity=".45" stroke-linecap="round"/>'
    out += s.shade(body, (108, 66, 296, 392), hi=.35, lo=.25)
    out += f'<ellipse cx="256" cy="262" rx="148" ry="196" fill="none" {ink(OL)}/>'
    out += gloss(196, 160, 42, 70, rot=20, op=.55) + gloss(178, 240, 12, 22, rot=15, op=.5)
    # 꼭지
    out += f'<path d="M256,78 C252,58 262,40 280,30" fill="none" {ink(20)}/><path d="M256,78 C252,58 262,40 280,30" fill="none" stroke="#7A5530" stroke-width="10" stroke-linecap="round"/>'
    out += f'<path d="M262,70 C290,40 330,42 344,58 C318,80 286,84 262,70Z" fill="#6FA83E" {ink(10)}/>'
    return out


def yellow(s):
    body = '<ellipse cx="256" cy="266" rx="192" ry="178"/>'
    out = ground_shadow(256, 456, 150, 20)
    out += f'<ellipse cx="256" cy="266" rx="192" ry="178" fill="{s.radial([(0, "#FBF27E"), (0.55, "#E4D232"), (1, "#9AA41C")], cx=.38, cy=.3, r=.85)}"/>'
    cp = s.clip(body)
    st = ""
    for k in (-2, -1, 0, 1, 2):
        st += f'<path d="M{256 + k * 34},86 Q{256 + k * 118},266 {256 + k * 34},446" fill="none" stroke="#FFF7C8" stroke-width="20" opacity=".9"/>'
    out += f'<g clip-path="{cp}">{st}</g>'
    out += s.shade(body, (64, 88, 384, 356), hi=.3, lo=.28)
    out += f'<ellipse cx="256" cy="266" rx="192" ry="178" fill="none" {ink(OL)}/>'
    out += gloss(170, 170, 40, 60, rot=35, op=.6)
    out += f'<path d="M246,94 C244,74 252,62 268,58 L274,70 C264,74 262,84 266,96Z" fill="#7A8F2A" {ink(10)}/>'
    return out


LEAF = "M256,52 C300,88 352,104 392,150 C430,196 440,262 420,320 C400,380 344,430 266,450 L256,474 L246,450 C168,430 112,380 92,320 C72,262 82,196 120,150 C160,104 212,88 256,52Z"


def green(s):
    out = ground_shadow(256, 466, 130, 18)
    out += f'<path d="{LEAF}" fill="{s.radial([(0, "#8BCB5E"), (0.6, "#4E9A3A"), (1, "#245C1C")], cx=.38, cy=.3, r=.85)}"/>'
    veins = '<path d="M256,92 L256,440" stroke-width="12"/>'
    for y, dx in ((170, 90), (240, 120), (310, 120), (375, 90)):
        veins += f'<path d="M256,{y + 30} Q{256 - dx * .5},{y} {256 - dx},{y - 18}" stroke-width="8"/><path d="M256,{y + 30} Q{256 + dx * .5},{y} {256 + dx},{y - 18}" stroke-width="8"/>'
    out += f'<g fill="none" stroke="#2D6A22" stroke-linecap="round" opacity=".75">{veins}</g>'
    out += f'<g fill="none" stroke="#C9EFA0" stroke-linecap="round" opacity=".35" transform="translate(-4,-4)">{veins}</g>'
    out += s.shade(f'<path d="{LEAF}"/>', (72, 52, 368, 422), hi=.35, lo=.25)
    out += f'<path d="{LEAF}" fill="none" {ink(OL)}/>'
    out += gloss(170, 180, 26, 56, rot=35, op=.45)
    return out


def blue(s):
    pts_ = polar(256, 258, lambda a: 196 + 9 * math.cos(5 * (a + math.pi / 2)), 150)
    d = smooth(pts_)
    out = ground_shadow(256, 462, 140, 18)
    out += f'<path d="{d}" fill="{s.radial([(0, "#FFFFFF"), (0.16, "#F4F8FF"), (0.32, "#9DB8F0"), (0.7, "#3A6FD1"), (1, "#22489A")], cx=.5, cy=.5, r=.55)}"/>'
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        x2, y2 = 256 + 188 * math.cos(a), 258 + 188 * math.sin(a)
        out += f'<path d="M256,258 L{f(x2)},{f(y2)}" stroke="#DCE7FF" stroke-width="14" opacity=".7" stroke-linecap="round"/>'
        out += f'<path d="M256,258 L{f(x2)},{f(y2)}" stroke="#1F3F86" stroke-width="4" opacity=".5" stroke-linecap="round"/>'
    out += s.shade(f'<path d="{d}"/>', (60, 62, 392, 392), hi=.25, lo=.3)
    out += f'<path d="{d}" fill="none" {ink(OL)}/>'
    out += f'<circle cx="256" cy="258" r="34" fill="#FFFFFF" stroke="#C8D6F5" stroke-width="6"/><circle cx="256" cy="258" r="12" fill="#F5D46A"/>'
    out += gloss(170, 160, 36, 20, rot=-35, op=.55)
    return out


def purple(s):
    sp = star_points(256, 268, 212, 112, 5)
    # 꼭지를 둥글게: 바깥 꼭지점 옆에 점을 더해 부드럽게
    pp = []
    for i, (x, y) in enumerate(sp):
        pp.append((x, y))
    d = smooth(pp, t=0.55)
    out = ground_shadow(256, 466, 140, 18)
    out += f'<path d="{d}" fill="{s.radial([(0, "#D9B8F5"), (0.4, "#A56CDC"), (1, "#5A2A8E")], cx=.5, cy=.5, r=.6)}"/>'
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        x2, y2 = 256 + 180 * math.cos(a), 268 + 180 * math.sin(a)
        out += f'<path d="M256,268 L{f(x2)},{f(y2)}" stroke="#4A1F7A" stroke-width="6" opacity=".55" stroke-linecap="round"/>'
    out += s.shade(f'<path d="{d}"/>', (52, 56, 408, 400), hi=.35, lo=.3)
    out += f'<path d="{d}" fill="none" {ink(OL)}/>'
    out += f'<path d="{poly_path(star_points(256, 268, 34, 14, 5))}" fill="#F6F0FF" {ink(5, "#5A2A8E")}/><circle cx="256" cy="268" r="9" fill="#F5D46A"/>'
    out += gloss(196, 170, 26, 16, rot=-40, op=.5)
    return out


def white(s):
    out = ground_shadow(256, 462, 140, 18)
    petals = ""
    for i in range(5):
        a = -90 + i * 72
        petals += f'<ellipse cx="256" cy="148" rx="92" ry="112" transform="rotate({a + 90} 256 262)"/>'
    out += f'<g fill="{s.radial([(0, "#FFFFFF"), (0.7, "#F3F1E4"), (1, "#C9C6AE")], cx=.5, cy=.5, r=.6, user=False)}" {ink(OL)}>{petals}</g>'
    for i in range(5):
        a = math.radians(-90 + i * 72)
        out += f'<path d="M256,262 L{f(256 + 150 * math.cos(a))},{f(262 + 150 * math.sin(a))}" stroke="#CFCDB4" stroke-width="7" stroke-linecap="round"/>'
    out += f'<circle cx="256" cy="262" r="46" fill="#C9D86A" {ink(9)}/><circle cx="256" cy="262" r="20" fill="#F2D55A"/>'
    out += gloss(190, 140, 30, 18, rot=-30, op=.6)
    return out


# ---------- A-2 특수 블록 (약 470px) ----------
def bamboo_h(s, scale=1.0, cx=256, cy=256):
    """가로 대나무 장대. 빛은 위쪽에서 (화면 기준)."""
    L, T = 235 * scale, 62 * scale
    x0, x1 = cx - L + 70 * scale, cx + L - 70 * scale
    sh = f'<rect x="{f(x0)}" y="{f(cy - T)}" width="{f(x1 - x0)}" height="{f(2 * T)}" rx="{f(14 * scale)}"/>'
    out = ground_shadow(cx, cy + T + 34 * scale, L * 0.8, 16 * scale)
    out += f'<rect x="{f(x0)}" y="{f(cy - T)}" width="{f(x1 - x0)}" height="{f(2 * T)}" rx="{f(14 * scale)}" fill="{s.linear([(0, "#B8E07A"), (0.35, "#6DB43C"), (1, "#2F6E1E")])}"/>'
    for k in (-1, 1):
        nx = cx + k * 70 * scale
        out += f'<rect x="{f(nx - 13 * scale)}" y="{f(cy - T)}" width="{f(26 * scale)}" height="{f(2 * T)}" fill="#2F6E1E"/>'
        out += f'<rect x="{f(nx - 13 * scale)}" y="{f(cy - T)}" width="{f(9 * scale)}" height="{f(2 * T)}" fill="#C5EA8E" opacity=".8"/>'
    out += f'<rect x="{f(x0 + 10)}" y="{f(cy - T + 12 * scale)}" width="{f(x1 - x0 - 20)}" height="{f(16 * scale)}" rx="{f(8 * scale)}" fill="#FFFFFF" opacity=".45"/>'
    out += f'<rect x="{f(x0)}" y="{f(cy - T)}" width="{f(x1 - x0)}" height="{f(2 * T)}" rx="{f(14 * scale)}" fill="none" {ink(OL * scale)}/>'
    tip = s.linear([(0, "#FFE9A6"), (0.45, "#E2A93A"), (1, "#94621A")])
    for k in (-1, 1):
        bx = cx + k * (L - 70 * scale)
        tx = cx + k * L
        d = f"M{f(tx)},{f(cy)} L{f(bx - k * 6 * scale)},{f(cy - 92 * scale)} L{f(bx - k * 6 * scale)},{f(cy - 40 * scale)} L{f(bx - k * 40 * scale)},{f(cy - 40 * scale)} L{f(bx - k * 40 * scale)},{f(cy + 40 * scale)} L{f(bx - k * 6 * scale)},{f(cy + 40 * scale)} L{f(bx - k * 6 * scale)},{f(cy + 92 * scale)}Z"
        out += f'<path d="{d}" fill="{tip}" {ink(OL * scale)}/>'
    out += sparkle(cx - 120 * scale, cy - 40 * scale, 18 * scale)
    return out


def bamboo_v(s, scale=1.0, cx=256, cy=256):
    L, T = 235 * scale, 62 * scale
    y0, y1 = cy - L + 70 * scale, cy + L - 70 * scale
    out = ground_shadow(cx + 6, cy + L + 4 * scale - 6, 64 * scale, 12 * scale)
    out += f'<rect x="{f(cx - T)}" y="{f(y0)}" width="{f(2 * T)}" height="{f(y1 - y0)}" rx="{f(14 * scale)}" fill="{s.linear([(0, "#B8E07A"), (0.35, "#6DB43C"), (1, "#2F6E1E")], x1=0, y1=0, x2=1, y2=0)}"/>'
    for k in (-1, 1):
        ny = cy + k * 70 * scale
        out += f'<rect y="{f(ny - 13 * scale)}" x="{f(cx - T)}" height="{f(26 * scale)}" width="{f(2 * T)}" fill="#2F6E1E"/>'
        out += f'<rect y="{f(ny - 13 * scale)}" x="{f(cx - T)}" height="{f(9 * scale)}" width="{f(2 * T)}" fill="#C5EA8E" opacity=".8"/>'
    out += f'<rect y="{f(y0 + 10)}" x="{f(cx - T + 12 * scale)}" height="{f(y1 - y0 - 20)}" width="{f(16 * scale)}" rx="{f(8 * scale)}" fill="#FFFFFF" opacity=".45"/>'
    out += f'<rect x="{f(cx - T)}" y="{f(y0)}" width="{f(2 * T)}" height="{f(y1 - y0)}" rx="{f(14 * scale)}" fill="none" {ink(OL * scale)}/>'
    tip = s.linear([(0, "#FFE9A6"), (0.45, "#E2A93A"), (1, "#94621A")], x1=0, y1=0, x2=1, y2=0)
    for k in (-1, 1):
        by = cy + k * (L - 70 * scale)
        ty = cy + k * L
        d = f"M{f(cx)},{f(ty)} L{f(cx - 92 * scale)},{f(by - k * 6 * scale)} L{f(cx - 40 * scale)},{f(by - k * 6 * scale)} L{f(cx - 40 * scale)},{f(by - k * 40 * scale)} L{f(cx + 40 * scale)},{f(by - k * 40 * scale)} L{f(cx + 40 * scale)},{f(by - k * 6 * scale)} L{f(cx + 92 * scale)},{f(by - k * 6 * scale)}Z"
        out += f'<path d="{d}" fill="{tip}" {ink(OL * scale)}/>'
    out += sparkle(cx - 34 * scale, cy - 120 * scale, 18 * scale)
    return out


def pouch(s, scale=1.0, cx=256, cy=256, burst=True):
    def P(x, y):
        return f"{f(cx + (x - 256) * scale)},{f(cy + (y - 256) * scale)}"
    out = ""
    if burst:
        bp = []
        for i in range(28):
            a = 2 * math.pi * i / 28
            r = (232 if i % 2 == 0 else 196) * scale
            bp.append((cx + r * math.cos(a), cy + 10 * scale + r * math.sin(a)))
        out += f'<path d="{poly_path(bp)}" fill="{s.radial([(0, "#FFF3B0"), (0.7, "#FFC94A"), (1, "#F08A2A")], cx=.5, cy=.5, r=.5)}" {ink(OL * scale * 0.8)}/>'
    out += ground_shadow(cx, cy + 212 * scale, 150 * scale, 18 * scale)
    bag = f"M{P(196, 170)} C{P(120, 200)} {P(78, 290)} {P(96, 360)} C{P(116, 430)} {P(200, 452)} {P(256, 452)} C{P(312, 452)} {P(396, 430)} {P(416, 360)} C{P(434, 290)} {P(392, 200)} {P(316, 170)}Z"
    out += f'<path d="{bag}" fill="{s.radial([(0, "#FF7A5C"), (0.55, "#D8342A"), (1, "#7C1414")], cx=.4, cy=.35, r=.75)}"/>'
    out += s.shade(f'<path d="{bag}"/>', (cx - 170 * scale, cy - 90 * scale, 340 * scale, 290 * scale), hi=.3, lo=.25)
    # 금실 문양 (글자 대신 둥근 문양)
    out += f'<circle cx="{f(cx)}" cy="{f(cy + 70 * scale)}" r="{f(58 * scale)}" fill="none" stroke="#F3C64E" stroke-width="{f(10 * scale)}"/>'
    out += f'<path d="{poly_path(star_points(cx, cy + 70 * scale, 34 * scale, 14 * scale, 4, rot=0))}" fill="#F3C64E"/>'
    out += f'<path d="{bag}" fill="none" {ink(OL * scale)}/>'
    # 주름진 목과 주둥이
    neck = f"M{P(186, 120)} C{P(200, 150)} {P(206, 170)} {P(196, 176)} L{P(316, 176)} C{P(306, 170)} {P(312, 150)} {P(326, 120)} C{P(300, 96)} {P(212, 96)} {P(186, 120)}Z"
    out += f'<path d="{neck}" fill="#E14A3A" {ink(OL * scale * 0.85)}/>'
    top = f"M{P(150, 96)} C{P(180, 50)} {P(230, 70)} {P(256, 60)} C{P(282, 70)} {P(332, 50)} {P(362, 96)} C{P(330, 118)} {P(182, 118)} {P(150, 96)}Z"
    out += f'<path d="{top}" fill="#F0604C" {ink(OL * scale * 0.85)}/>'
    out += f'<rect x="{f(cx - 76 * scale)}" y="{f(cy - 92 * scale)}" width="{f(152 * scale)}" height="{f(26 * scale)}" rx="{f(13 * scale)}" fill="#F3C64E" {ink(9 * scale)}/>'
    # 매듭과 술
    out += f'<path d="M{P(256, 172)} L{P(236, 250)} M{P(256, 172)} L{P(276, 250)}" stroke="#F3C64E" stroke-width="{f(10 * scale)}" fill="none" stroke-linecap="round"/>'
    out += f'<circle cx="{f(cx)}" cy="{f(cy - 74 * scale)}" r="{f(22 * scale)}" fill="#F3C64E" {ink(8 * scale)}/>'
    out += gloss(cx - 92 * scale, cy - 10 * scale, 30 * scale, 52 * scale, rot=30, op=.5)
    return out


def swallow_parts(s, scale=1.0, cx=256, cy=256):
    """제비 (날개 편 모습). 몸통, 왼날개, 오른날개를 따로 돌려줘요."""
    def P(x, y):
        return f"{f(cx + (x - 256) * scale)},{f(cy + (y - 256) * scale)}"
    navy = s.linear([(0, "#3D5BA8"), (1, "#16224A")])
    wingL = f"M{P(222, 250)} C{P(170, 170)} {P(90, 120)} {P(28, 118)} C{P(60, 150)} {P(80, 190)} {P(70, 214)} C{P(110, 232)} {P(120, 260)} {P(100, 286)} C{P(150, 300)} {P(196, 296)} {P(226, 290)}Z"
    wingR = f"M{P(290, 250)} C{P(342, 170)} {P(422, 120)} {P(484, 118)} C{P(452, 150)} {P(432, 190)} {P(442, 214)} C{P(402, 232)} {P(392, 260)} {P(412, 286)} C{P(362, 300)} {P(316, 296)} {P(286, 290)}Z"
    feath = lambda side: "".join(
        f'<path d="M{P(256 + side * (40 + k * 34), 250 + k * 4)} L{P(256 + side * (60 + k * 40), 296 - k * 2)}" stroke="#7F9AD8" stroke-width="{f(6 * scale)}" stroke-linecap="round" opacity=".7"/>'
        for k in range(4))
    wl = f'<path d="{wingL}" fill="{navy}" {ink(OL * scale)}/>' + feath(-1)
    wr = f'<path d="{wingR}" fill="{navy}" {ink(OL * scale)}/>' + feath(1)
    tail = f"M{P(232, 356)} L{P(150, 470)} L{P(236, 414)} L{P(256, 424)} L{P(276, 414)} L{P(362, 470)} L{P(280, 356)}Z"
    body = f'<path d="{tail}" fill="#1D2B5C" {ink(OL * scale)}/>'
    bp = f"M{P(256, 140)} C{P(300, 140)} {P(316, 190)} {P(312, 250)} C{P(308, 320)} {P(290, 380)} {P(256, 392)} C{P(222, 380)} {P(204, 320)} {P(200, 250)} C{P(196, 190)} {P(212, 140)} {P(256, 140)}Z"
    body += f'<path d="{bp}" fill="{navy}"/>'
    belly = f"M{P(256, 236)} C{P(292, 240)} {P(300, 300)} {P(286, 350)} C{P(276, 378)} {P(236, 378)} {P(226, 350)} C{P(212, 300)} {P(220, 240)} {P(256, 236)}Z"
    body += f'<path d="{belly}" fill="#FBF6EA"/>'
    body += f'<path d="M{P(222, 206)} C{P(236, 236)} {P(276, 236)} {P(290, 206)} C{P(276, 216)} {P(236, 216)} {P(222, 206)}Z" fill="#D8442F"/>'
    body += f'<path d="{bp}" fill="none" {ink(OL * scale)}/>'
    body += f'<circle cx="{f(cx - 22 * scale)}" cy="{f(cy - 72 * scale)}" r="{f(15 * scale)}" fill="#111"/><circle cx="{f(cx + 22 * scale)}" cy="{f(cy - 72 * scale)}" r="{f(15 * scale)}" fill="#111"/>'
    body += f'<circle cx="{f(cx - 17 * scale)}" cy="{f(cy - 77 * scale)}" r="{f(5 * scale)}" fill="#fff"/><circle cx="{f(cx + 27 * scale)}" cy="{f(cy - 77 * scale)}" r="{f(5 * scale)}" fill="#fff"/>'
    body += f'<path d="M{P(244, 196)} L{P(256, 222)} L{P(268, 196)}Z" fill="#F2B640" {ink(6 * scale)}/>'
    body += f'<circle cx="{f(cx - 40 * scale)}" cy="{f(cy - 46 * scale)}" r="{f(10 * scale)}" fill="#FF8A80" opacity=".6"/><circle cx="{f(cx + 40 * scale)}" cy="{f(cy - 46 * scale)}" r="{f(10 * scale)}" fill="#FF8A80" opacity=".6"/>'
    body += gloss(cx - 28 * scale, cy - 96 * scale, 16 * scale, 9 * scale, rot=-30, op=.5)
    return wl, wr, body


def swallow(s, **k):
    wl, wr, body = swallow_parts(s, **k)
    return ground_shadow(k.get("cx", 256), k.get("cy", 256) + 222 * k.get("scale", 1), 120 * k.get("scale", 1), 14 * k.get("scale", 1)) + wl + wr + body


PALE = ["#F8FBE6", "#E2EAB8", "#B8C47E", "#EEF3D0", "#8EA15A", "#5E6E30"]
GOLDS = ["#FFF6C2", "#FFD54A", "#E09A1A", "#FFE07A", "#B8700E", "#7A4608"]


def gourd(s, scale=1.0, cx=256, cy=256, rays=True, pal=None):
    def P(x, y):
        return f"{f(cx + (x - 256) * scale)},{f(cy + (y - 256) * scale)}"
    out = ""
    if rays:
        r = ""
        for i in range(12):
            a = i * 30
            r += f'<path d="M{P(256, 270)} L{P(244, 30)} L{P(268, 30)}Z" transform="rotate({a} {f(cx)} {f(cy + 14 * scale)})"/>'
        out += f'<g fill="#FFE27A" opacity=".55">{r}</g>'
        out += f'<circle cx="{f(cx)}" cy="{f(cy + 20 * scale)}" r="{f(200 * scale)}" fill="{s.radial([(0, "#FFF6C8", .9), (1, "#FFD54A", 0)], cx=.5, cy=.5, r=.5)}"/>'
    out += ground_shadow(cx, cy + 222 * scale, 130 * scale, 16 * scale)
    shape = f"M{P(256, 52)} C{P(300, 52)} {P(318, 96)} {P(310, 132)} C{P(304, 166)} {P(286, 180)} {P(300, 204)} C{P(380, 226)} {P(428, 290)} {P(418, 358)} C{P(406, 440)} {P(330, 472)} {P(256, 472)} C{P(182, 472)} {P(106, 440)} {P(94, 358)} C{P(84, 290)} {P(132, 226)} {P(212, 204)} C{P(226, 180)} {P(208, 166)} {P(202, 132)} C{P(194, 96)} {P(212, 52)} {P(256, 52)}Z"
    c = pal or GOLDS
    metal = s.linear([(0, c[0]), (0.22, c[1]), (0.48, c[2]), (0.62, c[3]), (0.85, c[4]), (1, c[5])], x1=0, y1=0, x2=1, y2=1)
    out += f'<path d="{shape}" fill="{metal}"/>'
    out += s.shade(f'<path d="{shape}"/>', (cx - 170 * scale, cy - 204 * scale, 340 * scale, 420 * scale), hi=.45, lo=.3)
    out += f'<path d="{shape}" fill="none" {ink(OL * scale)}/>'
    # 허리 매듭
    out += f'<path d="M{P(206, 204)} C{P(240, 218)} {P(272, 218)} {P(306, 204)}" stroke="#C8352B" stroke-width="{f(18 * scale)}" fill="none" stroke-linecap="round"/>'
    out += f'<path d="M{P(300, 206)} C{P(330, 230)} {P(332, 270)} {P(318, 300)} M{P(300, 206)} C{P(340, 220)} {P(356, 250)} {P(352, 286)}" stroke="#C8352B" stroke-width="{f(10 * scale)}" fill="none" stroke-linecap="round"/>'
    out += f'<path d="M{P(256, 52)} C{P(256, 38)} {P(266, 26)} {P(280, 22)}" stroke="#7A5530" stroke-width="{f(12 * scale)}" fill="none" stroke-linecap="round"/>'
    out += gloss(cx - 22 * scale, cy - 140 * scale, 14 * scale, 30 * scale, rot=15, op=.85)
    out += gloss(cx - 80 * scale, cy + 60 * scale, 34 * scale, 70 * scale, rot=25, op=.75)
    out += sparkle(cx + 120 * scale, cy - 130 * scale, 30 * scale) + sparkle(cx - 150 * scale, cy - 40 * scale, 20 * scale) + sparkle(cx + 150 * scale, cy + 90 * scale, 16 * scale)
    return out


# ---------- A-3 장애물 ----------
STRAW = "#E3B54C"


def straw(s, layers=1, cx=256):
    h = 150 if layers == 1 else 300
    top = 470 - h
    out = ground_shadow(cx, 474, 230, 22, .4)
    body = f"M28,470 C30,{top + 40} 90,{top} {cx},{top} C422,{top} 482,{top + 40} 484,470Z"
    out += f'<path d="{body}" fill="{s.linear([(0, "#F7D77A"), (0.6, STRAW), (1, "#9C6E1C")])}"/>'
    cp = s.clip(f'<path d="{body}"/>')
    lines = ""
    for i in range(26):
        x = 34 + i * 17.5
        lines += f'<path d="M{f(x)},476 Q{f(x + (i % 3 - 1) * 14)},{f(top + 60)} {f(cx + (x - cx) * 0.55)},{f(top - 10)}" stroke="#8A5E18" stroke-width="5" fill="none" opacity=".55"/>'
        lines += f'<path d="M{f(x + 6)},476 Q{f(x + 6 + (i % 3 - 1) * 14)},{f(top + 60)} {f(cx + (x + 6 - cx) * 0.55)},{f(top - 10)}" stroke="#FFF0B8" stroke-width="3" fill="none" opacity=".6"/>'
    out += f'<g clip-path="{cp}">{lines}</g>'
    out += s.shade(f'<path d="{body}"/>', (28, top, 456, h), hi=.3, lo=.35)
    out += f'<path d="{body}" fill="none" {ink(OL + 2)}/>'
    ropes = [top + h * 0.55] if layers == 1 else [top + h * 0.35, top + h * 0.72]
    for ry in ropes:
        w = 220 * (1 - (470 - ry) / (h + 120) * 0.3)
        out += f'<path d="M{f(cx - w)},{f(ry)} Q{cx},{f(ry + 26)} {f(cx + w)},{f(ry)}" stroke="{INK}" stroke-width="26" fill="none" stroke-linecap="round"/>'
        out += f'<path d="M{f(cx - w)},{f(ry)} Q{cx},{f(ry + 26)} {f(cx + w)},{f(ry)}" stroke="#B07A2A" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="14 8"/>'
    # 위쪽 삐죽한 짚
    tufts = ""
    for i in range(9):
        x = cx - 120 + i * 30
        tufts += f'<path d="M{x},{top + 18} L{x + (i % 2) * 10 - 5},{top - 26 - (i % 3) * 8}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},{top + 18} L{x + (i % 2) * 10 - 5},{top - 26 - (i % 3) * 8}" stroke="#F3CF6A" stroke-width="5" stroke-linecap="round"/>'
    return out + tufts


def straw_bits(s):
    out = ""
    for (x, y, r, l) in ((120, 130, -30, 150), (360, 110, 25, 130), (150, 360, 40, 170), (380, 350, -15, 140), (260, 250, 70, 110)):
        g = f'<path d="M{-l / 2},0 L{l / 2},0" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M{-l / 2},0 L{l / 2},0" stroke="{STRAW}" stroke-width="16" stroke-linecap="round"/><path d="M{-l / 2 + 8},-3 L{l / 2 - 8},-3" stroke="#FFF0B8" stroke-width="4" stroke-linecap="round"/>'
        out += f'<g transform="translate({x},{y}) rotate({r})">{g}</g>'
    return out


JAR = "M150,140 C110,160 70,230 74,300 C80,400 150,470 256,474 C362,470 432,400 438,300 C442,230 402,160 362,140Z"


def jar(s, cracked=False):
    out = ground_shadow(256, 478, 190, 22, .35)
    out += f'<path d="{JAR}" fill="{s.radial([(0, "#9A6A4A"), (0.5, "#5E3A26"), (1, "#2C1910")], cx=.38, cy=.3, r=.8)}"/>'
    out += f'<path d="M96,310 Q140,290 176,312 Q216,334 256,312 Q296,290 336,312 Q376,334 416,310" stroke="#C99A6E" stroke-width="10" fill="none" opacity=".7"/>'
    out += s.shade(f'<path d="{JAR}"/>', (74, 140, 364, 334), hi=.35, lo=.3)
    out += f'<path d="{JAR}" fill="none" {ink(OL)}/>'
    # 어깨와 뚜껑
    out += f'<rect x="136" y="116" width="240" height="44" rx="20" fill="#4A2C1C" {ink(OL)}/>'
    out += f'<path d="M150,118 C160,62 352,62 362,118Z" fill="{s.radial([(0, "#A97A58"), (1, "#4A2C1C")], cx=.4, cy=.3, r=.8)}" {ink(OL)}/>'
    out += f'<ellipse cx="256" cy="66" rx="30" ry="14" fill="#6B4430" {ink(10)}/>'
    out += gloss(150, 230, 26, 66, rot=20, op=.45) + gloss(200, 84, 34, 10, rot=-8, op=.4)
    if cracked:
        out += f'<path d="M300,150 L276,210 L314,248 L262,318 L296,360 L250,430" stroke="{INK}" stroke-width="13" fill="none" stroke-linejoin="miter"/>'
        out += f'<path d="M276,210 L230,236 M314,248 L360,262 M262,318 L212,334" stroke="{INK}" stroke-width="8" fill="none"/>'
        out += f'<path d="M304,152 L280,210 L318,248" stroke="#D8B08A" stroke-width="4" fill="none" opacity=".7"/>'
    return out


def jar_shards(s):
    out = ""
    shards = [((60, 80), (190, 50), (200, 170), (90, 200)), ((300, 60), (440, 100), (400, 200), (290, 170)),
              ((70, 290), (190, 270), (220, 400), (100, 430), (50, 360)), ((300, 290), (450, 300), (420, 440), (310, 420))]
    for i, sh in enumerate(shards):
        d = poly_path(sh)
        out += f'<path d="{d}" fill="{s.radial([(0, "#9A6A4A"), (1, "#3A2216")], cx=.35, cy=.3, r=.9)}" {ink(OL)}/>'
        x, y = sh[0]
        out += f'<path d="M{x + 30},{y + 30} L{x + 70},{y + 20}" stroke="#D8B08A" stroke-width="8" stroke-linecap="round" opacity=".6"/>'
    return out


def coin(s, cx=256, cy=256, scale=1.0, simple=False):
    r = 200 * scale
    out = "" if simple else ground_shadow(cx, cy + r + 12 * scale, r * 0.75, 16 * scale)
    metal = s.linear([(0, "#F2D98A"), (0.4, "#C99A3A"), (0.7, "#9B7428"), (1, "#5E4416")], x1=0, y1=0, x2=1, y2=1)
    hole = 62 * scale
    out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{metal}" {ink(OL * scale)}/>'
    out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.78)}" fill="none" stroke="#7A5A1E" stroke-width="{f(12 * scale)}" opacity=".7"/>'
    out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.78 + 6 * scale)}" fill="none" stroke="#FFF0B0" stroke-width="{f(4 * scale)}" opacity=".6"/>'
    if not simple:
        for i in range(4):  # 글자 대신 볼록한 점 장식
            a = math.pi / 4 + i * math.pi / 2
            out += f'<circle cx="{f(cx + r * .5 * math.cos(a))}" cy="{f(cy + r * .5 * math.sin(a))}" r="{f(14 * scale)}" fill="#E8C66A" stroke="#7A5A1E" stroke-width="{f(5 * scale)}"/>'
        # 녹청 얼룩
        out += f'<circle cx="{f(cx + r * .45)}" cy="{f(cy + r * .55)}" r="{f(26 * scale)}" fill="#6F9A7A" opacity=".35"/>'
    out += f'<rect x="{f(cx - hole)}" y="{f(cy - hole)}" width="{f(2 * hole)}" height="{f(2 * hole)}" fill="#3A2A12" {ink(OL * scale)}/>'
    out += f'<rect x="{f(cx - hole - 18 * scale)}" y="{f(cy - hole - 18 * scale)}" width="{f(2 * hole + 36 * scale)}" height="{f(2 * hole + 36 * scale)}" fill="none" stroke="#7A5A1E" stroke-width="{f(8 * scale)}"/>'
    out += gloss(cx - r * .48, cy - r * .5, 30 * scale, 60 * scale, rot=45, op=.55)
    return out


def coin_exit(s):
    d = "M196,170 L316,170 L316,290 L380,290 L256,430 L132,290 L196,290Z"
    return f'<path d="{d}" fill="{s.linear([(0, "#FFE08A"), (1, "#E09A1A")])}" {ink(OL)}/>' + gloss(230, 210, 14, 34, rot=0, op=.5)


def big_gourd(s, cracked=False):
    S2 = 1536
    out = ground_shadow(768, 1440, 560, 60, .35)
    # 덩굴과 잎
    out += f'<path d="M260,1300 C200,1100 320,960 520,880 C620,840 700,820 760,760" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M260,1300 C200,1100 320,960 520,880 C620,840 700,820 760,760" stroke="#5E8F2E" stroke-width="22" fill="none" stroke-linecap="round"/>'
    for (x, y, r) in ((300, 1080, -30), (1210, 820, 30)):
        out += f'<g transform="translate({x},{y}) rotate({r}) scale(.55)"><path d="{LEAF}" transform="translate(-256,-256)" fill="#5E9A3A" {ink(28)}/></g>'
    body = "M768,420 C1080,420 1330,640 1330,960 C1330,1240 1090,1440 768,1440 C446,1440 206,1240 206,960 C206,640 456,420 768,420Z"
    out += f'<path d="{body}" fill="{s.radial([(0, "#FBFBEA"), (0.55, "#DDE6B4"), (1, "#8EA15A")], cx=.38, cy=.3, r=.85)}"/>'
    cp = s.clip(f'<path d="{body}"/>')
    ribs = "".join(f'<path d="M{768 + k * 150},440 Q{768 + k * 330},960 {768 + k * 150},1430" stroke="#A9B97A" stroke-width="16" fill="none" opacity=".6"/>' for k in (-2, -1, 0, 1, 2))
    out += f'<g clip-path="{cp}">{ribs}</g>'
    out += s.shade(f'<path d="{body}"/>', (206, 420, 1124, 1020), hi=.4, lo=.3)
    out += f'<path d="{body}" fill="none" {ink(44)}/>'
    out += f'<path d="M768,430 C760,360 790,300 850,270" stroke="{INK}" stroke-width="56" fill="none" stroke-linecap="round"/><path d="M768,430 C760,360 790,300 850,270" stroke="#7A5530" stroke-width="30" fill="none" stroke-linecap="round"/>'
    out += gloss(520, 700, 90, 170, rot=30, op=.55)
    if cracked:
        out += f'<path d="M760,470 L700,640 L820,760 L690,930 L800,1060 L720,1230 L780,1420" stroke="{INK}" stroke-width="40" fill="none"/>'
        out += f'<path d="M700,640 L590,700 M820,760 L960,790 M690,930 L560,980 M800,1060 L950,1110" stroke="{INK}" stroke-width="24" fill="none"/>'
        out += f'<path d="M770,480 L712,640 L832,760" stroke="#FFF7C0" stroke-width="12" fill="none" opacity=".9"/>'
        for (x, y) in ((640, 560), (900, 700), (560, 1060), (980, 1180)):
            out += sparkle(x, y, 46, "#FFE27A")
    return out


def big_gourd_saw(s):
    out = ""
    for k, y in enumerate((760, 960, 1160)):
        teeth = "M330,%d" % y
        for i in range(18):
            x = 330 + i * 48
            teeth += f" L{x + 24},{y - 34} L{x + 48},{y}"
        out += f'<path d="{teeth}" stroke="{INK}" stroke-width="30" fill="none" stroke-linejoin="miter"/><path d="{teeth}" stroke="#7A4A20" stroke-width="12" fill="none"/>'
        out += f'<path d="M330,{y + 14} L1194,{y + 14}" stroke="#5E3A1A" stroke-width="10" opacity=".6"/>'
    return out


# ---------- A-4 보드 바닥 ----------
def cell(s, dark=False):
    c = "#E7DCC0" if not dark else "#D5C6A2"
    out = f'<rect x="0" y="0" width="512" height="512" fill="{c}" filter="{s.paper(.18, .6, 11 if dark else 5)}"/>'
    out += '<rect x="6" y="6" width="500" height="500" fill="none" stroke="#FFFFFF" stroke-width="6" opacity=".25"/>'
    out += '<rect x="0" y="0" width="512" height="512" fill="none" stroke="#9C865C" stroke-width="6" opacity=".35"/>'
    return out


def board_frame(s):
    """9-slice: 512×512, 모서리 128px. 가운데는 비워요."""
    wood = s.linear([(0, "#B07A48"), (0.5, "#8A5630"), (1, "#5E3618")], x1=0, y1=0, x2=1, y2=1)
    out = f'<path d="M0,40 Q0,0 40,0 L472,0 Q512,0 512,40 L512,472 Q512,512 472,512 L40,512 Q0,512 0,472Z M72,72 L72,440 L440,440 L440,72Z" fill-rule="evenodd" fill="{wood}" filter="{s.paper(.2, .9, 3, (0.25, 0.14, 0.06))}"/>'
    out += f'<path d="M8,44 Q8,8 44,8 L468,8 Q504,8 504,44 L504,468 Q504,504 468,504 L44,504 Q8,504 8,468Z" fill="none" {ink(12)}/>'
    out += f'<rect x="64" y="64" width="384" height="384" rx="10" fill="none" {ink(12)}/>'
    out += '<path d="M22,40 Q22,22 40,22 L472,22" stroke="#E2B784" stroke-width="6" fill="none" opacity=".7"/>'
    # 모서리 단청 장식
    for (x, y) in ((36, 36), (476, 36), (36, 476), (476, 476)):
        out += f'<circle cx="{x}" cy="{y}" r="22" fill="{RED}" {ink(7)}/><circle cx="{x}" cy="{y}" r="10" fill="#4E8B7A"/><circle cx="{x}" cy="{y}" r="4" fill="{YEL}"/>'
    return out


def level_bg(s):
    from e_spaces import chogajip_scene
    W, H = 1242, 2208
    scene = chogajip_scene(s, W, H, state="done", people=False)
    out = f'<g filter="{s.blur(10)}">{scene}</g>'
    out += f'<rect width="{W}" height="{H}" fill="{HANJI}" opacity=".45"/>'
    return out


def build(add):
    for n, fn in (("red", red), ("yellow", yellow), ("green", green), ("blue", blue), ("purple", purple), ("white", white)):
        add("A_board", n, 512, 512, fn)
    add("A_board", "bambooH", 512, 512, bamboo_h)
    add("A_board", "bambooV", 512, 512, bamboo_v)
    add("A_board", "pouch", 512, 512, pouch)
    add("A_board", "swallow", 512, 512, swallow)
    add("A_board", "swallow_body", 512, 512, lambda s: swallow_parts(s)[2])
    add("A_board", "swallow_wingL", 512, 512, lambda s: swallow_parts(s)[0])
    add("A_board", "swallow_wingR", 512, 512, lambda s: swallow_parts(s)[1])
    add("A_board", "gourd", 512, 512, gourd)
    add("A_board", "straw1", 512, 512, lambda s: straw(s, 1))
    add("A_board", "straw2", 512, 512, lambda s: straw(s, 2))
    add("A_board", "strawBits", 512, 512, straw_bits)
    add("A_board", "jar", 512, 512, jar)
    add("A_board", "jarCracked", 512, 512, lambda s: jar(s, True))
    add("A_board", "jarShards", 512, 512, jar_shards)
    add("A_board", "coin", 512, 512, coin)
    add("A_board", "coinExit", 512, 512, coin_exit)
    add("A_board", "bigGourd", 1536, 1536, big_gourd)
    add("A_board", "bigGourdCracked", 1536, 1536, lambda s: big_gourd(s, True))
    add("A_board", "bigGourdSaw", 1536, 1536, big_gourd_saw)
    add("A_board", "cellLight", 512, 512, cell)
    add("A_board", "cellDark", 512, 512, lambda s: cell(s, True))
    add("A_board", "boardFrame", 512, 512, board_frame)
    add("A_board", "levelBg_chogajip", 1242, 2208, level_bg)

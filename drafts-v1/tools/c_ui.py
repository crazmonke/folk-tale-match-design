"""C. UI: 재화·표시 아이콘, 틀과 버튼(9-slice), 연승 박 넝쿨, 결과 연출 소재."""
import math
from common import *
import a_board as A

OL = 15
JADE_L = "#5FA07C"


def heart_path(cx, cy, r):
    return (f"M{f(cx)},{f(cy + r * .95)} C{f(cx - r * 1.5)},{f(cy + r * .1)} {f(cx - r * 1.05)},{f(cy - r * 1.1)} {f(cx)},{f(cy - r * .45)} "
            f"C{f(cx + r * 1.05)},{f(cy - r * 1.1)} {f(cx + r * 1.5)},{f(cy + r * .1)} {f(cx)},{f(cy + r * .95)}Z")


def quatrefoil(cx, cy, r):
    """무드보드의 꽃 모양 빈칸."""
    p = polar(cx, cy, lambda a: r * (0.78 + 0.22 * abs(math.cos(2 * a))), 120, rot=math.pi / 4)
    return smooth(p)


# ---------- C-1 아이콘 ----------
def icon_heart(s):
    d = heart_path(256, 262, 200)
    out = ground_shadow(256, 470, 130, 16)
    out += f'<path d="{d}" fill="{s.radial([(0, "#FF8A78"), (0.6, "#D8402F"), (1, "#8A1E16")], cx=.38, cy=.3, r=.85)}" {ink(OL)}/>'
    return out + gloss(170, 150, 44, 26, -35, .6)


def icon_coin(s):
    return A.coin(s, simple=True)


def icon_star(s):
    d = smooth(star_points(256, 272, 220, 104), t=0.25)
    out = ground_shadow(256, 470, 140, 16)
    out += f'<path d="{d}" fill="{s.radial([(0, "#FFF4A8"), (0.6, "#F5C531"), (1, "#C07F0E")], cx=.4, cy=.35, r=.8)}" {ink(OL)}/>'
    return out + gloss(206, 190, 36, 18, -35, .6)


def icon_empty(s, kind):
    fill = "#D8CCB0"
    if kind == "heart":
        d = heart_path(256, 262, 190)
    else:
        d = quatrefoil(256, 256, 200)
    out = f'<path d="{d}" fill="{fill}"/>'
    out += f'<path d="{d}" fill="none" stroke="#A8987A" stroke-width="12" transform="translate(4,6)" opacity=".5"/>'
    out += f'<path d="{d}" fill="none" stroke="#B8A888" stroke-width="10"/>'
    return out


def icon_check(s):
    d = "M80,270 C120,250 160,300 210,370 C270,240 340,140 440,80 C380,170 300,300 240,450 C200,450 150,330 80,270Z"
    out = f'<path d="{d}" fill="{INK}" transform="translate(8,10)" opacity=".25"/>'
    out += f'<path d="{d}" fill="{s.linear([(0, "#4E9A3A"), (1, "#2B5E20")])}" {ink(10)}/>'
    out += '<path d="M120,272 C150,282 180,320 206,350" stroke="#BFE7A0" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
    return out


def icon_lock(s):
    out = ground_shadow(256, 470, 140, 14)
    out += f'<path d="M160,230 L160,170 C160,60 352,60 352,170 L352,230" stroke="{INK}" stroke-width="66" fill="none"/><path d="M160,230 L160,170 C160,60 352,60 352,170 L352,230" stroke="#B9B2A2" stroke-width="36" fill="none"/>'
    out += f'<rect x="100" y="220" width="312" height="240" rx="40" fill="{s.linear([(0, "#F0CF6A"), (1, "#A8741A")])}" {ink(OL)}/>'
    out += f'<circle cx="256" cy="320" r="30" fill="{INK}"/><path d="M244,330 L236,400 L276,400 L268,330Z" fill="{INK}"/>'
    return out + gloss(150, 260, 20, 40, 20, .5)


def icon_task(s):
    out = ground_shadow(256, 470, 160, 16)
    # 망치
    out += f'<g transform="rotate(-35 256 256)"><rect x="232" y="150" width="48" height="320" rx="18" fill="{s.linear([(0, "#D9A86A"), (1, "#6A4120")], x1=0, y1=0, x2=1, y2=0)}" {ink(OL)}/>'
    out += f'<rect x="130" y="70" width="252" height="110" rx="26" fill="{s.linear([(0, "#C9C2B2"), (1, "#5A544A")])}" {ink(OL)}/>'
    out += '<rect x="150" y="84" width="200" height="16" rx="8" fill="#FFFFFF" opacity=".5"/></g>'
    out += f'<g transform="translate(300,300) scale(.42)">{icon_star(s)}</g>'
    return out


def icon_storybook(s):
    out = ground_shadow(256, 466, 190, 18)
    out += f'<path d="M60,120 C140,90 210,100 256,140 C302,100 372,90 452,120 L452,420 C372,392 302,400 256,440 C210,400 140,392 60,420Z" fill="{s.linear([(0, "#C8664E"), (1, "#7E2E20")])}" {ink(OL)}/>'
    out += f'<path d="M86,128 C150,108 214,118 248,152 L248,404 C210,376 150,368 86,388Z" fill="{HANJI}" {ink(10)}/>'
    out += f'<path d="M426,128 C362,108 298,118 264,152 L264,404 C302,376 362,368 426,388Z" fill="{HANJI}" {ink(10)}/>'
    for y in (190, 240, 290):
        out += f'<path d="M120,{y} C160,{y - 10} 200,{y - 6} 226,{y + 8}" stroke="#B8A888" stroke-width="8" fill="none" stroke-linecap="round"/>'
    out += f'<g transform="translate(296,190) scale(.22)">{A.swallow(s)}</g>'
    out += f'<path d="M256,140 L256,440" stroke="{INK}" stroke-width="10"/>'
    return out


def basic_icon(kind):
    def fn(s):
        sym = ""
        if kind == "play":
            sym = '<path d="M196,140 L376,256 L196,372Z" stroke-linejoin="round"/>'
        elif kind == "home":
            sym = '<path d="M256,110 L400,236 L360,236 L360,390 L290,390 L290,300 L222,300 L222,390 L152,390 L152,236 L112,236Z"/>'
        elif kind == "retry":
            sym = ('<path d="M372,250 A116,116 0 1 1 330,166" fill="none" stroke-width="44" stroke-linecap="round"/>'
                   '<path d="M300,100 L392,150 L316,226Z"/>')
        elif kind == "settings":
            g = polar(256, 256, lambda a: 150 if math.cos(8 * a) > 0.2 else 118, 160)
            sym = f'<path d="{poly_path(g)} M256,206 A50,50 0 1 0 256.1,206Z" fill-rule="evenodd"/>'
        elif kind == "menu":
            sym = "".join(f'<rect x="136" y="{y}" width="240" height="40" rx="20"/>' for y in (150, 236, 322))
        elif kind == "close":
            sym = '<path d="M160,160 L352,352 M352,160 L160,352" fill="none" stroke-width="56" stroke-linecap="round"/>'
        color = RED if kind in ("play", "home", "close") else JADE
        out = f'<rect x="40" y="48" width="432" height="432" rx="110" fill="{darken(color, .35)}" {ink(OL)}/>'
        out += f'<rect x="40" y="32" width="432" height="420" rx="110" fill="{s.linear([(0, lighten(color, .25)), (1, color)])}" {ink(OL)}/>'
        out += f'<g transform="translate(0,-10)" fill="{HANJI}" stroke="{HANJI}">{sym}</g>'
        out += '<rect x="90" y="60" width="200" height="30" rx="15" fill="#FFFFFF" opacity=".3"/>'
        return out
    return fn


# ---------- C-2 틀과 버튼 ----------
def dancheong_corner(x, y, sx, sy, sc=1.0):
    """단청 구름무늬 모서리 장식 (sx, sy = ±1 방향)."""
    g = (f'<path d="M0,0 L120,0 C110,30 80,40 60,34 C40,30 34,40 34,60 C40,80 30,110 0,120Z" fill="{RED}" {ink(8)}/>'
         f'<path d="M14,14 L84,14 C76,30 60,30 48,26 C34,22 24,30 26,46 C30,60 26,76 14,84Z" fill="#4E8B7A" {ink(5)}/>'
         f'<circle cx="34" cy="34" r="12" fill="{YEL}" {ink(5)}/>')
    return f'<g transform="translate({x},{y}) scale({sx * sc},{sy * sc})">{g}</g>'


def knot(cx, top, sc=1.0):
    """매듭 장식 (위쪽 가운데 한 곳에만)."""
    g = (f'<path d="M0,0 L0,40" stroke="{INK}" stroke-width="10"/><path d="M0,0 L0,40" stroke="{RED}" stroke-width="5"/>'
         f'<path d="M0,40 L28,68 L0,96 L-28,68Z" fill="{RED}" {ink(7)}/><path d="M0,52 L16,68 L0,84 L-16,68Z" fill="none" stroke="#F6D7A8" stroke-width="4"/>'
         f'<circle cx="0" cy="104" r="10" fill="{YEL}" {ink(5)}/>'
         f'<path d="M-12,112 L-16,170 L16,170 L12,112Z" fill="{RED}" {ink(6)}/>'
         + "".join(f'<path d="M{x},120 L{x},164" stroke="#7E1A14" stroke-width="3"/>' for x in (-8, 0, 8)))
    return f'<g transform="translate({cx},{top}) scale({sc})">{g}</g>'


def popup_frame(s, with_knot=True):
    """1024×1024, 9-slice 모서리 160px. 매듭은 위쪽 가운데만.
    with_knot=False는 매듭을 뺀 틀(popupFrameBody): 게임 9-slice는 가운데 칸을 늘리므로 매듭(popupKnot)을 따로 얹어요."""
    edge = "M40,70 C30,50 50,36 70,40 L954,40 C974,36 994,50 984,70 L984,954 C994,974 974,988 954,984 L70,984 C50,988 30,974 40,954Z"
    out = f'<path d="{edge}" fill="#000" opacity=".18" transform="translate(6,12)"/>'
    out += f'<path d="{edge}" fill="{HANJI}" filter="{s.paper(.14, .7, 9)}"/>'
    out += f'<path d="{edge}" fill="none" stroke="#C9B58E" stroke-width="10"/>'
    out += '<rect x="80" y="80" width="864" height="864" rx="16" fill="none" stroke="#D9C9A6" stroke-width="6"/>'
    for (x, y, sx, sy) in ((40, 40, 1, 1), (984, 40, -1, 1), (40, 984, 1, -1), (984, 984, -1, -1)):
        out += dancheong_corner(x, y, sx, sy, 1.5)
    if with_knot:
        out += knot(512, 0, 1.5)
    return out


def popup_knot(s):
    """popupFrame의 매듭만 (128×272, 같은 크기). 틀 위쪽 가운데, 윗변에 맞춰 얹어요."""
    return knot(64, 0, 1.5)


def popup_paper(s):
    out = f'<rect x="8" y="8" width="496" height="496" rx="40" fill="#FBF6EA" filter="{s.paper(.1, .8, 4)}"/>'
    return out + '<rect x="8" y="8" width="496" height="496" rx="40" fill="none" stroke="#E1D3B4" stroke-width="8"/>'


def button(color, w, h, lip, pressed=False, ol=OL, deco=True):
    def fn(s):
        r = h * 0.42
        top = lip if pressed else 0
        out = f'<rect x="{ol / 2}" y="{ol / 2 + lip}" width="{w - ol}" height="{h - ol - lip}" rx="{r}" fill="{darken(color, .4)}" {ink(ol)}/>'
        out += f'<rect x="{ol / 2}" y="{ol / 2 + top}" width="{w - ol}" height="{h - ol - lip}" rx="{r}" fill="{s.linear([(0, lighten(color, .22)), (0.6, color), (1, darken(color, .12))])}" {ink(ol)}/>'
        out += f'<rect x="{r}" y="{ol + top + 8}" width="{w - 2 * r}" height="{(h - lip) * 0.16}" rx="{(h - lip) * 0.08}" fill="#FFFFFF" opacity=".3"/>'
        if deco:
            for x in (r * .9, w - r * .9):
                cy = top + (h - lip) / 2
                out += f'<path d="{poly_path(star_points(x, cy, h * .1, h * .04, 4, 0))}" fill="{HANJI}" opacity=".9"/>'
        return out
    return fn


def booster_button(selected=False):
    def fn(s):
        out = f'<circle cx="128" cy="136" r="112" fill="{darken("#8A5630", .3)}" {ink(10)}/>'
        out += f'<circle cx="128" cy="126" r="112" fill="{s.radial([(0, "#FBF3E2"), (1, "#DCCBA6")], cx=.4, cy=.35, r=.8)}" {ink(10)}/>'
        ring = "#F2C230" if selected else "#B08A5A"
        out += f'<circle cx="128" cy="126" r="96" fill="none" stroke="{ring}" stroke-width="{14 if selected else 8}"/>'
        if selected:
            out += f'<circle cx="128" cy="126" r="118" fill="none" stroke="#FFE27A" stroke-width="10" opacity=".9"/>'
            for a in range(0, 360, 45):
                x, y = 128 + 108 * math.cos(math.radians(a)), 126 + 108 * math.sin(math.radians(a))
                out += sparkle(x, y, 12, "#FFF6C8")
        return out
    return fn


def top_bar(s):
    out = f'<rect x="6" y="10" width="1068" height="140" rx="40" fill="{s.linear([(0, "#5A6F86"), (1, "#2F4256")])}" {ink(10)}/>'
    out += '<rect x="30" y="22" width="1020" height="18" rx="9" fill="#FFFFFF" opacity=".18"/>'
    for x in (40, 390, 740):
        out += f'<rect x="{x}" y="36" width="300" height="88" rx="44" fill="#22303E" opacity=".55"/>'
    for x in (8, 1072):
        out += f'<circle cx="{x}" cy="80" r="0"/>'
    out += dancheong_corner(10, 14, 1, 1, .5) + dancheong_corner(1070, 14, -1, 1, .5)
    return out


def hud_panel(s):
    out = f'<rect x="8" y="12" width="984" height="220" rx="44" fill="#000" opacity=".2" transform="translate(0,8)"/>'
    out += f'<rect x="8" y="8" width="984" height="220" rx="44" fill="{HANJI}" filter="{s.paper(.12, .7, 21)}"/>'
    out += f'<rect x="8" y="8" width="984" height="220" rx="44" fill="none" {ink(10)}/>'
    out += '<rect x="24" y="24" width="952" height="188" rx="32" fill="none" stroke="#C9B58E" stroke-width="5"/>'
    for x in (336, 664):
        out += f'<path d="M{x},40 L{x},196" stroke="#B8A47E" stroke-width="6" stroke-linecap="round"/>'
    out += f'<rect x="364" y="30" width="272" height="176" rx="26" fill="{RED}" opacity=".12"/>'
    out += dancheong_corner(8, 8, 1, 1, .55) + dancheong_corner(992, 8, -1, 1, .55)
    return out


def counter_frame(s):
    out = f'<rect x="6" y="10" width="308" height="80" rx="40" fill="#F8F1E0" {ink(8)}/>'
    out += '<rect x="20" y="20" width="280" height="60" rx="30" fill="none" stroke="#D9C9A6" stroke-width="4"/>'
    out += f'<path d="M6,50 C-2,30 14,14 30,22" fill="none" stroke="{RED}" stroke-width="8"/><path d="M314,50 C322,30 306,14 290,22" fill="none" stroke="{RED}" stroke-width="8"/>'
    return out


def ribbon_badge(color):
    def fn(s):
        out = f'<path d="M8,10 L376,10 L350,48 L376,86 L8,86 L34,48Z" fill="{s.linear([(0, lighten(color, .2)), (1, darken(color, .15))])}" {ink(8)}/>'
        out += f'<path d="M40,22 L344,22" stroke="#FFFFFF" stroke-width="6" opacity=".35"/>'
        out += f'<path d="M30,76 L354,76" stroke="{YEL}" stroke-width="4" opacity=".8" stroke-dasharray="10 8"/>'
        return out
    return fn


def banner(color):
    def fn(s):
        out = ""
        for side in (1, -1):
            cx = 512
            x0 = 512 - side * 400
            x1 = 512 - side * 500
            out += f'<path d="M{x0},90 L{x1},90 L{512 - side * 460},150 L{x1},210 L{x0},210Z" fill="{darken(color, .25)}" {ink(10)}/>'
            out += f'<path d="M{x0},210 L{512 - side * 440},240 L{512 - side * 440},190Z" fill="{darken(color, .5)}" {ink(8)}/>'
        out += f'<path d="M100,60 Q512,20 924,60 L924,190 Q512,150 100,190Z" fill="{s.linear([(0, lighten(color, .25)), (0.6, color), (1, darken(color, .15))])}" {ink(12)}/>'
        out += f'<path d="M130,84 Q512,48 894,84" stroke="#FFFFFF" stroke-width="10" fill="none" opacity=".3"/>'
        out += f'<path d="M120,170 Q512,130 904,170" stroke="{YEL}" stroke-width="6" fill="none" stroke-dasharray="16 10" opacity=".8"/>'
        return out
    return fn


def speech_bubble(s):
    d = "M60,20 L452,20 Q492,20 492,60 L492,268 Q492,308 452,308 L180,308 L110,370 L124,308 L60,308 Q20,308 20,268 L20,60 Q20,20 60,20Z"
    out = f'<path d="{d}" fill="#000" opacity=".15" transform="translate(4,8)"/>'
    out += f'<path d="{d}" fill="#FFFDF6" filter="{s.paper(.08, .8, 31)}" {ink(10)}/>'
    return out


def dim_pattern(s):
    out = f'<rect width="512" height="512" fill="#FFFFFF" opacity="0"/>'
    out += f'<rect width="512" height="512" fill="#FFFFFF" opacity=".06" filter="{s.paper(.3, .5, 13, (1, 1, 1))}"/>'
    for (x, y) in ((128, 128), (384, 384)):
        out += f'<path d="{quatrefoil(x, y, 50)}" fill="none" stroke="#FFFFFF" stroke-width="4" opacity=".12"/>'
    return out


# ---------- C-3 연승 박 넝쿨 ----------
def small_gourd(s, x, y, sc, golden=False):
    return A.gourd(s, scale=sc, cx=x, cy=y, rays=golden, pal=None if golden else A.PALE)


def streak(stage):
    def fn(s):
        out = f'<path d="M20,470 Q512,430 1004,470 L1004,500 L20,500Z" fill="#9C7A4A" {ink(10)}/>'
        out += '<path d="M60,462 Q300,446 520,452" stroke="#C8A46E" stroke-width="8" fill="none" opacity=".7"/>'
        if stage == 0:
            out += f'<path d="M512,460 L512,380" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M512,460 L512,380" stroke="#7FB84E" stroke-width="10" stroke-linecap="round"/>'
            out += f'<path d="M512,390 C470,392 440,370 436,330 C476,328 506,350 512,390Z" fill="#9BD27A" {ink(9)}/>'
            out += f'<path d="M512,380 C540,350 580,344 600,358 C584,392 542,398 512,380Z" fill="#9BD27A" {ink(9)}/>'
            return out
        vine = "M100,460 C160,300 300,260 420,250 C560,240 660,180 760,170 C860,160 920,120 960,80"
        L = {1: 0.45, 2: 0.75, 3: 1.0}[stage]
        out += f'<path d="{vine}" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="{L} 1"/>'
        out += f'<path d="{vine}" stroke="#6FA83E" stroke-width="14" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="{L} 1"/>'
        leaves = [(180, 330, -40), (330, 250, 20), (520, 236, -20), (700, 180, 10), (880, 120, -30)]
        for i, (x, y, r) in enumerate(leaves):
            if i / len(leaves) < L:
                out += f'<g transform="translate({x},{y}) rotate({r}) scale(.3)"><path d="{A.LEAF}" transform="translate(-256,-256)" fill="#6FB44A" {ink(40)}/></g>'
        spots = [(330, 350, .4), (620, 320, .44), (880, 260, .52)]
        for i in range(stage):
            x, y, sc = spots[i]
            out += f'<path d="M{x},{y - 150 * sc} L{x},{y - 230 * sc}" stroke="{INK}" stroke-width="10"/>'
            out += small_gourd(s, x, y, sc, golden=(i == 2))
        return out
    return fn


# ---------- C-4 ----------
def win_rays(s):
    out = ""
    for i in range(16):
        out += f'<path d="M512,512 L{512 - 70},0 L{512 + 70},0Z" transform="rotate({i * 22.5} 512 512)"/>'
    g = s.radial([(0, "#FFF6C8", 1), (0.6, "#FFE27A", .7), (1, "#FFD54A", 0)], cx=.5, cy=.5, r=.5)
    return f'<g fill="{g}">{out}</g>'


def confetti(kind):
    def fn(s):
        if kind == "plum":
            p = "".join(f'<circle cx="{128 + 52 * math.cos(math.radians(a))}" cy="{128 + 52 * math.sin(math.radians(a))}" r="46"/>' for a in range(-90, 270, 72))
            return f'<g fill="#F7B6C2" {ink(7)}>{p}</g><circle cx="128" cy="128" r="26" fill="#F6E08A" {ink(5)}/>'
        if kind == "petal":
            return f'<path d="M128,20 C200,60 210,160 128,236 C46,160 56,60 128,20Z" fill="#F7B6C2" {ink(7)}/><path d="M128,60 L128,200" stroke="#E88AA0" stroke-width="5"/>'
        if kind in ("hanjiRed", "hanjiBlue", "hanjiYellow"):
            c = {"hanjiRed": RED, "hanjiBlue": BLUE, "hanjiYellow": YEL}[kind]
            return f'<path d="M30,50 L200,26 L226,120 L210,214 L60,230 L40,150Z" fill="{c}" filter="{s.paper(.2, 1.1, 3)}" {ink(7)}/>'
        if kind == "goldLeaf":
            return f'<path d="M128,24 C190,60 214,140 170,200 C150,226 128,232 128,232 C128,232 106,226 86,200 C42,140 66,60 128,24Z" transform="rotate(30 128 128)" fill="{s.linear([(0, "#FFF0A0"), (1, "#D9A020")])}" {ink(7)}/><path d="M128,50 L128,220" transform="rotate(30 128 128)" stroke="#B07A10" stroke-width="5"/>'
    return fn


def build(add):
    add("C_ui", "iconHeart", 512, 512, icon_heart)
    add("C_ui", "iconCoin", 512, 512, icon_coin)
    add("C_ui", "iconStar", 512, 512, icon_star)
    add("C_ui", "iconHeartEmpty", 512, 512, lambda s: icon_empty(s, "heart"))
    add("C_ui", "iconStarEmpty", 512, 512, lambda s: icon_empty(s, "star"))
    add("C_ui", "iconCheck", 512, 512, icon_check)
    add("C_ui", "iconLock", 512, 512, icon_lock)
    add("C_ui", "iconTask", 512, 512, icon_task)
    add("C_ui", "iconStorybook", 512, 512, icon_storybook)
    for k in ("play", "home", "retry", "settings", "menu", "close"):
        add("C_ui", "icon" + k.capitalize(), 512, 512, basic_icon(k))
    add("C_ui", "popupFrame", 1024, 1024, popup_frame)
    add("C_ui", "popupFrameBody", 1024, 1024, lambda s: popup_frame(s, False))
    add("C_ui", "popupKnot", 128, 272, popup_knot)
    add("C_ui", "popupPaper", 512, 512, popup_paper)
    add("C_ui", "buttonPrimary", 512, 200, button(RED, 512, 200, 26))
    add("C_ui", "buttonPrimaryPressed", 512, 200, button(RED, 512, 200, 26, True))
    add("C_ui", "buttonSecondary", 384, 140, button(JADE, 384, 140, 16, ol=10))
    add("C_ui", "buttonSecondaryPressed", 384, 140, button(JADE, 384, 140, 16, True, ol=10))
    add("C_ui", "buttonDisabled", 512, 200, button("#B8B0A0", 512, 200, 26, deco=False))
    add("C_ui", "buttonBooster", 256, 256, booster_button())
    add("C_ui", "buttonBoosterSelected", 256, 256, booster_button(True))
    add("C_ui", "topBar", 1080, 160, top_bar)
    add("C_ui", "hudPanel", 1000, 240, hud_panel)
    add("C_ui", "counterFrame", 320, 100, counter_frame)
    add("C_ui", "badgeHard", 384, 96, ribbon_badge("#C8352B"))
    add("C_ui", "badgeVeryHard", 384, 96, ribbon_badge("#7A3FB4"))
    add("C_ui", "bannerWin", 1024, 256, banner(RED))
    add("C_ui", "bannerLose", 1024, 256, banner("#5A6F86"))
    add("C_ui", "speechBubble", 512, 384, speech_bubble)
    add("C_ui", "dimPattern", 512, 512, dim_pattern)
    for i in range(4):
        add("C_ui", f"streak{i}", 1024, 512, streak(i))
    add("C_ui", "winRays", 1024, 1024, win_rays)
    for i, k in enumerate(("petal", "plum", "hanjiRed", "hanjiBlue", "hanjiYellow", "goldLeaf"), 1):
        add("C_ui", f"confetti_{i}_{k}", 256, 256, confetti(k))

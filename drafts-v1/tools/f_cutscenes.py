"""F. 컷툰: 인트로(3컷), 봄 손님(5컷), 다친 제비(5컷).

캔버스 1620×2160 (화면에는 가운데 1440×1920). 컷마다 bg / mid / char_<인물> / fg 레이어.
E의 공간 그림(1536×2048)은 1.0547배 하면 캔버스와 꼭 맞아요.
인물은 D 설정화와 같은 함수로 그려서 비율과 얼굴이 같아요.
"""
import math
from common import *
import a_board as A
import d_characters as D
import e_spaces as E

CW, CH = 1620, 2160
K = CW / E.W


def fit(body):
    return f'<g transform="scale({f(K)})">{body}</g>'


def lw(w=7):
    return ink(w)


# ---------- 소품 ----------
def giwajip(s, x, y, sc=1.0):
    """큰 기와집 (놀부네). (x,y)는 기단 가운데 아래."""
    g = f'<rect x="-620" y="-120" width="1240" height="120" fill="#B9B2A2" {lw()}/>'
    for i in range(1, 4):
        g += f'<rect x="{-200 + i * 60 - 60}" y="{-120 + i * 30 - 30}" width="{400 - i * 120 + 120}" height="30" fill="#CFC8B8" {lw(5)}/>'
    g += f'<rect x="-560" y="-560" width="1120" height="440" fill="#EFE7D4" {lw()}/>'
    g += f'<rect x="-300" y="-520" width="600" height="400" fill="#C49A62" {lw(6)}/>'
    for i in range(1, 8):
        g += f'<path d="M-300,{-520 + i * 50} L300,{-520 + i * 50}" stroke="#A07A48" stroke-width="4"/>'
    g += '<rect x="-300" y="-520" width="600" height="200" fill="#3A2A20" opacity=".55"/>'
    for xx in (-540, -300, 300, 540):
        g += f'<rect x="{xx - 16}" y="-560" width="32" height="440" fill="#8A3A2A" {lw(5)}/>'
    for xx in (-480, 360):
        g += f'<rect x="{xx}" y="-460" width="120" height="240" fill="#F7F1E2" {lw(5)}/>'
    g += f'<rect x="-580" y="-600" width="1160" height="46" fill="#4E8B7A" {lw(6)}/>'
    for i in range(12):
        g += f'<rect x="{-560 + i * 96}" y="-596" width="40" height="38" fill="{RED if i % 2 else YEL}" opacity=".85"/>'
    roof = "M-760,-560 C-700,-600 -640,-620 -560,-640 L-420,-820 C-200,-860 200,-860 420,-820 L560,-640 C640,-620 700,-600 760,-560 C600,-590 300,-600 0,-600 C-300,-600 -600,-590 -760,-560Z"
    g += f'<path d="{roof}" fill="{s.linear([(0, "#6E7A84"), (1, "#3E4A54")])}" {lw()}/>'
    for i in range(1, 9):
        g += f'<path d="M{-640 + i * 140},-610 L{-540 + i * 118},-820" stroke="#2E3A44" stroke-width="6" opacity=".6"/>'
    g += f'<path d="M-440,-830 C-200,-870 200,-870 440,-830" stroke="{INK}" stroke-width="40" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def daemun(s, x, y, sc=1.0):
    g = ""
    for side in (-1, 1):
        g += f'<rect x="{side * 260 - (300 if side < 0 else 0) + (0 if side < 0 else 0)}" y="-300" width="300" height="300" fill="#E2D6BC" {lw()}/>'
        g += f'<path d="M{side * 260 - (300 if side < 0 else 0)},-300 L{side * 260 + (0 if side < 0 else 300)},-300 L{side * 260 + (0 if side < 0 else 300) + side * 10},-340 L{side * 260 - (300 if side < 0 else 0) - side * 10},-340Z" fill="#5E6A72" {lw(5)}/>'
    g += f'<rect x="-260" y="-520" width="520" height="520" fill="#3A2A20" {lw()}/>'
    g += f'<rect x="-250" y="-470" width="110" height="470" fill="#A86A3A" {lw(6)}/><rect x="140" y="-470" width="110" height="470" fill="#A86A3A" {lw(6)}/>'
    for xx in (-200, 200):
        for yy in (-380, -120):
            g += f'<circle cx="{xx}" cy="{yy}" r="10" fill="{GOLD}"/>'
    g += f'<path d="M-340,-520 C-200,-560 200,-560 340,-520 L300,-600 C150,-630 -150,-630 -300,-600Z" fill="#4E5A64" {lw()}/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def chest(x, y, sc=1.0):
    g = (f'<rect x="-110" y="-150" width="220" height="150" rx="10" fill="#8A3A2A" {lw()}/>'
         f'<path d="M-110,-150 C-110,-200 110,-200 110,-150Z" fill="#A84A34" {lw()}/>'
         f'<path d="M-110,-110 L110,-110 M-110,-40 L110,-40" stroke="{GOLD}" stroke-width="12"/>'
         f'<rect x="-24" y="-130" width="48" height="50" rx="6" fill="{GOLD}" {lw(5)}/>'
         f'<circle cx="-60" cy="-160" r="18" fill="{GOLD}" {lw(4)}/><circle cx="50" cy="-172" r="14" fill="#FFF" {lw(4)}/>')
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def keyring(x, y, sc=1.0):
    g = f'<circle cx="0" cy="0" r="26" fill="none" stroke="{INK}" stroke-width="16"/><circle cx="0" cy="0" r="26" fill="none" stroke="{GOLD}" stroke-width="8"/>'
    for a in (-30, 20, 70):
        g += f'<g transform="rotate({a})"><path d="M0,26 L0,110" stroke="{INK}" stroke-width="18"/><path d="M0,26 L0,110" stroke="{GOLD}" stroke-width="9"/><path d="M0,90 L24,90 M0,106 L18,106" stroke="{GOLD}" stroke-width="8"/></g>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def bundle(x, y, sc=1.0):
    g = (f'<path d="M-90,0 C-110,-80 -60,-150 0,-150 C60,-150 110,-80 90,0 C60,20 -60,20 -90,0Z" fill="#7A8FB0" {lw()}/>'
         f'<path d="M-40,-150 L-70,-200 M40,-150 L70,-200" stroke="#7A8FB0" stroke-width="26" stroke-linecap="round"/>'
         f'<path d="M-50,-80 l20,20 M20,-60 l20,20 M-10,-110 l20,20" stroke="#E8DCC0" stroke-width="6"/>')
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def snake(x, y, sc=1.0, shadow=False):
    body = "M-260,40 C-200,-60 -120,80 -40,0 C40,-80 120,60 200,-20"
    c = INK if shadow else "#7DB44A"
    op = ' opacity=".35"' if shadow else ""
    g = f'<path d="{body}" stroke="{INK}" stroke-width="{70 if shadow else 80}" fill="none" stroke-linecap="round"{op}/>'
    if not shadow:
        g += f'<path d="{body}" stroke="{c}" stroke-width="58" fill="none" stroke-linecap="round"/>'
        g += f'<path d="{body}" stroke="#C5EA8E" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="20 30"/>'
    g += f'<ellipse cx="240" cy="-40" rx="70" ry="54" fill="{c}" {lw()}{op}/>'
    if not shadow:
        g += f'<circle cx="250" cy="-60" r="24" fill="#FFF" {lw(5)}/><circle cx="256" cy="-58" r="11" fill="{INK}"/>'
        g += f'<circle cx="214" cy="-64" r="20" fill="#FFF" {lw(5)}/><circle cx="218" cy="-62" r="9" fill="{INK}"/>'
        g += f'<path d="M300,-30 l30,6 l-10,10 M330,-24 l10,-10" stroke="#D8442F" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def broom(x, y, sc=1.0, rot=-20):
    return (f'<g transform="translate({f(x)},{f(y)}) rotate({rot}) scale({f(sc)})"><rect x="-9" y="-300" width="18" height="300" fill="#8A6A40" {lw(5)}/>'
            f'<path d="M-30,-20 L30,-20 L60,120 L-60,120Z" fill="#D4B06A" {lw(6)}/></g>')


def plum_branch(s, x, y, sc=1.0, flip=False):
    fl = -1 if flip else 1
    g = f'<path d="M0,0 C120,40 220,20 320,80 M150,30 C200,-30 260,-60 320,-60 M240,50 C280,100 300,160 290,220" stroke="#5E4A38" stroke-width="20" fill="none" stroke-linecap="round"/>'
    for (dx, dy) in ((320, 80), (300, -60), (240, -40), (290, 220), (200, 30), (120, 30), (280, 140), (360, 70)):
        g += "".join(f'<circle cx="{f(dx + 16 * math.cos(math.radians(a)))}" cy="{f(dy + 16 * math.sin(math.radians(a)))}" r="13" fill="#F7C6D0" {lw(3)} stroke-opacity=".4"/>' for a in range(0, 360, 72))
        g += f'<circle cx="{dx}" cy="{dy}" r="7" fill="#E8B030"/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc * fl)},{f(sc)})">{g}</g>'


def willow(x, y, sc=1.0):
    g = ""
    for i in range(9):
        g += f'<path d="M{i * 20},0 C{i * 24 + 10},120 {i * 18 - 10},260 {i * 22},{360 + (i % 3) * 40}" stroke="#8DBA5A" stroke-width="8" fill="none"/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def fly_swallow(s, x, y, sc=1.0, flip=False):
    fl = -1 if flip else 1
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc * fl)},{f(sc)}) translate(-256,-256)">{A.swallow(s)}</g>'


def flowers_fg(s, y=2060, n=9):
    out = ""
    for i in range(n):
        x = 40 + i * 190
        fn = A.blue if i % 2 else A.purple
        out += f'<path d="M{x + 40},{y + 30} L{x + 40},{y + 140}" stroke="#4E9A3A" stroke-width="10"/>'
        out += f'<g transform="translate({x},{y - 40}) scale(.17)">{fn(s)}</g>'
    return out


def grass_fg(y=2100):
    out = ""
    for i in range(40):
        x = i * 42
        out += f'<path d="M{x},2160 q{(i % 3 - 1) * 10},-60 {(i % 2) * 20 - 10},-{90 + (i % 4) * 20}" stroke="#6E9A4A" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return out


def family(s, x, y, sc, expr="happy", kids=True, wife=True, heungbu=True):
    L = {}
    if heungbu:
        L["char_heungbu"] = D.figure(s, "heungbu", "front", expr, x, y, sc)
    if wife:
        L["char_heungbuWife"] = D.figure(s, "heungbuWife", "front", expr, x + 260 * sc / .7, y, sc)
    if kids:
        L["char_kids"] = D.kids_group(s, expr, x + 560 * sc / .7, y, sc * .8)
    return L


def sky_bg(s, season="spring"):
    return fit(E.sky(s, E.W, E.H, season) + E.cloud(200, 320, 1.1) + E.cloud(1100, 220, .9) + E.mountains(s, E.W, 980, BLUE, 200, 0.7, snow=(season == "winter")))


def cg_mid(s, state="done", season="spring"):
    flags = {n: state == "done" for n in E.CG_TASKS}
    body = E.cg_under(s, season, part="mid") + "".join(E.CG_TASKS[n]["fn"](s, flags[n]) for n in sorted(E.CG_TASKS))
    return fit(body)


def ch_mid(s, nest_state="family", babies=3):
    flags = {1: True, 2: True, 3: True, 4: True, 5: True, 6: True}
    body = E.ch_under(s, None, part="mid")
    for n in sorted(E.CH_TASKS):
        if n == 1:
            body += f'<rect x="230" y="560" width="300" height="34" fill="#A07850" {lw()}/><path d="M260,594 L300,650 M500,594 L460,650" stroke="#7A5530" stroke-width="16" stroke-linecap="round"/>'
            continue
        body += E.CH_TASKS[n]["fn"](s, flags[n])
    return fit(body)


# ---------- 컷 ----------
def intro_1(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = fit(E.ground(s, E.W, 1250, E.H - 1250, "#C9B08A")) + giwajip(s, 810, 1440, 1.0)
    L["char_nolbu"] = D.figure(s, "nolbu", "front", "happy", 810, 1330, .75) + chest(810, 1330, 1.0) + keyring(700, 1110, 1.0)
    L.update(family(s, 260, 2020, .55, "surprised"))
    return L


def intro_2(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = fit(E.ground(s, E.W, 1300, E.H - 1300, "#C9B08A")) + daemun(s, 560, 1500, 1.25)
    L["char_nolbu"] = D.figure(s, "nolbu", "front", "happy", 560, 1520, .8)
    hb = bundle(1010, 1640, .75) + D.figure(s, "heungbu", "side", "worried", 960, 1960, .62, flip=True)
    L["char_heungbu"] = hb
    L["char_heungbuWife"] = D.figure(s, "heungbuWife", "side", "worried", 1200, 1990, .6, flip=True)
    L["char_kids"] = D.kids_group(s, "worried", 1260, 2110, .45)
    return L


def intro_3(s):
    L = {"bg": sky_bg(s, "winter")}
    L["mid"] = cg_mid(s, "base", "winter")
    L.update(family(s, 200, 2080, .6, "happy"))
    return L


def spring_1(s):
    L = {"bg": sky_bg(s, "winter")}
    L["mid"] = cg_mid(s, "done", "winter")
    L.update(family(s, 200, 2060, .6, "happy"))
    return L


def spring_2(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = cg_mid(s, "done", "spring")
    L["fg"] = plum_branch(s, -20, 260, 1.3) + willow(1300, -40, 1.2) + flowers_fg(s)
    return L


def spring_3(s):
    L = {"bg": fit(E.sky(s, E.W, E.H, "spring") + E.cloud(100, 500, 1.4) + E.cloud(1000, 900, 1.2) + E.cloud(500, 1400, 1.0))}
    L["mid"] = fit(E.mountains(s, E.W, 1700, BLUE, 160, 2.2))
    L["char_swallows"] = (fly_swallow(s, 520, 640, .9) + fly_swallow(s, 960, 760, .8)
                          + fly_swallow(s, 700, 1040, .45) + fly_swallow(s, 1040, 1160, .42) + fly_swallow(s, 860, 1300, .4))
    return L


def spring_4(s):
    L = {"bg": fit(E.ch_under(s, None, part="bg"))}
    L["mid"] = ch_mid(s)
    L["char_swallows"] = fit(E.nest(s, 380, 560, 1.0, family=False) + D.swallow_char(s, "happy", 250, 560, .42, flip=True) + D.swallow_char(s, "happy", 520, 540, .42, wings="up"))
    L["char_kids"] = D.kids_group(s, "happy", 900, 2240, .9)
    return L


def spring_5(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = cg_mid(s, "done", "spring")
    L["char_heungbu"] = D.figure(s, "heungbu", "front", "surprised", 1240, 1520, .45)
    L["char_swallow"] = D.swallow_char(s, "wink", 760, 1980, 2.3)
    return L


def hurt_1(s):
    L = {"bg": fit(E.ch_under(s, None, part="bg"))}
    L["mid"] = ch_mid(s)
    L["char_swallows"] = fit(E.nest(s, 380, 560, 1.0, family=True))
    L["char_snake"] = snake(1100, 240, 1.0, shadow=True) + snake(1260, 120, .7)
    return L


def hurt_2(s):
    L = {"bg": fit(E.ch_under(s, None, part="bg"))}
    L["mid"] = ch_mid(s)
    L["char_swallows"] = fit(E.nest(s, 380, 560, 1.0, family=True, babies=2, baby_expr="surprised"))
    L["char_baby"] = D.swallow_char(s, "surprised", 700, 1260, .7, wings="up") + "".join(
        f'<path d="M{x},{y} l0,-60" stroke="#FFF" stroke-width="8" stroke-linecap="round" opacity=".8"/>' for (x, y) in ((640, 900), (760, 880), (700, 840)))
    return L


def hurt_3(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = cg_mid(s, "done", "spring")
    L["char_heungbu"] = D.figure(s, "heungbu", "front", "worried", 760, 2080, 1.05) + D.swallow_char(s, "worried", 640, 1830, .5)
    L["char_snake"] = snake(1360, 1420, .55)
    L["char_kids"] = D.kids_group(s, "surprised", 1300, 1900, .5) + broom(1200, 1760, .9, 30)
    return L


def hurt_4(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = cg_mid(s, "done", "spring")
    L.update(family(s, 330, 1880, .7, "worried"))
    plat = (f'<path d="M180,1780 L1440,1780 L1400,1920 L140,1920Z" fill="#C49A62" {lw()}/>'
            f'<path d="M140,1920 L1400,1920 L1400,1970 L140,1970Z" fill="#8A6A40" {lw(6)}/>')
    L["fg"] = plat + D.swallow_char(s, "worried", 800, 1790, .7) + f'<rect x="812" y="1730" width="40" height="44" rx="10" fill="#FBFAF5" {lw(5)}/><path d="M832,1720 L832,1790" stroke="#A07850" stroke-width="8"/>'
    return L


def hurt_5(s):
    L = {"bg": sky_bg(s, "spring")}
    L["mid"] = cg_mid(s, "done", "spring")
    L.update(family(s, 230, 2080, .62, "happy"))
    L["char_baby"] = D.swallow_char(s, "happy", 980, 1200, 1.1, wings="up") + f'<rect x="1010" y="1156" width="40" height="40" rx="10" fill="#FBFAF5" {lw(5)}/>'
    L["fg"] = "".join(E.cloud(x, y, .35, "#FFFFFF") for (x, y) in ((760, 1100), (1240, 1000)))
    return L


CUTS = {
    "intro": [intro_1, intro_2, intro_3],
    "spring_guest": [spring_1, spring_2, spring_3, spring_4, spring_5],
    "hurt_swallow": [hurt_1, hurt_2, hurt_3, hurt_4, hurt_5],
}


def build(add):
    for name, cuts in CUTS.items():
        for i, fn in enumerate(cuts, 1):
            base = f"{name}_{i}"
            # 레이어 이름 목록을 알려고 한 번 그려 봐요
            from common import S
            keys = list(fn(S(CW, CH)).keys())
            for k in keys:
                def layer(s, fn=fn, k=k):
                    body = fn(s)[k]
                    return f'<g filter="{s.paper(.08, .7, 23)}">{body}</g>'
                add("F_cutscenes", f"{base}_{k}", CW, CH, layer)

            def preview(s, fn=fn):
                L = fn(s)
                body = "".join(L[k] for k in L)
                return f'<g filter="{s.paper(.08, .7, 23)}">{body}</g><rect x="90" y="120" width="1440" height="1920" fill="none" stroke="#C8352B" stroke-width="6" stroke-dasharray="30 20"/>'
            add("F_cutscenes", f"{base}_preview", CW, CH, preview)

            def source(s, fn=fn):
                return "".join(group(k, v) for k, v in fn(s).items())
            add("F_cutscenes", base, CW, CH, source, png=False)

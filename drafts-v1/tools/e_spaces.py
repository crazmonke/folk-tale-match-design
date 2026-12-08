"""E. 복원 공간: 흥부네 초가집(chogajip), 처마와 제비 둥지(cheoma).

캔버스 1536×2048. 중요한 것은 가운데 1536×1536 (y 256~1792) 안에 둬요.
과제마다 before/after 레이어를 따로 그리고, after는 "그 자리의 바탕을 다시 칠한 조각 + 새 모습"이라
before를 완전히 덮어요.
"""
import math
from common import *
import a_board as A
import d_characters as D

W, H = 1536, 2048
OLW = 7  # 세계 쪽 먹선 굵기 (1536 기준)


def lw(w=OLW):
    return ink(w)


# ---------- 공통 배경 소품 ----------
def sky(s, w, h, season="spring"):
    top, bot = {"spring": ("#9DB8CC", "#EDE6CF"), "winter": ("#AEB8C2", "#E8E4DA"), "summer": ("#7FA6C4", "#EEE6CC")}[season]
    return f'<rect width="{w}" height="{h}" fill="{s.linear([(0, top), (1, bot)])}"/>'


def mountains(s, w, y, color, amp=180, seed=0, snow=False, layers=2):
    out = ""
    for k in range(layers):
        pts_ = []
        n = 7
        for i in range(n + 1):
            x = i * w / n
            yy = y + k * 90 - amp * (0.5 + 0.5 * math.sin(i * 1.7 + seed + k * 2.1)) * (1 - k * 0.3)
            pts_.append((x, yy))
        d = smooth(pts_, closed=False) + f" L{w},{y + 900} L0,{y + 900}Z"
        c = mix(color, "#EDE6CF", 0.45 - k * 0.25)
        out += f'<path d="{d}" fill="{c}" {lw(5)} stroke-opacity=".35"/>'
        if snow and k == 0:
            for (x, yy) in pts_[1:-1]:
                if yy < y - amp * 0.6:
                    out += f'<path d="M{f(x - 60)},{f(yy + 40)} Q{f(x)},{f(yy - 6)} {f(x + 60)},{f(yy + 40)} Q{f(x)},{f(yy + 20)} {f(x - 60)},{f(yy + 40)}Z" fill="#FBFAF5" opacity=".9"/>'
    return out


def cloud(x, y, sc=1.0, color="#FBF7EE"):
    """민화풍 뭉게구름 (말린 끝)."""
    g = (f'<path d="M0,0 C-10,-50 40,-80 80,-60 C100,-110 180,-110 200,-60 C240,-90 300,-60 290,-10 C330,0 330,50 290,56 L10,56 C-30,56 -40,10 0,0Z" fill="{color}" {lw(5)} stroke-opacity=".5"/>'
         f'<path d="M80,-60 C90,-30 120,-26 132,-44 M200,-60 C196,-30 220,-20 236,-34" fill="none" {lw(4)} stroke-opacity=".4"/>')
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def ground(s, w, y0, h, color="#C9A97A"):
    return f'<rect x="0" y="{y0}" width="{w}" height="{h}" fill="{s.linear([(0, lighten(color, .15)), (1, darken(color, .1))])}"/>'


def tree_bare(x, y, sc=1.0, blossoms=None):
    g = f'<path d="M0,0 C-6,-120 10,-220 -10,-320 M-6,-200 C40,-250 90,-260 120,-300 M-8,-260 C-60,-300 -90,-330 -110,-380 M-10,-320 C10,-370 30,-400 20,-440" stroke="#5E4A38" stroke-width="22" fill="none" stroke-linecap="round"/>'
    if blossoms:
        for (dx, dy) in ((120, -300), (100, -280), (-110, -380), (-90, -350), (20, -440), (30, -410), (60, -260), (-60, -310), (0, -380)):
            g += f'<circle cx="{dx}" cy="{dy}" r="16" fill="{blossoms}" {lw(3)} stroke-opacity=".4"/>'
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)})">{g}</g>'


def stones(xs):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}" fill="#A8A296" {lw(5)}/>' for (x, y, r) in xs)


# ---------- 초가집 ----------
def cg_bg(s, season="winter"):
    out = sky(s, W, H, season)
    out += cloud(160, 300, 1.2) + cloud(1060, 220, 1.0)
    out += mountains(s, W, 820, BLUE, 220, 0.4, snow=(season == "winter"))
    return out


def cg_under(s, season="winter", part="all"):
    out = cg_bg(s, season) if part != "mid" else ""
    if part == "bg":
        return out
    out += tree_bare(1380, 960, 1.1, blossoms=None if season == "winter" else "#F4C6CF")
    out += ground(s, W, 1080, H - 1080)
    out += '<path d="M0,1080 Q768,1050 1536,1080" stroke="#9C7A4A" stroke-width="6" fill="none" opacity=".6"/>'
    # 집 몸체
    out += f'<rect x="380" y="1120" width="780" height="80" fill="#B9B2A2" {lw()}/>'
    for i in range(8):
        out += f'<path d="M{380 + i * 98},1120 L{380 + i * 98 + 20},1200" stroke="#8E877A" stroke-width="5"/>'
    out += f'<rect x="400" y="860" width="740" height="262" fill="#E9DFC6" {lw()}/>'
    out += f'<rect x="610" y="910" width="180" height="200" fill="#F7F1E2" {lw(6)}/>'
    for i in range(1, 4):
        out += f'<path d="M{610 + i * 45},910 L{610 + i * 45},1110 M610,{910 + i * 50} L790,{910 + i * 50}" stroke="#A88A62" stroke-width="5"/>'
    out += f'<rect x="800" y="900" width="160" height="220" fill="#4A3A2C" {lw(6)}/>'
    out += f'<rect x="800" y="1060" width="160" height="60" fill="#B08A5A" {lw(6)}/>'
    for i in range(1, 4):
        out += f'<path d="M800,{1060 + i * 15} L960,{1060 + i * 15}" stroke="#8A6A40" stroke-width="3"/>'
    out += f'<rect x="980" y="930" width="140" height="190" fill="#A07850" {lw(6)}/>'
    for i in range(1, 4):
        out += f'<path d="M{980 + i * 35},930 L{980 + i * 35},1120" stroke="#7A5530" stroke-width="5"/>'
    for x in (400, 600, 795, 965, 1130):
        out += f'<rect x="{x - 4}" y="860" width="22" height="262" fill="#7A5A3A" {lw(5)}/>'
    out += f'<rect x="392" y="860" width="760" height="28" fill="#6A4A2C" {lw(5)}/>'
    # 울타리 (사립문 양옆)
    for x0, x1 in ((1150, 1210), (1490, 1536)):
        for x in range(x0, x1, 14):
            out += f'<path d="M{x},1600 L{x + 4},1290" stroke="#8A6A40" stroke-width="8" stroke-linecap="round"/>'
    out += f'<rect x="1196" y="1250" width="22" height="370" fill="#6A4A2C" {lw(5)}/><rect x="1480" y="1250" width="22" height="370" fill="#6A4A2C" {lw(5)}/>'
    return out


CG_TASKS = {}


def cg_task(n, region, icon_box):
    def deco(fn):
        CG_TASKS[n] = dict(fn=fn, region=region, icon=icon_box)
        return fn
    return deco


@cg_task(1, '<path d="M392,1210 L890,1210 L890,1800 L80,1800 L80,1305 L392,1305Z"/>', (150, 1260, 720, 500))
def cg1(s, after):
    if not after:
        out = stones([(260, 1400, 30), (520, 1560, 40), (760, 1380, 26), (380, 1680, 34), (680, 1700, 22)])
        for (x, y) in ((180, 1420), (330, 1460), (480, 1380), (600, 1460), (720, 1560), (260, 1600), (480, 1680), (800, 1700), (560, 1300), (160, 1720)):
            for k in range(-2, 3):
                out += f'<path d="M{x},{y} q{k * 14},-40 {k * 30},-{70 - abs(k) * 10}" stroke="#7A6A3A" stroke-width="7" fill="none" stroke-linecap="round"/>'
                out += f'<path d="M{x},{y} q{k * 14},-40 {k * 30},-{70 - abs(k) * 10}" stroke="#C9B06A" stroke-width="3" fill="none" stroke-linecap="round"/>'
        return out
    out = ""
    for i, y in enumerate((1330, 1430, 1530, 1630, 1720)):
        out += f'<path d="M{180 + i * 20},{y} Q500,{y - 40} {820 - i * 20},{y}" stroke="#E2C99A" stroke-width="10" fill="none" opacity=".7"/>'
    out += f'<g transform="rotate(-20 760 1500)"><rect x="750" y="1260" width="18" height="300" fill="#8A6A40" {lw(5)}/><path d="M720,1540 L800,1540 L830,1680 L690,1680Z" fill="#D4B06A" {lw(6)}/></g>'
    return out


@cg_task(2, '<path d="M0,900 L325,900 L325,930 L388,930 L388,1300 L0,1300Z"/>', (10, 920, 360, 340))
def cg2(s, after):
    if not after:
        d = "M20,1260 L20,1050 L70,1010 L110,1060 L150,990 L190,1080 L240,1100 L270,1030 L320,1070 L350,1020 L360,1260Z"
        out = f'<path d="{d}" fill="#B89A74" {lw()}/>'
        out += f'<path d="M110,1060 L150,1140 L130,1200" stroke="{INK}" stroke-width="6" fill="none"/>'
        out += f'<path d="M180,1270 C200,1210 280,1200 330,1270Z" fill="#A88A64" {lw(5)}/>'
        out += stones([(60, 1268, 22), (240, 1262, 18)])
        return out
    out = f'<rect x="20" y="1010" width="340" height="250" fill="#C9AE86" {lw()}/>'
    for y in (1060, 1120, 1180):
        for x in range(20, 360, 70):
            out += f'<ellipse cx="{x + 35 + (y // 60 % 2) * 20}" cy="{y}" rx="26" ry="14" fill="#B39672" stroke="#8E7456" stroke-width="3"/>'
    out += f'<path d="M0,1010 L380,1010 L360,960 L20,960Z" fill="#5E6A72" {lw()}/>'
    for x in range(30, 360, 40):
        out += f'<path d="M{x},962 Q{x + 20},1000 {x + 40},962" stroke="#3E4A52" stroke-width="5" fill="none"/>'
    return out


ROOF = "M330,900 C300,760 470,560 768,548 C1066,560 1236,760 1206,900 C1100,880 900,872 768,872 C636,872 436,880 330,900Z"


@cg_task(3, f'<path d="M280,500 L1256,500 L1256,928 L280,928Z"/>', (300, 530, 936, 400))
def cg3(s, after):
    if not after:
        out = f'<path d="{ROOF}" fill="{s.linear([(0, "#8E7E62"), (1, "#5E5040")])}" {lw()}/>'
        for (x, y, r) in ((560, 700, 50), (880, 640, 40), (1000, 790, 56), (700, 810, 34)):
            out += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}" fill="#2E2620" {lw(5)}/>'
            out += f'<path d="M{x - r * .7},{y} L{x + r * .7},{y}" stroke="#7A5A3A" stroke-width="6"/>'
        for i in range(14):
            x = 350 + i * 62
            out += f'<path d="M{x},{884 + (i % 3) * 4} l{(i % 2) * 10 - 5},{18 + (i % 4) * 4}" stroke="#5E5040" stroke-width="8" stroke-linecap="round"/>'
        return out
    out = f'<path d="M322,906 C292,760 466,552 768,540 C1070,552 1244,760 1214,906 C1100,886 900,878 768,878 C636,878 436,886 322,906Z" fill="{s.linear([(0, "#F7D77A"), (0.6, "#E3B54C"), (1, "#B08430")])}" {lw()}/>'
    cp = s.clip(f'<path d="{ROOF}"/>')
    lines = ""
    for i in range(1, 6):
        lines += f'<path d="M{330 + i * 10},{900 - i * 60} Q768,{872 - i * 70 - 40} {1206 - i * 10},{900 - i * 60}" stroke="#9C6E1C" stroke-width="6" fill="none" opacity=".6"/>'
    for i in range(9):
        x = 420 + i * 92
        lines += f'<path d="M{x},560 Q{x + (x - 768) * .2},760 {x + (x - 768) * .35},900" stroke="#9C6E1C" stroke-width="5" fill="none" opacity=".5"/>'
    out += f'<g clip-path="{cp}">{lines}</g>'
    out += f'<path d="M560,572 Q768,520 976,572" stroke="{INK}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M560,572 Q768,520 976,572" stroke="#C99A3A" stroke-width="26" fill="none" stroke-linecap="round" stroke-dasharray="18 10"/>'
    return out


@cg_task(4, '<path d="M1256,600 L1536,600 L1536,1218 L1170,1218 L1170,930 L1256,930Z"/>', (1170, 650, 260, 560))
def cg4(s, after):
    if not after:
        out = f'<g transform="rotate(70 1320 1170)"><rect x="1280" y="890" width="80" height="280" fill="#9A8A74" {lw()}/></g>'
        out += stones([(1240, 1196, 22), (1350, 1200, 18)])
        out += f'<path d="M1180,1130 L1240,1080 L1300,1130Z" fill="#2E2620" {lw(5)}/><path d="M1240,1080 L1250,1110 L1236,1130" stroke="#B9B2A2" stroke-width="4" fill="none"/>'
        return out
    out = ""
    for i, (x, y, r) in enumerate(((1340, 700, 40), (1300, 660, 34), (1360, 680, 28))):
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F4F0E6" opacity=".85" {lw(4)} stroke-opacity=".3"/>'
    out += f'<rect x="1280" y="740" width="80" height="440" fill="#B5A58C" {lw()}/>'
    for y in range(780, 1180, 50):
        out += f'<path d="M1280,{y} L1360,{y}" stroke="#8E7E62" stroke-width="5"/>'
    out += f'<rect x="1264" y="726" width="112" height="30" rx="6" fill="#5E6A72" {lw(6)}/>'
    out += f'<path d="M1180,1130 Q1240,1060 1300,1130Z" fill="#3A2A20" {lw(5)}/><ellipse cx="1240" cy="1118" rx="26" ry="12" fill="#F08A2A"/><ellipse cx="1240" cy="1114" rx="12" ry="6" fill="#FFE27A"/>'
    return out


@cg_task(5, '<path d="M1180,1220 L1520,1220 L1520,1640 L1190,1640 L1190,1500 L870,1500 L870,1780 L1190,1780 L1190,1640"/>', (870, 1230, 650, 550))
def cg5(s, after):
    if not after:
        out = f'<path d="M1218,1250 L1230,1300 M1480,1250 L1470,1310" stroke="#5E4A38" stroke-width="10" stroke-linecap="round"/>'
        return out
    out = f'<path d="M1222,1290 L1400,1320 L1400,1610 L1222,1600Z" fill="#C9A66A" {lw()}/>'
    for i in range(12):
        x = 1232 + i * 14
        out += f'<path d="M{x},{1296 + i * 2} L{x},{1600 + i * 0.8}" stroke="#8A6A40" stroke-width="5"/>'
    out += f'<path d="M1222,1380 L1400,1400 M1222,1520 L1400,1530" stroke="#6A4A2C" stroke-width="10"/>'
    # 평상
    out += f'<path d="M890,1560 L1170,1560 L1150,1620 L870,1620Z" fill="#C49A62" {lw()}/>'
    out += f'<path d="M870,1620 L1150,1620 L1150,1646 L870,1646Z" fill="#8A6A40" {lw(6)}/>'
    for x in (890, 1130):
        out += f'<rect x="{x - 4}" y="1646" width="22" height="90" fill="#7A5A3A" {lw(5)}/>'
    for i in range(1, 6):
        out += f'<path d="M{890 + i * 46},1562 L{870 + i * 46},1618" stroke="#8A6A40" stroke-width="4"/>'
    return out


@cg_task(6, '<rect x="405" y="930" width="200" height="130"/>', (405, 930, 200, 130))
def cg6(s, after):
    if not after:
        out = ""
        cx, cy = 420, 940
        for a in range(0, 91, 18):
            r = math.radians(a)
            out += f'<path d="M{cx},{cy} L{f(cx + 160 * math.cos(r))},{f(cy + 100 * math.sin(r))}" stroke="#FFFFFF" stroke-width="3" opacity=".9"/>'
        for k in (40, 80, 120):
            p = [(cx + k * math.cos(math.radians(a)), cy + k * 0.62 * math.sin(math.radians(a))) for a in range(0, 91, 18)]
            out += f'<path d="{smooth(p, closed=False)}" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".9"/>'
        out += f'<circle cx="540" cy="1005" r="10" fill="{INK}"/><path d="M530,1000 l-14,-8 M530,1010 l-14,6 M550,1000 l14,-8 M550,1010 l14,6" stroke="{INK}" stroke-width="3"/>'
        out += '<rect x="430" y="975" width="120" height="50" fill="#9A8A74" opacity=".35"/>'
        return out
    out = f'<rect x="440" y="995" width="130" height="22" fill="#A07850" {lw(5)}/>'
    out += f'<path d="M450,1017 L470,1041 M560,1017 L540,1041" stroke="#7A5530" stroke-width="10" stroke-linecap="round"/>'
    return out


# ---------- 처마와 제비 둥지 ----------
def ch_under(s, season=None, part="all"):
    out = ""
    if part != "mid":
        out += sky(s, W, H, "spring") + mountains(s, W, 900, BLUE, 140, 1.3)
    if part == "bg":
        return out
    out += ground(s, W, 1150, H - 1150, "#C9A97A")
    # 집 벽 (왼쪽~가운데)
    out += f'<rect x="0" y="380" width="1100" height="800" fill="#E9DFC6" {lw()}/>'
    out += f'<rect x="1060" y="380" width="44" height="820" fill="#7A5A3A" {lw(6)}/>'
    out += f'<rect x="160" y="700" width="320" height="300" fill="#F7F1E2" {lw(6)}/>'
    for i in range(1, 5):
        out += f'<path d="M{160 + i * 64},700 L{160 + i * 64},1000 M160,{700 + i * 60} L480,{700 + i * 60}" stroke="#A88A62" stroke-width="5"/>'
    out += f'<rect x="0" y="1160" width="1110" height="60" fill="#B9B2A2" {lw()}/>'
    # 처마 (지붕 아래면과 서까래)
    out += f'<path d="M0,0 L1536,0 L1536,300 Q768,360 0,330Z" fill="{s.linear([(0, "#E3B54C"), (1, "#B08430")])}" {lw()}/>'
    out += f'<path d="M0,330 Q768,360 1536,300 L1536,380 Q768,430 0,400Z" fill="#6A4A2C" {lw()}/>'
    for i in range(16):
        x = 40 + i * 96
        y = 380 + 20 * math.sin(x / 1536 * math.pi)
        out += f'<circle cx="{x}" cy="{f(y)}" r="22" fill="#C9A06A" {lw(5)}/><circle cx="{x}" cy="{f(y)}" r="9" fill="none" stroke="#8A6A40" stroke-width="3"/>'
    for i in range(20):
        out += f'<path d="M{i * 80},{300 + (i % 3) * 6} l{(i % 2) * 8 - 4},28" stroke="#9C6E1C" stroke-width="6" stroke-linecap="round"/>'
    return out


CH_TASKS = {}


def ch_task(n, region, icon_box):
    def deco(fn):
        CH_TASKS[n] = dict(fn=fn, region=region, icon=icon_box)
        return fn
    return deco


def nest(s, x, y, sc=1.0, family=True, babies=3, baby_expr="happy"):
    out = ""
    if family:
        for i in range(babies):
            bx = x - 70 + i * 70
            out += D.swallow_char(s, baby_expr, bx, y - 20, 0.32 * sc / 1.0, flip=(i % 2 == 0), wings="folded")
    out += f'<path d="M{x - 140 * sc},{y - 30 * sc} Q{x},{y + 120 * sc} {x + 140 * sc},{y - 30 * sc} Q{x},{y + 10 * sc} {x - 140 * sc},{y - 30 * sc}Z" fill="#9C7A54" {lw()}/>'
    for k in range(5):
        out += f'<path d="M{x - 120 * sc + k * 50 * sc},{y - 10 * sc} q{30 * sc},{20 * sc} {60 * sc},0" stroke="#7A5A3A" stroke-width="6" fill="none"/>'
    return out


@ch_task(1, '<rect x="170" y="400" width="400" height="330"/>', (170, 400, 400, 330))
def ch1(s, after):
    if not after:
        return f'<circle cx="300" cy="470" r="8" fill="#5E5E5E"/><circle cx="430" cy="476" r="8" fill="#5E5E5E"/><path d="M280,440 l10,60 M420,446 l6,50" stroke="#9A8A74" stroke-width="10" opacity=".5"/>'
    out = f'<rect x="230" y="560" width="300" height="34" fill="#A07850" {lw()}/>'
    out += f'<path d="M260,594 L300,650 M500,594 L460,650" stroke="#7A5530" stroke-width="16" stroke-linecap="round"/>'
    out += nest(s, 380, 560, 1.0)
    out += D.swallow_char(s, "happy", 250, 560, .42, flip=True)
    out += D.swallow_char(s, "happy", 530, 560, .42)
    return out


@ch_task(2, '<rect x="680" y="380" width="856" height="330"/>', (690, 390, 840, 300))
def ch2(s, after):
    if not after:
        out = f'<path d="M700,430 Q1000,520 1300,470 L1500,560" stroke="{INK}" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M700,430 Q1000,520 1300,470 L1500,560" stroke="#8A7A5A" stroke-width="22" fill="none" stroke-linecap="round"/>'
        for x in (760, 880, 1000):
            out += f'<path d="M{x},470 C{x - 6},560 {x + 6},620 {x},690" stroke="#8E8676" stroke-width="16" opacity=".45" stroke-linecap="round"/>'
        return out
    out = f'<path d="M700,440 L1500,440" stroke="{INK}" stroke-width="44" stroke-linecap="round"/><path d="M700,440 L1500,440" stroke="#7DB44A" stroke-width="30" stroke-linecap="round"/>'
    out += '<path d="M700,432 L1500,432" stroke="#C5EA8E" stroke-width="8" stroke-linecap="round"/>'
    for x in (900, 1100, 1300):
        out += f'<path d="M{x},418 L{x},462" stroke="#2F6E1E" stroke-width="8"/>'
    out += f'<path d="M1490,440 L1490,690" stroke="{INK}" stroke-width="40"/><path d="M1490,440 L1490,690" stroke="#7DB44A" stroke-width="26"/>'
    return out


@ch_task(3, '<rect x="1040" y="1080" width="496" height="480"/>', (1110, 1130, 420, 400))
def ch3(s, after):
    def jar_(x, y, sc, rot=0, cracked=False):
        return f'<g transform="translate({x},{y}) rotate({rot}) scale({sc}) translate(-256,-474)">{A.jar(s, cracked)}</g>'
    if not after:
        return jar_(1200, 1420, .32, -70, True) + jar_(1330, 1480, .42, 10) + jar_(1460, 1400, .28, 60, True) + f'<g transform="translate(1180,1340) scale(.3)">{A.jar_shards(s)}</g>'
    out = f'<path d="M1120,1460 L1520,1460 L1520,1520 L1120,1520Z" fill="#B9B2A2" {lw()}/>'
    out += jar_(1180, 1360, .2) + jar_(1290, 1360, .26) + jar_(1420, 1360, .34)
    out += jar_(1220, 1470, .3) + jar_(1380, 1470, .38)
    return out


@ch_task(4, '<rect x="60" y="1480" width="580" height="420"/>', (70, 1490, 560, 400))
def ch4(s, after):
    bed = f'<path d="M80,1700 Q350,1640 620,1700 L620,1860 Q350,1900 80,1860Z" fill="#8A6A48" {lw()}/>'
    if not after:
        return bed + "".join(f'<path d="M{x},{y} q20,-10 40,0" stroke="#6A4A2C" stroke-width="6" fill="none"/>' for (x, y) in ((160, 1740), (300, 1780), (460, 1730), (520, 1820), (220, 1830)))
    out = bed + f'<path d="M80,1700 Q350,1640 620,1700" stroke="#B9B2A2" stroke-width="20" fill="none"/>'
    spots = [(140, 1650, "blue"), (240, 1600, "purple"), (350, 1640, "blue"), (460, 1590, "purple"), (560, 1650, "blue"), (190, 1760, "purple"), (320, 1740, "blue"), (440, 1760, "purple"), (550, 1770, "blue")]
    for (x, y, k) in spots:
        out += f'<path d="M{x},{y + 40} L{x},{y + 110}" stroke="#4E9A3A" stroke-width="10"/>'
        fn = A.blue if k == "blue" else A.purple
        out += f'<g transform="translate({x - 40},{y - 40}) scale(.16)">{fn(s)}</g>'
    return out


@ch_task(5, '<rect x="540" y="980" width="496" height="400"/>', (550, 990, 500, 380))
def ch5(s, after):
    posts = f'<rect x="580" y="1040" width="22" height="320" fill="#7A5A3A" {lw(5)}/><rect x="1000" y="1040" width="22" height="320" fill="#7A5A3A" {lw(5)}/>'
    if not after:
        return posts
    out = posts + f'<path d="M590,1060 Q800,1110 1010,1060" stroke="{INK}" stroke-width="8" fill="none"/>'
    for (x, w, h) in ((640, 100, 150), (770, 120, 120), (910, 80, 130)):
        y = 1060 + 50 * math.sin((x - 590) / 420 * math.pi) * 0.9
        out += f'<path d="M{x},{f(y)} L{x + w},{f(y + 4)} L{x + w + 6},{f(y + h)} L{x - 6},{f(y + h - 6)}Z" fill="#FBFAF5" {lw(6)}/>'
        out += f'<path d="M{x + 10},{f(y + 40)} L{x + w - 10},{f(y + 44)}" stroke="#DCD6C6" stroke-width="5"/>'
    out += D.swallow_char(s, "happy", 860, 1100, .4)
    return out


@ch_task(6, '<rect x="690" y="1580" width="380" height="300"/>', (700, 1590, 360, 280))
def ch6(s, after):
    if not after:
        return stones([(760, 1760, 28), (900, 1800, 22), (1000, 1720, 18)]) + f'<path d="M740,1700 q40,-30 80,0 M900,1680 q30,-20 60,0" stroke="#6A4A2C" stroke-width="6" fill="none"/>'
    out = f'<ellipse cx="800" cy="1760" rx="80" ry="36" fill="#5E3A26" {lw()}/><ellipse cx="800" cy="1748" rx="64" ry="22" fill="#8EC0E0"/><ellipse cx="780" cy="1742" rx="20" ry="6" fill="#FFF" opacity=".7"/>'
    out += f'<ellipse cx="970" cy="1790" rx="80" ry="30" fill="#E8DCC0" {lw()}/>'
    for i in range(14):
        out += f'<ellipse cx="{930 + (i * 37) % 80}" cy="{1780 + (i * 13) % 16}" rx="8" ry="5" fill="#E8C66A" {lw(2)}/>'
    return out


SPACES = {"chogajip": (cg_under, CG_TASKS, "winter"), "cheoma": (ch_under, CH_TASKS, None)}


def scene_layers(s, space, done_flags=None, season=None):
    """바탕 + 과제마다 before/after (done_flags[i]가 참이면 after)."""
    under_fn, tasks, default_season = SPACES[space]
    under = under_fn(s, season or default_season)
    out = under
    for n in sorted(tasks):
        after = bool(done_flags and done_flags.get(n))
        out += tasks[n]["fn"](s, after)
    return out


def chogajip_scene(s, w, h, state="done", people=False, season=None):
    flags = {n: state == "done" for n in CG_TASKS}
    sc = max(w / W, h / H)
    dx = (w - W * sc) / 2
    return f'<g transform="translate({f(dx)},0) scale({f(sc)})">{scene_layers(s, "chogajip", flags, season or ("spring" if state == "done" else "winter"))}</g>'


def paper_over(s, body):
    return f'<g filter="{s.paper(.09, .7, 17)}">{body}</g>'


def build(add):
    for space, (under_fn, tasks, season) in SPACES.items():
        def base(s, space=space):
            return paper_over(s, scene_layers(s, space, {}))

        def done(s, space=space):
            return paper_over(s, scene_layers(s, space, {n: True for n in SPACES[space][1]}, "spring"))
        add("E_spaces", f"{space}_base", W, H, base)
        add("E_spaces", f"{space}_done", W, H, done)
        for n, t in tasks.items():
            def before(s, t=t):
                return paper_over(s, t["fn"](s, False))

            def after(s, t=t, space=space):
                uf, _, se = SPACES[space]
                under = uf(s, se)
                cp = s.clip(t["region"])
                return paper_over(s, f'<g clip-path="{cp}">{under}</g>' + t["fn"](s, True))

            def icon(s, t=t):
                x, y, w, h = t["icon"]
                k = 220 / max(w, h)
                body = t["fn"](s, True)
                return (f'<circle cx="128" cy="128" r="122" fill="{HANJI}" {lw(6)}/>'
                        f'<g transform="translate({f(128 - (x + w / 2) * k)},{f(128 - (y + h / 2) * k)}) scale({f(k)})">{body}</g>')
            add("E_spaces", f"{space}_task{n}_before", W, H, before)
            add("E_spaces", f"{space}_task{n}_after", W, H, after)
            add("E_spaces", f"{space}_task{n}_icon", 256, 256, icon)

        def source(s, space=space):
            uf, tk, se = SPACES[space]
            out = group("base_under", uf(s, se))
            for n in sorted(tk):
                out += group(f"task{n}_before", tk[n]["fn"](s, False))
                out += group(f"task{n}_after", tk[n]["fn"](s, True), ' display="none"')
            return out
        add("E_spaces", space, W, H, source, png=False)

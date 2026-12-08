"""H. 앱 아이콘, 로고, 로딩, 스토어 배경."""
import math
from common import *
import a_board as A
import c_ui as C
import d_characters as D
import e_spaces as E
import f_cutscenes as F

KO_FONT = "'AppleMyungjo', 'Apple SD Gothic Neo', serif"
EN_FONT = "Georgia, 'Times New Roman', serif"


def app_icon(s):
    out = f'<rect width="1024" height="1024" fill="{s.radial([(0, "#C9DDEA"), (0.7, "#7FA6C4"), (1, "#3E5C76")], cx=.5, cy=.4, r=.8)}"/>'
    out += f'<g filter="{s.paper(.1, .6, 4)}"><rect width="1024" height="1024" fill="#FFFFFF" opacity=".01"/></g>'
    out += E.cloud(60, 220, 1.0) + E.cloud(700, 150, .8)
    out += f'<g transform="translate(512,600) scale(1.25) translate(-256,-256)">{A.gourd(s)}</g>'
    out += f'<g transform="translate(700,330) scale(.9) rotate(-12) translate(-256,-256)">{A.swallow(s)}</g>'
    out += f'<path d="M0,900 Q512,840 1024,900 L1024,1024 L0,1024Z" fill="#6FA83E" {ink(10)}/>'
    return out


def plate(s, w, h):
    out = f'<path d="M40,{h * .2} Q{w / 2},0 {w - 40},{h * .2} L{w - 20},{h * .8} Q{w / 2},{h} 20,{h * .8}Z" fill="{HANJI}" filter="{s.paper(.12, .7, 6)}" {ink(10)}/>'
    out += C.dancheong_corner(30, h * .2, 1, 1, .8) + C.dancheong_corner(w - 30, h * .2, -1, 1, .8)
    return out


def logo(text, font, size, w=1600, h=640):
    def fn(s):
        out = plate(s, w, h)
        out += f'<g transform="translate({w - 250},{h * .32}) scale(.5) translate(-256,-256)">{A.gourd(s, rays=False)}</g>'
        out += f'<g transform="translate(200,{h * .25}) scale(.45) rotate(-15) translate(-256,-256)">{A.swallow(s)}</g>'
        t = f'x="{w / 2}" y="{h * .66}" text-anchor="middle" font-family="{font}" font-weight="700" font-size="{size}"'
        out += f'<text {t} fill="none" stroke="{INK}" stroke-width="26" stroke-linejoin="round">{text}</text>'
        out += f'<text {t} fill="{s.linear([(0, "#F06A4E"), (1, "#9A2E22")])}">{text}</text>'
        return out
    return fn


def loading(s):
    out = F.fit(E.cg_bg(s, "spring")) if False else ""
    out += E.chogajip_scene(s, 1242, 2208, "done", season="spring")
    out += f'<rect width="1242" height="900" fill="{s.linear([(0, HANJI, .85), (1, HANJI, 0)])}"/>'
    for (x, y, sc) in ((300, 1100, .5), (900, 980, .4), (640, 1250, .3)):
        out += F.fly_swallow(s, x, y, sc)
    out += f'<rect x="0" y="1900" width="1242" height="308" fill="{s.linear([(0, INK, 0), (1, INK, .45)])}"/>'
    return out


def store_bg(i):
    W2, H2 = 1242, 2688
    themes = [("#9DB8CC", "#F1EAD9", "cloud"), ("#F1EAD9", "#E3C9A0", "gourd"), ("#BFD7C4", "#F1EAD9", "flower"),
              ("#E8B0A0", "#F1EAD9", "swallow"), ("#3E5C76", "#7FA6C4", "night")]
    top, bot, motif = themes[i]

    def fn(s):
        out = f'<rect width="{W2}" height="{H2}" fill="{s.linear([(0, top), (1, bot)])}" filter="{s.paper(.08, .6, 3 + i)}"/>'
        if motif == "cloud":
            out += "".join(E.cloud(x, y, sc) for (x, y, sc) in ((60, 300, 1.3), (800, 520, 1.0), (100, 2300, 1.2), (850, 2450, 1.1)))
        elif motif == "gourd":
            out += f'<g transform="translate(1100,300) scale(.6) translate(-256,-256)">{A.gourd(s)}</g>' + C.streak(3)(s).replace("", "") if False else ""
            out += f'<g transform="translate(-60,2150) scale(1.3)">{C.streak(3)(s)}</g>'
            out += f'<g transform="translate(1080,360) scale(.6) translate(-256,-256)">{A.gourd(s)}</g>'
        elif motif == "flower":
            out += F.flowers_fg(s, 2500, 8) + "".join(f'<g transform="translate({x},{y}) scale(.3)">{fn_(s)}</g>' for (x, y, fn_) in ((60, 200, A.blue), (1050, 380, A.purple), (980, 120, A.white)))
        elif motif == "swallow":
            out += "".join(F.fly_swallow(s, x, y, sc, fl) for (x, y, sc, fl) in ((200, 300, .5, False), (1040, 500, .4, True), (1000, 2400, .55, True)))
            out += F.plum_branch(s, -40, 2200, 1.4)
        elif motif == "night":
            out += f'<circle cx="980" cy="320" r="140" fill="#FBF3D8" {ink(8)}/>'
            import random
            random.seed(5)
            for k in range(36):
                out += sparkle(random.uniform(60, W2 - 60), random.uniform(80, 1100), random.uniform(8, 20), "#FFF6C8", .8)
            out += F.fly_swallow(s, 300, 600, .45) + E.cloud(100, 2300, 1.3, "#C9D6E2") + E.cloud(760, 2450, 1.1, "#C9D6E2")
            out += f'<g transform="translate(0,1500) scale(.81)">{E.cg_under(s, "spring", part="mid")}</g>' if False else ""
        out += f'<rect x="20" y="20" width="{W2 - 40}" height="{H2 - 40}" rx="40" fill="none" stroke="{RED}" stroke-width="10" opacity=".6"/>'
        out += C.dancheong_corner(20, 20, 1, 1, 1.4) + C.dancheong_corner(W2 - 20, 20, -1, 1, 1.4) + C.dancheong_corner(20, H2 - 20, 1, -1, 1.4) + C.dancheong_corner(W2 - 20, H2 - 20, -1, -1, 1.4)
        return out
    return fn


def build(add):
    add("H_store", "appIcon", 1024, 1024, app_icon)
    add("H_store", "logo_ko", 1600, 640, logo("포크테일 매치", KO_FONT, 190))
    add("H_store", "logo_en", 1600, 640, logo("Folk Tale Match", EN_FONT, 170))
    add("H_store", "loading", 1242, 2208, loading)
    for i in range(5):
        add("H_store", f"storeBg_{i + 1}", 1242, 2688, store_bg(i))

"""D. 캐릭터: 설정화(정면·옆·뒤·색 지정표), 표정별 상반신, 부위별 레이어 원본.

좌표: 발 가운데가 (0,0), 위쪽이 음수. 머리 지름 300, 전체 약 2.1등신.
외곽선은 상반신 1024px 기준 약 9px가 되게 맞춰요 (명세서 5절 D).
"""
import math
from common import *
import a_board as A

SKIN = "#F3D2B0"
HAIR = "#2B2522"
CHEEK = "#F29A8A"

CHARS = {
    "heungbu": dict(name="흥부", skin=SKIN, hair="topknot_band", top="#EFE6D2", bottom="#E2D6BC", sash="#8C7A64",
                    patches=["#8FA3B8", "#B79B7A"], kind="pants", prop="homi", shoes="#C9A66A"),
    "heungbuWife": dict(name="흥부 아내", skin=SKIN, hair="bun", top="#EDE3CF", bottom="#9A7A86", sash="#8A4A5A",
                        patches=["#B79B7A", "#8FA3B8"], kind="skirt", prop="clasp", shoes="#6A5A50"),
    "nolbu": dict(name="놀부", skin="#F0C9A2", hair="gat", top="#34508A", bottom="#34508A", sash="#B5523B",
                  patches=[], kind="robe", prop="fan", fat=True, beard=True, shoes="#2E2A27", sly=True),
    "nolbuWife": dict(name="놀부 아내", skin="#F5D6B8", hair="bun_rich", top="#E8B84A", bottom="#B5523B", sash="#3E7A5C",
                      patches=[], kind="skirt", prop="clasp", shoes="#3E5C76", sly=True, rouge=True),
    "dokkaebi": dict(name="도깨비", skin="#D98A6A", hair="curly_horn", top="#6E8A4E", bottom="#8A7458", sash="#D9A441",
                     patches=[], kind="shorts", prop="club", ears="pointy", shoes=None, fang=True),
}

LW = 9  # 외곽선 (상반신 1024 기준으로 보이도록 원본 좌표에서 조금 굵게)


def L(w=LW):
    return ink(w)


# ---------- 얼굴 ----------
def eyes(spec, expr, view, closed=False):
    xs = [-58, 58] if view == "front" else [70]
    y = -455
    out = ""
    for x in xs:
        if closed or (expr == "happy" and spec.get("sly")):
            out += f'<path d="M{x - 24},{y} Q{x},{y - 22} {x + 24},{y}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            continue
        if expr == "surprised":
            out += f'<ellipse cx="{x}" cy="{y - 6}" rx="26" ry="32" fill="#FFFFFF" {L(7)}/><circle cx="{x}" cy="{y - 2}" r="11" fill="{INK}"/>'
        elif expr == "worried":
            out += f'<ellipse cx="{x}" cy="{y + 4}" rx="15" ry="19" fill="{INK}"/><circle cx="{x - 5}" cy="{y - 4}" r="5" fill="#FFF"/>'
        else:
            out += f'<ellipse cx="{x}" cy="{y}" rx="17" ry="22" fill="{INK}"/><circle cx="{x - 6}" cy="{y - 8}" r="7" fill="#FFF"/><circle cx="{x + 6}" cy="{y + 8}" r="3" fill="#FFF"/>'
    return out


def brows(spec, expr, view):
    xs = [-58, 58] if view == "front" else [70]
    y = -505
    out = ""
    for i, x in enumerate(xs):
        side = -1 if (view == "front" and i == 0) else 1
        if expr == "surprised":
            d = f"M{x - 26},{y - 14} Q{x},{y - 34} {x + 26},{y - 14}"
        elif expr == "worried":
            d = f"M{x - 26 * side},{y - 16} L{x + 26 * side},{y + 2}" if view == "front" else f"M{x - 26},{y + 2} L{x + 26},{y - 14}"
            d = f"M{x - 26},{y + (2 if side < 0 else -16)} L{x + 26},{y + (-16 if side < 0 else 2)}"
        elif spec.get("sly"):
            d = f"M{x - 28},{y + (-14 if side < 0 else 6)} L{x + 28},{y + (6 if side < 0 else -14)}"
        else:
            d = f"M{x - 24},{y} Q{x},{y - 14} {x + 24},{y}"
        w = 16 if spec.get("fat") else 11
        out += f'<path d="{d}" stroke="{INK}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    return out


def mouth(spec, expr, view):
    x = 0 if view == "front" else 86
    y = -392
    if expr == "happy":
        w = 52 if spec.get("sly") else 38
        out = f'<path d="M{x - w},{y - 8} Q{x},{y + 58} {x + w},{y - 8}Z" fill="#8A2A22" {L(7)}/>'
        if spec.get("sly") or spec.get("fang"):
            out += f'<path d="M{x - w + 8},{y - 4} L{x + w - 8},{y - 4} L{x + w - 14},{y + 8} L{x - w + 14},{y + 8}Z" fill="#FFF"/>'
        else:
            out += f'<ellipse cx="{x}" cy="{y + 22}" rx="{w * .5}" ry="10" fill="#E86A5E"/>'
        if spec.get("fang"):
            out += f'<path d="M{x - 22},{y - 4} L{x - 14},{y + 16} L{x - 6},{y - 4}Z" fill="#FFF" {L(3)}/>'
        return out
    if expr == "surprised":
        return f'<ellipse cx="{x}" cy="{y + 8}" rx="20" ry="26" fill="#8A2A22" {L(7)}/>'
    return f'<path d="M{x - 32},{y + 8} Q{x - 16},{y - 6} {x},{y + 8} Q{x + 16},{y + 22} {x + 32},{y + 8}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'


def face(s, spec, view):
    sk = spec["skin"]
    out = ""
    if view == "back":
        return f'<ellipse cx="0" cy="-460" rx="152" ry="146" fill="{sk}" {L()}/>'
    ears = ""
    ex = [-150, 150] if view == "front" else [-10]
    for x in ex:
        if spec.get("ears") == "pointy":
            d = f"M{x},-480 L{x + (60 if x > 0 else -60)},-500 L{x},-420Z" if view == "front" else "M-20,-490 L-90,-520 L-20,-420Z"
            ears += f'<path d="{d}" fill="{sk}" {L()}/>'
        else:
            ears += f'<ellipse cx="{x}" cy="-450" rx="26" ry="34" fill="{sk}" {L()}/><path d="M{x - 6},-462 Q{x + 6},-450 {x - 4},-436" stroke="{darken(sk, .25)}" stroke-width="5" fill="none"/>'
    out += ears
    if view == "front":
        out += f'<ellipse cx="0" cy="-460" rx="152" ry="146" fill="{sk}" {L()}/>'
    else:
        d = "M-130,-540 C-110,-600 40,-620 110,-560 C140,-530 146,-500 140,-470 L160,-440 L138,-428 C140,-370 90,-320 10,-318 C-90,-318 -150,-380 -150,-460 C-150,-500 -142,-520 -130,-540Z"
        out += f'<path d="{d}" fill="{sk}" {L()}/>'
    out += s.shade(f'<ellipse cx="0" cy="-460" rx="152" ry="146"/>', (-152, -606, 304, 292), hi=.18, lo=.12)
    ck = [(-92, -405), (92, -405)] if view == "front" else [(40, -405)]
    r = 30 if spec.get("rouge") else 22
    for (x, y) in ck:
        out += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .65}" fill="{CHEEK}" opacity="{.8 if spec.get("rouge") else .5}"/>'
    if view == "side":
        out += f'<path d="M144,-440 Q160,-430 146,-420" stroke="{darken(sk, .3)}" stroke-width="5" fill="none"/>'
    return out


def beard(spec, view):
    if not spec.get("beard"):
        return ""
    x = 0 if view == "front" else 80
    if view == "back":
        return ""
    out = f'<path d="M{x - 70},-410 C{x - 50},-436 {x - 14},-430 {x},-420 C{x + 14},-430 {x + 50},-436 {x + 70},-410 C{x + 44},-418 {x + 20},-410 {x},-406 C{x - 20},-410 {x - 44},-418 {x - 70},-410Z" fill="{HAIR}"/>'
    out += f'<path d="M{x - 12},-340 L{x},-280 L{x + 12},-340Z" fill="{HAIR}"/>'
    return out


# ---------- 머리카락과 모자 ----------
def hair(s, spec, view):
    """(뒤 머리, 앞 머리) 두 레이어를 돌려줘요."""
    st = spec["hair"]
    back, front = "", ""
    if view == "back":
        cap = f'<ellipse cx="0" cy="-470" rx="158" ry="150" fill="{HAIR}" {L()}/>'
        front = cap
        if st == "topknot_band":
            front += f'<path d="M-158,-500 Q0,-470 158,-500 L156,-470 Q0,-440 -156,-470Z" fill="#F4EEDF" {L(7)}/><path d="M-20,-480 L-60,-380 L-10,-470 L30,-380Z" fill="#F4EEDF" {L(6)}/>'
            front += f'<circle cx="0" cy="-630" r="42" fill="{HAIR}" {L()}/>'
        elif st.startswith("bun"):
            front += f'<ellipse cx="0" cy="-360" rx="70" ry="52" fill="{HAIR}" {L()}/><path d="M-110,-362 L110,-362" stroke="{GOLD if st == "bun_rich" else "#B79B7A"}" stroke-width="14" stroke-linecap="round"/>'
        elif st == "gat":
            front += gat(0)
        elif st == "curly_horn":
            front = curly(0, -470) + horn(0, view)
        return back, front
    if st == "topknot_band":
        front = f'<path d="M-156,-440 C-170,-560 -90,-620 0,-618 C90,-620 170,-560 156,-440 C140,-500 100,-520 60,-512 L40,-540 L20,-508 C-20,-514 -60,-520 -90,-506 C-120,-498 -146,-480 -156,-440Z" fill="{HAIR}" {L()}/>'
        front += f'<circle cx="0" cy="-636" r="40" fill="{HAIR}" {L()}/><path d="M-12,-668 Q4,-690 18,-664" stroke="#6A5A50" stroke-width="6" fill="none"/>'
        front += f'<path d="M-160,-530 Q0,-576 160,-530 L162,-498 Q0,-544 -162,-498Z" fill="#F4EEDF" {L(7)}/>'
        if view == "front":
            front += f'<path d="M150,-520 L214,-560 L206,-500Z M150,-512 L222,-484 L180,-470Z" fill="#F4EEDF" {L(6)}/>'
        else:
            front += f'<path d="M-150,-520 L-220,-560 L-206,-494Z M-150,-512 L-230,-480 L-180,-468Z" fill="#F4EEDF" {L(6)}/>'
    elif st.startswith("bun"):
        back = f'<ellipse cx="{-90 if view == "side" else 0}" cy="-372" rx="70" ry="54" fill="{HAIR}" {L()}/>'
        if view == "front":
            back = f'<ellipse cx="0" cy="-372" rx="120" ry="60" fill="{HAIR}" {L()}/>'
        front = f'<path d="M-158,-420 C-176,-560 -90,-620 0,-618 C90,-620 176,-560 158,-420 C150,-480 120,-530 70,-540 C40,-546 14,-540 0,-520 C-14,-540 -40,-546 -70,-540 C-120,-530 -150,-480 -158,-420Z" fill="{HAIR}" {L()}/>'
        pin = GOLD if st == "bun_rich" else "#B79B7A"
        back += f'<path d="M-186,-390 L186,-374" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="M-186,-390 L186,-374" stroke="{pin}" stroke-width="10" stroke-linecap="round"/>'
        if st == "bun_rich":
            back += f'<circle cx="-186" cy="-390" r="18" fill="#C8352B" {L(6)}/>'
            front += f'<path d="M100,-560 l20,-26 l20,26 l-20,20Z" fill="{GOLD}" {L(5)}/>'
        else:
            front += f'<path d="M-170,-380 C-196,-360 -200,-330 -184,-310 M-170,-380 C-150,-354 -150,-330 -160,-308" stroke="#8A4A5A" stroke-width="10" fill="none" stroke-linecap="round"/>'
    elif st == "gat":
        front = f'<path d="M-156,-440 C-170,-560 -90,-610 0,-608 C90,-610 170,-560 156,-440 C130,-500 60,-520 0,-516 C-60,-520 -130,-500 -156,-440Z" fill="{HAIR}" {L()}/>'
        front += gat(0)
        front += f'<path d="M-150,-470 C-170,-390 -150,-330 -120,-300" stroke="#6A4A3A" stroke-width="6" fill="none" stroke-dasharray="2 14" stroke-linecap="round"/>'
        front += f'<path d="M150,-470 C170,-390 150,-330 120,-300" stroke="#6A4A3A" stroke-width="6" fill="none" stroke-dasharray="2 14" stroke-linecap="round"/>'
    elif st == "curly_horn":
        front = curly(0, -650) + horn(0, view)
    return back, front


def gat(x):
    return (f'<ellipse cx="{x}" cy="-566" rx="280" ry="46" fill="{INK}" opacity=".88"/>'
            f'<ellipse cx="{x}" cy="-566" rx="280" ry="46" fill="none" stroke="#000" stroke-width="8"/>'
            f'<path d="M{x - 96},-566 L{x - 84},-756 C{x - 40},-772 {x + 40},-772 {x + 84},-756 L{x + 96},-566Z" fill="{INK}" opacity=".92"/>'
            f'<path d="M{x - 96},-596 L{x + 96},-596" stroke="#5A544A" stroke-width="10"/>'
            f'<ellipse cx="{x - 160}" cy="-578" rx="70" ry="10" fill="#FFF" opacity=".18"/>')


def curly(x, y):
    out = ""
    for (dx, dy, r) in ((-120, 20, 56), (-70, -50, 62), (0, -70, 66), (70, -50, 62), (120, 20, 56), (-150, 80, 44), (150, 80, 44)):
        out += f'<circle cx="{x + dx}" cy="{y + dy + 80}" r="{r}" fill="{HAIR}" {L()}/>'
    return out


def horn(x, view):
    hx = x + (0 if view != "side" else -10)
    return (f'<path d="M{hx - 36},-596 C{hx - 30},-660 {hx - 10},-720 {hx + 14},-760 C{hx + 26},-700 {hx + 40},-650 {hx + 36},-596Z" '
            f'fill="#F4EAD0" {L()}/><path d="M{hx - 28},-640 L{hx + 32},-646 M{hx - 18},-690 L{hx + 26},-694" stroke="#C9B58E" stroke-width="6"/>')


# ---------- 몸 ----------
def body(s, spec, view):
    """몸통(다리, 저고리/도포)."""
    top, bot, sash = spec["top"], spec["bottom"], spec["sash"]
    fat = spec.get("fat")
    k = spec["kind"]
    sw = 0.72 if view == "side" else 1.0
    out = ""
    W = (150 if fat else 118) * sw

    def X(v):
        return f(v * sw)
    # 하의
    if k == "pants":
        out += f'<path d="M{X(-120)},-170 C{X(-150)},-100 {X(-130)},-40 {X(-100)},-30 L{X(-20)},-30 L{X(0)},-120 L{X(20)},-30 L{X(100)},-30 C{X(130)},-40 {X(150)},-100 {X(120)},-170Z" fill="{bot}" {L()}/>'
        out += f'<path d="M{X(-100)},-36 L{X(-30)},-36" stroke="{darken(bot, .3)}" stroke-width="12"/><path d="M{X(30)},-36 L{X(100)},-36" stroke="{darken(bot, .3)}" stroke-width="12"/>'
        out += shoes(spec, sw)
    elif k == "shorts":
        out += f'<rect x="{X(-50)}" y="-110" width="{X(36)}" height="96" fill="{spec["skin"]}" {L()}/><rect x="{X(14)}" y="-110" width="{X(36)}" height="96" fill="{spec["skin"]}" {L()}/>'
        out += f'<ellipse cx="{X(-32)}" cy="-10" rx="{X(46)}" ry="18" fill="{spec["skin"]}" {L()}/><ellipse cx="{X(32)}" cy="-10" rx="{X(46)}" ry="18" fill="{spec["skin"]}" {L()}/>'
        out += f'<path d="M{X(-116)},-190 L{X(116)},-190 L{X(124)},-96 L{X(96)},-110 L{X(70)},-90 L{X(40)},-108 L{X(10)},-92 L{X(-20)},-108 L{X(-50)},-90 L{X(-80)},-108 L{X(-124)},-96Z" fill="{bot}" {L()}/>'
    elif k == "skirt":
        out += f'<path d="M{X(-112)},-290 C{X(-150)},-200 {X(-190)},-90 {X(-196)},-20 Q0,6 {X(196)},-20 C{X(190)},-90 {X(150)},-200 {X(112)},-290Z" fill="{bot}" {L()}/>'
        for v in (-110, -40, 40, 110):
            out += f'<path d="M{X(v * .5)},-270 Q{X(v * .9)},-120 {X(v * 1.1)},-24" stroke="{darken(bot, .2)}" stroke-width="6" fill="none" opacity=".7"/>'
        out += f'<ellipse cx="{X(-40)}" cy="-8" rx="{X(36)}" ry="14" fill="{spec["shoes"]}" {L(7)}/><ellipse cx="{X(40)}" cy="-8" rx="{X(36)}" ry="14" fill="{spec["shoes"]}" {L(7)}/>'
    elif k == "robe":
        out += f'<rect x="{X(-90)}" y="-80" width="{X(180)}" height="60" fill="#F4EEDF" {L()}/>'
        out += shoes(spec, sw)
    # 윗옷
    if k == "robe":
        d = f"M{X(-120)},-330 C{X(-220)},-280 {X(-230)},-150 {X(-200)},-60 L{X(200)},-60 C{X(230)},-150 {X(220)},-280 {X(120)},-330Z"
        out += f'<path d="{d}" fill="{s.linear([(0, lighten(top, .15)), (1, darken(top, .2))])}" {L()}/>'
        for (x, y) in ((-120, -200), (60, -260), (110, -130), (-40, -110)):
            out += f'<circle cx="{X(x)}" cy="{y}" r="26" fill="none" stroke="{GOLD}" stroke-width="6" opacity=".7"/><circle cx="{X(x)}" cy="{y}" r="8" fill="{GOLD}" opacity=".7"/>'
        out += f'<path d="M{X(-160)},-200 Q0,-170 {X(160)},-200" stroke="{sash}" stroke-width="26" fill="none" stroke-linecap="round"/>'
        out += f'<path d="M{X(30)},-186 L{X(10)},-80 M{X(30)},-186 L{X(54)},-90" stroke="{sash}" stroke-width="14" stroke-linecap="round"/><circle cx="{X(30)}" cy="-60" r="14" fill="#4E8B7A" {L(5)}/>'
    else:
        hem = -150 if k != "skirt" else -270
        d = f"M{X(-W)},-320 C{X(-W - 14)},-260 {X(-W - 10)},{hem + 40} {X(-W + 6)},{hem} L{X(W - 6)},{hem} C{X(W + 10)},{hem + 40} {X(W + 14)},-260 {X(W)},-320Z"
        out += f'<path d="{d}" fill="{top}" {L()}/>'
        if k == "shorts":
            out += f'<path d="M{X(-W + 6)},{hem} L{X(-80)},{hem + 26} L{X(-40)},{hem} L{X(0)},{hem + 30} L{X(40)},{hem} L{X(80)},{hem + 24} L{X(W - 6)},{hem}" fill="{top}" {L(6)}/>'
            out += f'<path d="M{X(-W)},-190 Q0,-170 {X(W)},-190" stroke="{sash}" stroke-width="18" fill="none"/>'
        if k == "pants":
            out += f'<path d="M{X(-W)},-180 Q0,-160 {X(W)},-180" stroke="{sash}" stroke-width="20" fill="none"/>'
    # 깃과 고름
    if view == "front" and k != "shorts":
        out += f'<path d="M-46,-326 L0,-250 L46,-326" stroke="{INK}" stroke-width="30" fill="none" stroke-linejoin="round"/><path d="M-46,-326 L0,-250 L46,-326" stroke="#FBF7EE" stroke-width="16" fill="none" stroke-linejoin="round"/>'
        if k != "robe":
            out += f'<path d="M10,-262 C30,-250 34,-220 22,-190 M10,-262 C-6,-240 -10,-214 0,-196" stroke="{sash}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            out += f'<circle cx="10" cy="-262" r="12" fill="{sash}" {L(5)}/>'
    if view == "front" and k == "shorts":
        out += f'<path d="M-40,-324 L0,-270 L40,-324" stroke="{INK}" stroke-width="10" fill="{spec["skin"]}"/>'
    for i, pc in enumerate(spec.get("patches", [])):
        x, y = [(-60, -230), (70, -170)][i]
        if k == "skirt":
            y += 180
        xx = x * sw
        out += f'<rect x="{f(xx - 24)}" y="{y - 24}" width="48" height="44" fill="{pc}" transform="rotate({8 - i * 14} {f(xx)} {y})" {L(5)}/><path d="M{f(xx - 18)},{y - 18} l36,0" stroke="#FFF" stroke-width="3" stroke-dasharray="5 5" transform="rotate({8 - i * 14} {f(xx)} {y})"/>'
    out += s.shade(f'<rect x="{X(-200)}" y="-330" width="{X(400)}" height="330"/>', (X_(-200 * sw), -330, 400 * sw, 330), hi=.15, lo=.15)
    return out


def X_(v):
    return v


def shoes(spec, sw):
    c = spec.get("shoes") or spec["skin"]
    out = ""
    for x in (-60, 60):
        out += f'<path d="M{f(x * sw - 46)},-6 C{f(x * sw - 46)},-36 {f(x * sw + 46)},-40 {f(x * sw + 56)},-12 Q{f(x * sw)},4 {f(x * sw - 46)},-6Z" fill="{c}" {L(7)}/>'
        if spec["hair"] == "topknot_band":
            out += f'<path d="M{f(x * sw - 30)},-26 L{f(x * sw + 30)},-14 M{f(x * sw - 20)},-34 L{f(x * sw + 20)},-8" stroke="#8A6A3A" stroke-width="5"/>'
    return out


def arms(s, spec, view, expr):
    """(왼팔, 오른팔+소품). 화면 기준 왼쪽/오른쪽."""
    top, sk = spec["top"], spec["skin"]
    fat = spec.get("fat")
    sx = 150 if fat else 116
    prop = spec.get("prop")
    if view == "back":
        a = ""
        for side in (-1, 1):
            a += f'<path d="M{side * sx},-316 C{side * (sx + 50)},-280 {side * (sx + 60)},-220 {side * (sx + 46)},-160 L{side * (sx + 4)},-160 C{side * (sx + 10)},-200 {side * (sx - 10)},-250 {side * (sx - 20)},-280Z" fill="{top}" {L()}/>'
            a += f'<circle cx="{side * (sx + 24)}" cy="-148" r="28" fill="{sk}" {L()}/>'
        return a, ""
    if view == "side":
        a = f'<path d="M-10,-316 C40,-280 60,-220 50,-160 L10,-160 C14,-200 0,-250 -30,-280Z" fill="{top}" {L()}/><circle cx="32" cy="-150" r="28" fill="{sk}" {L()}/>'
        p = ""
        if prop == "fan":
            p = folding_fan(66, -190, 0.8)
        return "", a + p
    if prop == "clasp":
        left = f'<path d="M{-sx},-316 C{-sx - 40},-270 {-sx - 30},-210 -40,-196 L-20,-230 C-60,-240 {-sx + 10},-260 {-sx + 20},-290Z" fill="{top}" {L()}/>'
        right = f'<path d="M{sx},-316 C{sx + 40},-270 {sx + 30},-210 40,-196 L20,-230 C60,-240 {sx - 10},-260 {sx - 20},-290Z" fill="{top}" {L()}/>'
        right += f'<ellipse cx="0" cy="-206" rx="46" ry="30" fill="{sk}" {L()}/><path d="M-10,-226 L-10,-190 M10,-226 L10,-190" stroke="{darken(sk, .3)}" stroke-width="4"/>'
        if spec.get("rouge"):
            right += f'<circle cx="34" cy="-214" r="12" fill="#3E7A5C" {L(4)}/>'
        return left, right
    up = expr == "surprised"
    left = f'<path d="M{-sx},-316 C{-sx - 50},-280 {-sx - 60},-220 {-sx - 46},-160 L{-sx - 4},-160 C{-sx - 10},-200 {-sx + 10},-250 {-sx + 20},-280Z" fill="{top}" {L()}/>'
    left += f'<circle cx="{-sx - 24}" cy="-148" r="28" fill="{sk}" {L()}/>'
    if up:
        left = f'<path d="M{-sx},-316 C{-sx - 60},-330 {-sx - 90},-380 {-sx - 96},-430 L{-sx - 50},-440 C{-sx - 44},-390 {-sx - 20},-350 {-sx + 20},-330Z" fill="{top}" {L()}/><circle cx="{-sx - 76}" cy="-454" r="28" fill="{sk}" {L()}/>'
    hx, hy = sx + 24, -148
    right = f'<path d="M{sx},-316 C{sx + 50},-280 {sx + 60},-220 {sx + 46},-160 L{sx + 4},-160 C{sx + 10},-200 {sx - 10},-250 {sx - 20},-280Z" fill="{top}" {L()}/>'
    pr = ""
    if prop == "homi":
        pr = f'<path d="M{hx},{hy + 10} L{hx + 20},{hy - 150}" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{hx},{hy + 10} L{hx + 20},{hy - 150}" stroke="#A8703A" stroke-width="10" stroke-linecap="round"/>'
        pr += f'<path d="M{hx + 20},{hy - 150} C{hx + 60},{hy - 170} {hx + 100},{hy - 150} {hx + 110},{hy - 110} C{hx + 80},{hy - 120} {hx + 50},{hy - 120} {hx + 22},{hy - 130}Z" fill="#8E9AA2" {L(7)}/>'
    elif prop == "fan":
        pr = folding_fan(hx + 10, hy - 60, 1.0)
    elif prop == "club":
        pr = f'<g transform="rotate(28 {hx} {hy})"><path d="M{hx - 14},{hy + 30} L{hx - 26},{hy - 230} C{hx - 40},{hy - 300} {hx + 70},{hy - 300} {hx + 50},{hy - 230} L{hx + 14},{hy + 30}Z" fill="{s.linear([(0, "#B07A48"), (1, "#5E3618")], x1=0, y1=0, x2=1, y2=0)}" {L()}/>'
        for (dx, dy) in ((-10, -250), (30, -220), (0, -190), (24, -270)):
            pr += f'<circle cx="{hx + dx}" cy="{hy + dy}" r="9" fill="#E8D8B0" {L(4)}/>'
        pr += '</g>'
    right += pr + f'<circle cx="{hx}" cy="{hy}" r="28" fill="{sk}" {L()}/>'
    return left, right


def folding_fan(x, y, sc):
    blades = ""
    for i in range(7):
        a = -70 + i * 20
        blades += f'<path d="M0,0 L{f(150 * math.sin(math.radians(a)))},{f(-150 * math.cos(math.radians(a)))}" stroke="#B9A57E" stroke-width="5"/>'
    return (f'<g transform="translate({x},{y}) scale({sc}) rotate(20)"><path d="M0,0 L-141,-51 A150,150 0 0 1 141,-51Z" fill="#F4EEDF" {L()}/>'
            f'{blades}<path d="M-60,-120 Q0,-150 60,-120" stroke="#7FA0B8" stroke-width="10" fill="none" opacity=".6"/><circle cx="0" cy="0" r="10" fill="#8A5630" {L(5)}/></g>')


def sweat(expr, view):
    if expr != "worried":
        return ""
    x = 140 if view == "front" else -120
    return f'<path d="M{x},-560 C{x + 24},-520 {x + 24},-500 {x},-494 C{x - 24},-500 {x - 24},-520 {x},-560Z" fill="#A8D8F0" {L(6)}/>'


def layers(s, key, view="front", expr="happy"):
    """부위별 레이어 dict (그리는 순서대로)."""
    spec = CHARS[key]
    hb, hf = hair(s, spec, view)
    al, ar = arms(s, spec, view, expr)
    L_ = {}
    L_["hairBack"] = hb
    L_["body"] = body(s, spec, view)
    L_["armL"] = al
    L_["face"] = face(s, spec, view)
    if view != "back":
        L_["eyes_open"] = eyes(spec, expr, view)
        L_["brows"] = brows(spec, expr, view)
        L_["mouth"] = mouth(spec, expr, view) + beard(spec, view) + sweat(expr, view)
    L_["hairFront"] = hf
    L_["armR"] = ar
    return L_


def figure(s, key, view="front", expr="happy", x=0, y=0, sc=1.0, flip=False):
    Ls = layers(s, key, view, expr)
    fl = " scale(-1,1)" if flip else ""
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)}){fl}">' + "".join(Ls.values()) + "</g>"


# ---------- 제비 캐릭터 ----------
def swallow_char(s, expr="happy", x=0, y=0, sc=1.0, flip=False, wings="folded"):
    """제비 전신 (날개 접음). 발 가운데가 (0,0)."""
    navy = s.linear([(0, "#3D5BA8"), (1, "#16224A")])
    o = ""
    if wings == "folded":
        o += f'<path d="M-40,-160 L-260,-60 L-200,-70 L-250,-30 L-60,-110Z" fill="#1D2B5C" {L()}/>'
    body = "M120,-330 C200,-330 230,-260 220,-200 C210,-130 150,-60 40,-50 C-40,-44 -90,-80 -100,-130 C-110,-190 -60,-230 0,-250 C30,-300 70,-330 120,-330Z"
    o += f'<path d="{body}" fill="{navy}" {L()}/>'
    o += f'<path d="M40,-60 C140,-70 200,-130 210,-190 C190,-150 150,-130 110,-128 C60,-126 20,-150 0,-180 C-20,-130 -10,-80 40,-60Z" fill="#FBF6EA" {L(6)}/>'
    o += f'<path d="M150,-236 C190,-236 214,-214 216,-190 C190,-186 160,-196 146,-214Z" fill="#D8442F"/>'
    if wings == "folded":
        o += f'<path d="M-20,-230 C40,-250 120,-220 120,-170 C90,-150 20,-140 -100,-140 C-80,-180 -60,-210 -20,-230Z" fill="#2A3D7A" {L()}/>'
        o += f'<path d="M-60,-170 L80,-176 M-40,-196 L90,-200" stroke="#7F9AD8" stroke-width="6" opacity=".7"/>'
    elif wings == "up":
        o += f'<path d="M0,-230 C-40,-330 -120,-400 -220,-420 C-170,-360 -150,-300 -160,-250 C-100,-240 -50,-220 0,-200Z" fill="#2A3D7A" {L()}/>'
    # 얼굴
    ex, ey = 150, -280
    if expr == "happy":
        o += f'<path d="M{ex - 20},{ey + 4} Q{ex},{ey - 20} {ex + 20},{ey + 4}" stroke="#111" stroke-width="9" fill="none" stroke-linecap="round"/>'
    elif expr == "surprised":
        o += f'<circle cx="{ex}" cy="{ey}" r="24" fill="#FFF" {L(6)}/><circle cx="{ex + 4}" cy="{ey}" r="10" fill="#111"/>'
    elif expr == "wink":
        o += f'<path d="M{ex - 20},{ey} L{ex + 20},{ey}" stroke="#111" stroke-width="9" stroke-linecap="round"/>'
    else:
        o += f'<circle cx="{ex}" cy="{ey}" r="16" fill="#111"/><circle cx="{ex - 5}" cy="{ey - 6}" r="5" fill="#FFF"/>'
        if expr == "worried":
            o += f'<path d="M{ex - 26},{ey - 40} L{ex + 22},{ey - 30}" stroke="#111" stroke-width="8" stroke-linecap="round"/>'
    o += f'<ellipse cx="{ex - 10}" cy="{ey + 40}" rx="18" ry="10" fill="#FF8A80" opacity=".6"/>'
    beak_open = expr in ("happy", "surprised", "wink")
    if beak_open:
        o += f'<path d="M206,-276 L262,-262 L208,-252Z" fill="#F2B640" {L(6)}/><path d="M208,-250 L250,-238 L204,-232Z" fill="#E08A20" {L(6)}/>'
    else:
        o += f'<path d="M206,-276 L262,-258 L206,-244Z" fill="#F2B640" {L(6)}/>'
    if expr == "worried":
        o += f'<path d="M80,-360 C100,-330 100,-316 80,-312 C60,-316 60,-330 80,-360Z" fill="#A8D8F0" {L(5)}/>'
    o += f'<path d="M40,-50 L30,-6 M70,-54 L66,-6" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    fl = " scale(-1,1)" if flip else ""
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(sc)}){fl}">{o}</g>'


def kids_group(s, expr="happy", x=0, y=0, sc=1.0):
    """아이들 3명 묶음. 흥부 설정을 작게 바꿔 써요."""
    base = dict(CHARS["heungbu"])
    out = ""
    variants = [
        dict(base, hair="topknot_band", top="#E8DCC2", bottom="#C9B89A", prop=None, patches=["#8FA3B8"]),
        dict(CHARS["heungbuWife"], bottom="#C9786A", top="#F2E6CF", prop="clasp", patches=[]),
        dict(base, hair="bun", top="#DCE4D2", bottom="#A8B89A", prop=None, kind="pants", patches=[]),
    ]
    for i, (dx, sc2) in enumerate(((-260, .78), (0, .86), (250, .7))):
        CHARS["_kid"] = variants[i]
        out += figure(s, "_kid", "front", expr, x + dx * sc, y, sc * sc2)
    CHARS.pop("_kid", None)
    return out


# ---------- 납품물 ----------
def sheet(key):
    def fn(s):
        out = f'<rect width="2048" height="1152" fill="{HANJI}" filter="{s.paper(.1, .6, 2)}"/>'
        if key == "swallow":
            out += swallow_char(s, "happy", 380, 900, 1.6)
            out += swallow_char(s, "neutral", 1000, 900, 1.6, wings="up")
            out += f'<g transform="translate(1500,620) scale(.9)">{A.swallow(s)}</g>'
            cols = ["#1D2B5C", "#3D5BA8", "#FBF6EA", "#D8442F", "#F2B640", "#FF8A80"]
        elif key == "kids":
            out += kids_group(s, "happy", 900, 1000, 1.25)
            cols = ["#E8DCC2", "#C9B89A", "#C9786A", "#DCE4D2", SKIN, HAIR]
        else:
            sc = 1.12
            out += figure(s, key, "front", "happy", 380, 1040, sc)
            out += figure(s, key, "side", "neutral", 940, 1040, sc)
            out += figure(s, key, "back", "neutral", 1500, 1040, sc)
            sp = CHARS[key]
            cols = [sp["skin"], HAIR, sp["top"], sp["bottom"], sp["sash"]] + sp.get("patches", [])
        for i, c in enumerate(cols):
            out += f'<rect x="{1830}" y="{120 + i * 120}" width="140" height="96" rx="16" fill="{c}" {L(6)}/>'
        out += f'<path d="M80,1060 L1780,1060" stroke="#C9B58E" stroke-width="4" stroke-dasharray="20 14"/>'
        return out
    return fn


def bust(key, expr):
    """1024×1024 상반신. 머리와 가슴이 보이게 확대해요."""
    def fn(s):
        if key == "swallow":
            return swallow_char(s, expr, 512, 860, 1.8)
        if key == "kids":
            return kids_group(s, expr, 512, 1240, 1.3)
        sc = 1.55
        top = -800 if CHARS[key]["hair"] in ("gat", "curly_horn") else -700
        y = 40 - top * sc
        return figure(s, key, "front", expr, 512, min(y, 1340), sc)
    return fn


def bust_source(key):
    """부위별 레이어를 모두 담은 원본 SVG (표정별 입·눈썹·눈은 숨김 레이어)."""
    def fn(s):
        if key in ("swallow", "kids"):
            body = ""
            for e in ("happy", "surprised", "worried"):
                disp = "" if e == "happy" else ' display="none"'
                body += group(f"expr_{e}", bust(key, e)(s), disp)
            return body
        sc = 1.55
        top = -800 if CHARS[key]["hair"] in ("gat", "curly_horn") else -700
        y = min(40 - top * sc, 1340)
        Ls = layers(s, key, "front", "happy")
        out = ""
        for name, g in Ls.items():
            if name in ("eyes_open", "brows", "mouth"):
                continue
            out += group(name, g)
            if name == "face":
                out += group("eyes_open", Ls["eyes_open"])
                out += group("eyes_closed", eyes(CHARS[key], "happy", "front", closed=True), ' display="none"')
                for e in ("happy", "surprised", "worried"):
                    disp = "" if e == "happy" else ' display="none"'
                    out += group(f"brows_{e}", brows(CHARS[key], e, "front"), disp)
                for e in ("happy", "surprised", "worried"):
                    disp = "" if e == "happy" else ' display="none"'
                    out += group(f"mouth_{e}", mouth(CHARS[key], e, "front") + beard(CHARS[key], "front"), disp)
        return f'<g transform="translate(512,{f(y)}) scale({sc})">{out}</g>'
    return fn


ALL = ["heungbu", "heungbuWife", "kids", "nolbu", "nolbuWife", "swallow", "dokkaebi"]


def build(add):
    for k in ALL:
        add("D_characters", f"{k}_sheet", 2048, 1152, sheet(k))
        for e in ("happy", "surprised", "worried"):
            add("D_characters", f"{k}_bust_{e}", 1024, 1024, bust(k, e))
        add("D_characters", f"{k}_bust", 1024, 1024, bust_source(k), png=False)

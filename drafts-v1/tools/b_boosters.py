"""B. 부스터 아이콘, 배지, 안내 손가락."""
import math
from common import *
import a_board as A

OL = 15
WOOD = ("#D9A86A", "#A8703A", "#6A4120")


def wood(s, horizontal=False):
    return s.linear([(0, WOOD[0]), (0.5, WOOD[1]), (1, WOOD[2])], x1=0, y1=0, x2=(1 if horizontal else 0.3), y2=(0 if horizontal else 1))


def mallet(s):
    out = ground_shadow(256, 470, 170, 18)
    # 자루
    out += f'<g transform="rotate(40 256 256)"><rect x="232" y="200" width="48" height="300" rx="20" fill="{wood(s, True)}" {ink(OL)}/>'
    out += '<rect x="240" y="214" width="12" height="270" rx="6" fill="#FFFFFF" opacity=".35"/></g>'
    # 메 머리 (통나무)
    out += f'<g transform="rotate(40 256 256)"><rect x="96" y="80" width="320" height="150" rx="60" fill="{wood(s)}" {ink(OL)}/>'
    out += f'<ellipse cx="126" cy="155" rx="34" ry="70" fill="#E8C08A" {ink(10)}/><ellipse cx="126" cy="155" rx="16" ry="38" fill="none" stroke="#A8703A" stroke-width="6"/>'
    out += '<path d="M180,110 C240,100 330,102 392,112" stroke="#FFFFFF" stroke-width="14" opacity=".4" fill="none" stroke-linecap="round"/>'
    out += '<path d="M200,180 C260,190 320,186 380,180" stroke="#6A4120" stroke-width="6" opacity=".5" fill="none"/></g>'
    # 떡 한 조각
    out += f'<ellipse cx="400" cy="420" rx="60" ry="34" fill="#FBF7EE" {ink(12)}/><ellipse cx="384" cy="410" rx="20" ry="8" fill="#FFFFFF"/>'
    return out


def fan(s):
    out = ground_shadow(240, 474, 140, 16)
    # 바람 줄기 (가로)
    for y, x0, l in ((150, 360, 130), (230, 390, 110), (310, 370, 120)):
        out += f'<path d="M{x0},{y} q{l / 2},-20 {l},0" stroke="{INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M{x0},{y} q{l / 2},-20 {l},0" stroke="#BFE3F2" stroke-width="9" fill="none" stroke-linecap="round"/>'
    # 자루
    out += f'<rect x="216" y="330" width="40" height="150" rx="16" fill="{wood(s, True)}" {ink(OL)}/>'
    # 태극선 (둥근 부채)
    cx, cy, r = 236, 220, 150
    out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HANJI}" {ink(OL)}/>'
    tg = f'M{cx - r + 22},{cy} A{r - 22},{r - 22} 0 0 1 {cx + r - 22},{cy} A{(r - 22) / 2},{(r - 22) / 2} 0 0 1 {cx},{cy} A{(r - 22) / 2},{(r - 22) / 2} 0 0 0 {cx - r + 22},{cy}Z'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r - 22}" fill="#3E6FB5"/><path d="{tg}" fill="#C8352B"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r - 22}" fill="none" stroke="{INK}" stroke-width="6"/>'
    for i in range(3):
        out += f'<circle cx="{cx}" cy="{cy}" r="{r - 6 - i * 0}" fill="none" stroke="{YEL}" stroke-width="6" opacity=".9"/>'
    out += s.shade(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', (cx - r, cy - r, 2 * r, 2 * r), hi=.4, lo=.25)
    return out


def brush(s):
    out = ground_shadow(256, 476, 120, 14)
    # 먹물 자국 (세로 획)
    out += f'<path d="M330,170 C350,260 340,360 352,470 L300,470 C296,360 290,260 300,170Z" fill="{INK}" opacity=".85"/>'
    out += f'<circle cx="372" cy="420" r="12" fill="{INK}"/><circle cx="286" cy="450" r="8" fill="{INK}"/>'
    # 붓대
    out += f'<g transform="rotate(-18 256 256)"><rect x="178" y="30" width="56" height="300" rx="16" fill="{s.linear([(0, "#E9C98A"), (0.5, "#B9893C"), (1, "#7A5520")], x1=0, y1=0, x2=1, y2=0)}" {ink(OL)}/>'
    out += f'<rect x="170" y="290" width="72" height="40" rx="10" fill="{RED}" {ink(12)}/>'
    for y in (80, 150, 220):
        out += f'<path d="M180,{y} L232,{y}" stroke="#7A5520" stroke-width="6"/>'
    out += '<rect x="186" y="40" width="12" height="240" rx="6" fill="#FFFFFF" opacity=".4"/>'
    # 붓털
    out += f'<path d="M170,328 C150,380 180,440 206,470 C232,440 262,380 242,328Z" fill="{s.linear([(0, "#EDE6D6"), (0.45, "#9A9285"), (1, INK)])}" {ink(OL)}/>'
    out += '</g>'
    out += f'<path d="M150,40 C140,30 150,18 162,24" fill="none" {ink(8)}/>'
    return out


def winnow(s):
    out = ground_shadow(256, 470, 200, 20)
    # 키: 앞이 넓고 뒤가 둥근 삼태기 모양
    body = "M60,250 C70,150 170,90 300,96 C400,100 470,160 470,250 C470,340 400,410 300,420 C200,428 100,400 60,330Z"
    out += f'<path d="{body}" fill="{s.radial([(0, "#F2D28E"), (0.6, "#D4A856"), (1, "#8C6326")], cx=.4, cy=.35, r=.8)}"/>'
    cp = s.clip(f'<path d="{body}"/>')
    weave = ""
    for i in range(14):
        x = 70 + i * 30
        weave += f'<path d="M{x},90 Q{x + 30},256 {x},430" stroke="#9C6E2C" stroke-width="5" fill="none" opacity=".55"/>'
    for j in range(8):
        y = 120 + j * 40
        weave += f'<path d="M50,{y} Q256,{y + 18} 480,{y}" stroke="#FFF0C0" stroke-width="4" fill="none" opacity=".5" stroke-dasharray="18 12"/>'
    out += f'<g clip-path="{cp}">{weave}</g>'
    out += f'<path d="{body}" fill="none" {ink(OL)}/>'
    # 테두리 (나무 테)
    out += f'<path d="M80,330 C100,410 200,430 300,422 C400,414 470,340 470,250 C470,160 400,100 300,96" stroke="#7A4A1A" stroke-width="16" fill="none" stroke-linecap="round"/>'
    # 튀는 곡식
    for (x, y, r) in ((110, 70, 0), (190, 40, 30), (250, 60, -20), (60, 130, 50), (330, 40, 10)):
        out += f'<ellipse cx="{x}" cy="{y}" rx="14" ry="9" transform="rotate({r} {x} {y})" fill="#F6D86A" {ink(6)}/>'
    out += f'<path d="M100,104 q-10,-20 6,-30 M170,80 q0,-20 14,-28" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/>'
    return out


def start_icon(inner):
    """시작 부스터: 오른쪽 아래 배지 자리를 비우려고 조금 작게, 왼쪽 위로."""
    def fn(s):
        return f'<g transform="translate(-20,-20) scale(.86)">{inner(s)}</g>'
    return fn


def badge_start(s):
    out = f'<circle cx="128" cy="128" r="108" fill="{s.radial([(0, "#9BD27A"), (1, "#3F7A3C")], cx=.4, cy=.35, r=.8)}" {ink(10)}/>'
    out += f'<path d="M128,190 L128,120" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="M128,190 L128,120" stroke="#E8F5C8" stroke-width="8" stroke-linecap="round"/>'
    out += f'<path d="M128,128 C96,130 70,110 66,76 C100,74 124,92 128,128Z" fill="#CDEB9A" {ink(8)}/>'
    out += f'<path d="M128,116 C150,96 182,92 196,104 C184,130 152,134 128,116Z" fill="#CDEB9A" {ink(8)}/>'
    out += gloss(90, 70, 26, 12, -30, .5)
    return out


def badge_count(s):
    return (f'<circle cx="128" cy="128" r="104" fill="{s.radial([(0, "#E8735E"), (1, "#9A2E22")], cx=.4, cy=.35, r=.8)}" {ink(12)}/>'
            f'<circle cx="128" cy="128" r="84" fill="none" stroke="#F6D7A8" stroke-width="6" opacity=".8"/>' + gloss(92, 78, 30, 14, -30, .45))


def badge_plus(s):
    out = f'<circle cx="128" cy="128" r="104" fill="{s.radial([(0, "#6FB58E"), (1, JADE)], cx=.4, cy=.35, r=.8)}" {ink(12)}/>'
    out += f'<path d="M128,72 L128,184 M72,128 L184,128" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M128,72 L128,184 M72,128 L184,128" stroke="#FFFFFF" stroke-width="22" stroke-linecap="round"/>'
    return out + gloss(92, 78, 30, 14, -30, .45)


HAND = ("M230,470 C190,470 150,440 140,396 L118,300 C112,272 142,262 156,286 L176,330 L176,110 C176,80 220,80 220,110 "
        "L220,250 L222,214 C222,186 262,186 262,214 L262,256 L264,226 C264,198 304,198 304,226 L304,266 L306,246 "
        "C306,220 344,220 344,246 L344,380 C344,440 300,470 260,470Z")


def pointer(s, press=False):
    out = ""
    if press:
        out += f'<ellipse cx="198" cy="112" rx="96" ry="40" fill="none" stroke="#FFFFFF" stroke-width="14" opacity=".9"/><ellipse cx="198" cy="112" rx="96" ry="40" fill="none" stroke="{INK}" stroke-width="5" opacity=".5"/>'
    t = "translate(0,34) scale(1,.93)" if press else ""
    out += f'<g transform="{t}"><path d="{HAND}" fill="{s.linear([(0, "#FFFFFF"), (1, "#E9E1CF")])}" {ink(OL)}/>'
    out += f'<path d="M262,256 L262,300 M304,266 L304,310 M220,250 L220,296" stroke="{INK}" stroke-width="8" stroke-linecap="round" opacity=".6"/>'
    out += '<path d="M188,120 C188,104 206,100 210,116" stroke="#C9BFA8" stroke-width="8" fill="none"/>'
    out += f'<path d="M150,430 C190,470 300,476 340,420" stroke="{RED}" stroke-width="26" fill="none" opacity=".0"/></g>'
    return out


def build(add):
    add("B_boosters", "boosterMallet", 512, 512, mallet)
    add("B_boosters", "boosterFan", 512, 512, fan)
    add("B_boosters", "boosterBrush", 512, 512, brush)
    add("B_boosters", "boosterWinnow", 512, 512, winnow)
    add("B_boosters", "boosterStartBamboo", 512, 512, start_icon(A.bamboo_h))
    add("B_boosters", "boosterStartPouch", 512, 512, start_icon(A.pouch))
    add("B_boosters", "boosterStartGourd", 512, 512, start_icon(A.gourd))
    add("B_boosters", "badgeStart", 256, 256, badge_start)
    add("B_boosters", "badgeCount", 256, 256, badge_count)
    add("B_boosters", "badgePlus", 256, 256, badge_plus)
    add("B_boosters", "pointerHand", 512, 512, pointer)
    add("B_boosters", "pointerHandPress", 512, 512, lambda s: pointer(s, True))

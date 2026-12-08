"""G. 효과 소재: 흰색·밝은 회색으로 그려요. 게임이 색을 입혀요."""
import math
import random
from common import *

WH = "#FFFFFF"
LG = "#E6E6E6"


def sparkle_(s):
    return f'<g filter="{s.glow(10, WH, .8)}">{sparkle(128, 128, 110, WH)}</g>' + f'<circle cx="128" cy="128" r="16" fill="{WH}"/>'


def dust(s):
    out = ""
    for (x, y, r) in ((180, 300, 110), (300, 260, 130), (380, 320, 100), (250, 360, 110), (130, 360, 70), (420, 380, 60)):
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LG}"/>'
    out += f'<g fill="{WH}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for (x, y, r) in ((170, 280, 80), (300, 230, 90), (390, 300, 60))) + "</g>"
    return f'<g filter="{s.blur(6)}" opacity=".95">{out}</g>'


def petal(i):
    def fn(s):
        rot = (0, 40, -30)[i]
        shapes = ['M128,20 C200,60 210,160 128,236 C46,160 56,60 128,20Z',
                  'M128,30 C180,40 220,100 200,170 C180,220 120,236 100,200 C80,170 110,150 90,110 C70,70 90,30 128,30Z',
                  'M60,60 C120,20 200,40 210,120 C220,190 150,230 100,210 C120,170 70,140 60,60Z']
        return f'<path d="{shapes[i]}" fill="{WH}" transform="rotate({rot} 128 128)"/><path d="{shapes[i]}" fill="none" stroke="{LG}" stroke-width="6" transform="rotate({rot} 128 128)"/>'
    return fn


def hanji_bit(i):
    def fn(s):
        random.seed(i + 3)
        p = polar(128, 128, lambda a: 90 + random.uniform(-30, 20), 14)
        return f'<path d="{poly_path(p)}" fill="{WH}" filter="{s.paper(.25, 1.2, i + 5, (.8, .8, .8))}"/>'
    return fn


def ink_splash(s):
    random.seed(9)
    out = f'<circle cx="256" cy="256" r="150" fill="{WH}"/>'
    for i in range(14):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(150, 230)
        x, y = 256 + r * math.cos(a), 256 + r * math.sin(a)
        out += f'<path d="M256,256 L{f(x)},{f(y)}" stroke="{WH}" stroke-width="{random.randint(20, 46)}" stroke-linecap="round"/>'
        out += f'<circle cx="{f(256 + (r + 20) * math.cos(a))}" cy="{f(256 + (r + 20) * math.sin(a))}" r="{random.randint(8, 20)}" fill="{WH}"/>'
    return out


def wind(s):
    out = ""
    for (y, x0, x1, w) in ((70, 40, 1700, 26), (130, 200, 2000, 34), (190, 100, 1500, 20)):
        out += f'<path d="M{x0},{y} C{x0 + 400},{y - 30} {x1 - 400},{y + 30} {x1},{y}" stroke="{WH}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    return f'<g filter="{s.blur(3)}">{out}</g>'


def ink_stroke(s):
    d = "M128,20 C170,30 176,200 170,600 C166,1000 180,1500 160,1900 C150,2000 110,2010 98,1940 C80,1500 90,1000 86,600 C84,250 80,40 128,20Z"
    out = f'<path d="{d}" fill="{WH}"/>'
    for x in (110, 140):
        out += f'<path d="M{x},200 L{x + 4},1800" stroke="{LG}" stroke-width="6" opacity=".7"/>'
    return out


def impact(s):
    out = f'<circle cx="256" cy="256" r="200" fill="none" stroke="{WH}" stroke-width="40"/>'
    for i in range(12):
        a = i * 30
        out += f'<path d="M256,30 L270,110 L242,110Z" fill="{WH}" transform="rotate({a} 256 256)"/>'
    return out


def beam(s):
    return f'<rect x="0" y="60" width="1024" height="136" rx="68" fill="{s.linear([(0, WH, 0), (0.5, WH, .7), (1, WH, 0)])}"/><rect x="0" y="108" width="1024" height="40" rx="20" fill="{WH}"/>'


def lightning(s):
    d = "M150,0 L90,300 L150,320 L70,620 L140,640 L40,1024 L200,560 L130,540 L210,260 L150,240 L220,0Z"
    return f'<g filter="{s.glow(12, WH, .9)}"><path d="{d}" fill="{WH}"/></g>'


def ring(s):
    return f'<circle cx="256" cy="256" r="210" fill="none" stroke="{WH}" stroke-width="30"/><circle cx="256" cy="256" r="180" fill="none" stroke="{LG}" stroke-width="8" opacity=".8"/>'


def build(add):
    add("G_fx", "fxSparkle", 256, 256, sparkle_)
    add("G_fx", "fxDust", 512, 512, dust)
    for i in range(3):
        add("G_fx", f"fxPetal_{i + 1}", 256, 256, petal(i))
        add("G_fx", f"fxHanjiBit_{i + 1}", 256, 256, hanji_bit(i))
    add("G_fx", "fxInkSplash", 512, 512, ink_splash)
    add("G_fx", "fxWindStreak", 2048, 256, wind)
    add("G_fx", "fxInkStroke", 256, 2048, ink_stroke)
    add("G_fx", "fxImpact", 512, 512, impact)
    add("G_fx", "fxBeam", 1024, 256, beam)
    add("G_fx", "fxLightning", 256, 1024, lightning)
    add("G_fx", "fxRing", 512, 512, ring)

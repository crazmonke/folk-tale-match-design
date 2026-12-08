"""확인용 합성 그림: 블록 흑백 구분 확인(명세서 A-1), 레벨 화면 합성, 복원 레이어 덮임 검사.

    python3 tools/mock.py
"""
import os
import random

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def P(*a):
    return os.path.join(ROOT, *a)


def img(folder, name, size=None):
    im = Image.open(P(folder, name + ".png")).convert("RGBA")
    return im.resize(size, Image.LANCZOS) if size else im


def board(n=9, cell=112, gray=False, specials=True):
    random.seed(4)
    colors = ["red", "yellow", "green", "blue", "purple"]
    light, dark = img("A_board", "cellLight", (cell, cell)), img("A_board", "cellDark", (cell, cell))
    b = Image.new("RGBA", (n * cell, n * cell))
    for r in range(n):
        for c in range(n):
            b.paste(light if (r + c) % 2 == 0 else dark, (c * cell, r * cell))
            name = random.choice(colors)
            if specials and (r, c) in ((2, 3), (5, 6), (7, 1), (4, 4)):
                name = {(2, 3): "bambooH", (5, 6): "pouch", (7, 1): "swallow", (4, 4): "gourd"}[(r, c)]
            if specials and (r, c) in ((0, 7), (1, 7)):
                name = "straw2"
            if specials and (r, c) == (8, 4):
                name = "jar"
            t = img("A_board", name, (cell - 6, cell - 6))
            b.alpha_composite(t, (c * cell + 3, r * cell + 3))
    if gray:
        b = ImageOps.grayscale(b.convert("RGB")).convert("RGBA")
    return b


def mock_level():
    W, H = 1242, 2208
    im = img("A_board", "levelBg_chogajip").resize((W, H))
    hud = img("C_ui", "hudPanel", (1100, 264))
    im.alpha_composite(hud, (71, 150))
    for i, (folder, name) in enumerate((("A_board", "straw2"), ("A_board", "jar"))):
        im.alpha_composite(img(folder, name, (120, 120)), (130 + i * 120, 220))
    b = board(9, 120)
    fr = img("A_board", "boardFrame", (1160, 1160))
    im.alpha_composite(fr, (41, 560))
    im.alpha_composite(b, (81, 600))
    bb = img("C_ui", "buttonBooster", (200, 200))
    bs = img("C_ui", "buttonBoosterSelected", (200, 200))
    for i, n in enumerate(("boosterMallet", "boosterFan", "boosterBrush", "boosterWinnow")):
        x = 90 + i * 270
        im.alpha_composite(bs if i == 1 else bb, (x, 1830))
        im.alpha_composite(img("B_boosters", n, (150, 150)), (x + 25, 1845))
        im.alpha_composite(img("B_boosters", "badgeCount", (70, 70)), (x + 140, 1830))
    im.save(P("previews", "mock_level.png"))


def mock_home():
    W, H = 1242, 2208
    im = img("E_spaces", "chogajip_base").resize((1242, 1656))
    canvas = Image.new("RGBA", (W, H), (241, 234, 217, 255))
    canvas.alpha_composite(im, (0, 160))
    bar = img("C_ui", "topBar", (1242, 184))
    canvas.alpha_composite(bar, (0, 40))
    for i, n in enumerate(("iconHeart", "iconCoin", "iconStar")):
        canvas.alpha_composite(img("C_ui", n, (110, 110)), (60 + i * 404, 76))
    canvas.alpha_composite(img("C_ui", "buttonPrimary", (620, 242)), (311, 1880))
    canvas.alpha_composite(img("C_ui", "iconTask", (200, 200)), (980, 1600))
    canvas.alpha_composite(img("C_ui", "streak2", (500, 250)), (40, 1600))
    canvas.save(P("previews", "mock_home.png"))


def bw_check():
    a, b = board(9, 112, False, False), board(9, 112, True, False)
    out = Image.new("RGBA", (a.width * 2 + 40, a.height), (241, 234, 217, 255))
    out.alpha_composite(a, (0, 0))
    out.alpha_composite(b, (a.width + 40, 0))
    out.save(P("previews", "blocks_bw_check.png"))


def cover_check():
    """after 레이어가 before를 완전히 덮는지 (before가 보이는 곳에서 after가 불투명한지)."""
    bad = []
    for space in ("chogajip", "cheoma"):
        for n in range(1, 7):
            bf = img("E_spaces", f"{space}_task{n}_before").split()[3]
            af = img("E_spaces", f"{space}_task{n}_after").split()[3]
            bp, ap = bf.load(), af.load()
            miss = 0
            for y in range(0, bf.height, 2):
                for x in range(0, bf.width, 2):
                    if bp[x, y] > 20 and ap[x, y] < 250:
                        miss += 1
            if miss:
                bad.append((space, n, miss))
        # 다른 과제의 before를 가리지 않는지
        for i in range(1, 7):
            af = img("E_spaces", f"{space}_task{i}_after").split()[3].load()
            for j in range(1, 7):
                if i == j:
                    continue
                bf = img("E_spaces", f"{space}_task{j}_before").split()[3]
                bp = bf.load()
                hit = sum(1 for y in range(0, bf.height, 4) for x in range(0, bf.width, 4) if bp[x, y] > 20 and af[x, y] > 200)
                if hit:
                    bad.append((space, f"after{i}가 before{j}를 가림", hit))
    return bad


if __name__ == "__main__":
    os.makedirs(P("previews"), exist_ok=True)
    bw_check()
    mock_level()
    mock_home()
    print("덮임 검사:", cover_check() or "모두 덮음")

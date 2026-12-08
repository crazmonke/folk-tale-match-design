"""폴더별 한눈에 보기(contact sheet)를 previews/에 만들어요.

    python3 tools/sheet.py            # 모든 폴더
    python3 tools/sheet.py A_board    # 한 폴더
"""
import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FOLDERS = ["A_board", "B_boosters", "C_ui", "D_characters", "E_spaces", "F_cutscenes", "G_fx", "H_store"]


def font(sz):
    for p in ("/System/Library/Fonts/AppleSDGothicNeo.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def sheet(folder, cell=220, cols=8, bg=(241, 234, 217), checker=False, files=None, out=None):
    files = files or sorted(glob.glob(os.path.join(ROOT, folder, "*.png")))
    if not files:
        return None
    rows = (len(files) + cols - 1) // cols
    lab = 30
    W, H = cols * cell, rows * (cell + lab) + 60
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.text((16, 14), f"{folder}  (임시 그림 v1, 코드로 그린 시안)", fill=(46, 42, 39), font=font(26))
    for i, fp in enumerate(files):
        x, y = (i % cols) * cell, 60 + (i // cols) * (cell + lab)
        if checker:
            for cy in range(0, cell, 20):
                for cx in range(0, cell, 20):
                    if (cx + cy) // 20 % 2:
                        d.rectangle([x + cx, y + cy, x + cx + 19, y + cy + 19], fill=(225, 218, 200))
        t = Image.open(fp).convert("RGBA")
        t.thumbnail((cell - 16, cell - 16))
        im.paste(t, (x + (cell - t.width) // 2, y + (cell - t.height) // 2), t)
        name = os.path.basename(fp)[:-4]
        d.text((x + 6, y + cell + 2), name[:28], fill=(46, 42, 39), font=font(17))
    out = out or os.path.join(ROOT, "previews", folder + ".png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out)
    return out


if __name__ == "__main__":
    for f in (sys.argv[1:] or FOLDERS):
        p = sheet(f)
        if p:
            print(p)

"""모든 그림을 SVG로 만들고 PNG로 내보내요.

사용법 (drafts-v1 폴더 기준):
    python3 tools/build.py            # 전부
    python3 tools/build.py A_board    # 폴더 이름이 이 글자로 시작하는 것만
    python3 tools/build.py --svg-only # PNG 없이 SVG만

PNG 변환은 macOS의 Google Chrome(헤드리스)을 써요. 투명 배경이 유지돼요.
"""
import concurrent.futures as cf
import importlib
import os
import subprocess
import sys
import tempfile
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from common import S  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MODULES = ["a_board", "b_boosters", "c_ui", "d_characters", "e_spaces", "f_cutscenes", "g_fx", "h_store", "previews"]

jobs = []


def add(folder, name, w, h, fn, png=True, bg=None):
    jobs.append((folder, name, w, h, fn, png, bg))


def write_svg(folder, name, w, h, fn, bg):
    s = S(w, h)
    body = fn(s)
    path = os.path.join(ROOT, "svg", folder, name + ".svg")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fp:
        fp.write(s.doc(body, bg))
    return path


def render(svg, png, w, h):
    os.makedirs(os.path.dirname(png), exist_ok=True)
    with tempfile.TemporaryDirectory() as prof:
        r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                            f"--user-data-dir={prof}", "--default-background-color=00000000",
                            "--force-device-scale-factor=1", f"--window-size={w},{h}",
                            f"--screenshot={png}", "file://" + svg], capture_output=True, text=True, timeout=120)
    if not os.path.exists(png):
        raise RuntimeError(r.stderr[-500:])
    shrink(png)
    return png


def shrink(png, limit=300 * 1024):
    """큰 PNG는 256색(투명 유지)으로 줄여 저장소 용량을 아껴요. 한지 잡음 때문에 원본이 커요."""
    if os.path.getsize(png) <= limit:
        return
    from PIL import Image
    im = Image.open(png).convert("RGBA")
    im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG).save(png, optimize=True)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    svg_only = "--svg-only" in sys.argv
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m:
                continue
            raise
        mod.build(add)
    sel = [j for j in jobs if not args or any(j[0].startswith(a) or j[1] == a for a in args)]
    out = []
    for folder, name, w, h, fn, png, bg in sel:
        try:
            svg = write_svg(folder, name, w, h, fn, bg)
        except Exception:
            print("SVG 실패:", folder, name)
            traceback.print_exc()
            continue
        if png and not svg_only:
            out.append((svg, os.path.join(ROOT, folder, name + ".png"), w, h))
    print(f"SVG {len(sel)}개 작성")
    with cf.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(render, *o): o for o in out}
        for fu in cf.as_completed(futs):
            try:
                fu.result()
            except Exception as e:
                print("PNG 실패:", futs[fu][0], e)
    print(f"PNG {len(out)}개 렌더")


if __name__ == "__main__":
    main()

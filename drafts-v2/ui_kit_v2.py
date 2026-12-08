"""무드보드 UI 키트 시안(mood-ui-kit.png, 840×840)에서 UI 그림을 잘라 게임 그림 v2를 만들어요.

    python3 tools/art/ui_kit_v2.py [시안 PNG] [출력 폴더]

기본 입력은 ../folk-tale-match-design/refs/mood-ui-kit.png, 기본 출력은 게임의 Resources/Ui예요.
그다음 에디터에서 가져오기 설정을 넣어요:
    unity command script run --file AgentScripts/ImportArtV1.cs --entry ImportArtV1.Run

사용자 요청 (2026-12-08): "UI 키트를 맨 처음 시안으로. 하트/별/엽전 아이콘, 영역 UI 문양, 창 테두리를
시안의 단청 무늬 그대로." 외주 전 자체 버전이에요. 시안이 작아서(840px) 3배로 키우고 살짝 선명하게 해요.
바탕(회색, 한지)을 지우고, 창 틀은 시안의 카드에서 그림 내용을 걷어 내고 빈 한지로 채워 9-slice로 써요.
"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "folk-tale-match-design", "refs", "mood-ui-kit.png")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "game", "Assets", "_Project", "Resources", "Ui")
S = 3  # 키우는 배율

IM = np.array(Image.open(SRC).convert("RGB")).astype(float)
GREY = np.array([170.0, 157.0, 142.0])   # 시안 바탕 회색
CREAM = np.array([236.0, 224.0, 200.0])  # 카드 한지


def like(img, ref, lo, hi, tol):
    """ref 색의 밝기만 다른 색(그림자 포함)이면 True."""
    k = (img @ ref) / (ref @ ref)
    err = np.linalg.norm(img - k[..., None] * ref, axis=-1)
    return (k > lo) & (k < hi) & (err < tol), err


def flood(mask):
    """잘라 낸 칸 가장자리에서 이어진 mask 칸만 남겨요 (안쪽의 비슷한 색은 지우지 않게)."""
    h, w = mask.shape
    out = np.zeros_like(mask)
    q = deque()
    for y in range(h):
        for x in (0, w - 1):
            if mask[y, x] and not out[y, x]:
                out[y, x] = True
                q.append((y, x))
    for x in range(w):
        for y in (0, h - 1):
            if mask[y, x] and not out[y, x]:
                out[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not out[ny, nx]:
                out[ny, nx] = True
                q.append((ny, nx))
    return out


def cut(box, bg=GREY, lo=0.55, hi=1.12, tol=16.0):
    """box 영역을 잘라 바탕을 투명하게 한 RGBA 배열(1배)."""
    x0, y0, x1, y1 = box
    rgb = IM[y0:y1, x0:x1]
    m, err = like(rgb, bg, lo, hi, tol)
    m = flood(m)
    # 가장자리를 부드럽게: 바탕 칸 옆의 칸은 바탕과 얼마나 다른지로 반투명
    alpha = np.where(m, 0.0, 1.0)
    edge = (~m) & (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1))
    alpha[edge] = np.clip((err[edge] - tol * 0.5) / (tol * 1.5), 0.35, 1.0)
    return np.dstack([rgb, alpha * 255.0])


def up(arr, sharpen=True):
    """배열(RGBA, 1배) → S배 PIL 이미지. 색은 알파를 곱한 채로 키워 테두리 번짐을 막아요."""
    a = arr[..., 3:4] / 255.0
    pre = np.dstack([arr[..., :3] * a, arr[..., 3:4]]).clip(0, 255).astype(np.uint8)
    img = Image.fromarray(pre)
    img = img.resize((img.width * S, img.height * S), Image.LANCZOS)
    if sharpen:
        img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    o = np.array(img).astype(float)
    al = o[..., 3:4] / 255.0
    rgb = np.where(al > 0.004, o[..., :3] / np.maximum(al, 0.004), 0)
    return Image.fromarray(np.dstack([rgb, o[..., 3:4]]).clip(0, 255).astype(np.uint8))


def save(img, name):
    img.save(os.path.join(OUT, name + ".png"))
    print(f"{name}: {img.width}x{img.height}")


def tile_paper(h, w, patch):
    """한지 조각을 거울 반복으로 깔아요."""
    ph, pw = patch.shape[:2]
    reps_y, reps_x = h // ph + 2, w // pw + 2
    row = np.concatenate([patch if i % 2 == 0 else patch[:, ::-1] for i in range(reps_x)], axis=1)
    big = np.concatenate([row if i % 2 == 0 else row[::-1] for i in range(reps_y)], axis=0)
    return big[:h, :w]


# ------------------------------------------------------------------ 창 틀 (카드 1)
def popup_frame():
    box = (17, 41, 289, 390)
    card = cut(box)
    h, w = card.shape[:2]
    C = 66   # 모서리 장식
    E = 14   # 찢어진 가장자리 띠
    # 오른쪽 위(닫기 단추 자리)는 왼쪽 위 모서리를 뒤집어 넣어요.
    card[:C + 4, w - C - 4:] = card[:C + 4, :C + 4][:, ::-1]
    # 위 띠의 매듭 자리는 왼쪽 띠를 옮겨 와요.
    top = card[:E + 6, C:C + 50].copy()
    card[:E + 6, C + 50:C + 100] = top[:, ::-1]
    card[:E + 6, C + 100:C + 150] = top
    # 안쪽은 빈 한지로 (카드 왼쪽 여백의 깨끗한 한지를 깔아요)
    patch = IM[110:320, 26:66]
    patch = np.dstack([patch, np.full(patch.shape[:2], 255.0)])
    paper = tile_paper(h, w, patch)
    paper[..., :3] = np.array(Image.fromarray(paper[..., :3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(float)
    inner = np.zeros((h, w), bool)
    inner[E:h - E, E:w - E] = True
    # 모서리 장식은 바깥 삼각형 쪽에만 있어요 (안쪽 칸에 걸친 버튼 조각은 지워요).
    yy, xx = np.mgrid[0:h, 0:w]
    dx = np.minimum(xx, w - 1 - xx)
    dy = np.minimum(yy, h - 1 - yy)
    inner &= ~((dx < C) & (dy < C) & (dx + dy < C * 1.3))
    card[inner] = paper[inner]
    img = up(card)
    save(img, "popupFrameBody")
    return C * S, img


def knot():
    box = (128, 16, 172, 96)
    rgb = IM[box[1]:box[3], box[0]:box[2]]
    grey, _ = like(rgb, GREY, 0.55, 1.12, 16)
    paper, _ = like(rgb, CREAM, 0.7, 1.15, 22)
    mx, mn = rgb.max(-1), rgb.min(-1)
    red = (rgb[..., 0] - rgb[..., 1] > 45) | (mx < 120)
    keep = red & ~grey
    a = np.where(keep, 255.0, 0.0)
    # 매듭 둘레를 한 칸 부드럽게
    soft = np.array(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)
    save(up(np.dstack([rgb, soft])), "popupKnot")


def close_button():
    cx, cy, r = 264.5, 67.0, 22.5
    box = (int(cx - r - 2), int(cy - r - 2), int(cx + r + 3), int(cy + r + 3))
    rgb = IM[box[1]:box[3], box[0]:box[2]]
    yy, xx = np.mgrid[box[1]:box[3], box[0]:box[2]] + 0.5
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    a = np.clip((r - d) + 0.5, 0, 1) * 255.0
    save(up(np.dstack([rgb, a])), "iconClose")


# ------------------------------------------------------------------ 버튼
def hstretch(arr, left, right, mid_col, mid_w=12):
    """왼쪽 left칸, 가운데(mid_col 한 줄을 mid_w칸으로), 오른쪽 right칸을 이어 9-slice용으로 줄여요."""
    mid = np.repeat(arr[:, mid_col:mid_col + 1], mid_w, axis=1)
    return np.concatenate([arr[:, :left], mid, arr[:, arr.shape[1] - right:]], axis=1)


def tone(img, mul=1.0, sat=1.0, add=0.0):
    a = np.array(img).astype(float)
    rgb = a[..., :3]
    g = rgb.mean(-1, keepdims=True)
    rgb = (g + (rgb - g) * sat) * mul + add
    a[..., :3] = rgb
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def buttons():
    # 주 버튼: 단청 끝장식의 큰 적색 버튼 (가운데 꽃은 빼요)
    big = cut((242, 610, 598, 702))
    big = hstretch(big, 92, 92, 100)
    img = up(big)
    save(img, "buttonPrimary")
    save(tone(img, 0.86), "buttonPrimaryPressed")
    # 흐린 버튼: 주 버튼을 바랜 회갈색으로 (다른 색은 코드에서 이 그림에 색을 입혀요)
    save(tone(img, 1.0, 0.12, 18), "buttonDisabled")
    # 보조 버튼: 카드 2의 녹색 알약 (한지 위에 있어서 한지를 지워요)
    g = cut((348, 284, 527, 347), bg=CREAM, lo=0.45, hi=1.15, tol=34)
    g = hstretch(g, 60, 60, 92)
    gi = up(g)
    save(gi, "buttonSecondary")
    save(tone(gi, 0.86), "buttonSecondaryPressed")
    return big.shape, g.shape


# ------------------------------------------------------------------ 위 줄 알약과 아이콘
def counter():
    pill = cut((306, 422, 539, 492))
    # 하트와 빈 칸을 빼고 끝장식 + 빈 한지 몸통만
    pill = hstretch(pill, 30, 30, 87)
    save(up(pill), "counterFrame")
    return pill.shape


def largest(mask):
    """가장 큰 덩어리만 남겨요 (알약 테두리 부스러기를 지워요)."""
    h, w = mask.shape
    lab = np.zeros((h, w), int)
    best, best_n, n = 0, 0, 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not lab[y, x]:
                n += 1
                q = deque([(y, x)])
                lab[y, x] = n
                c = 0
                while q:
                    cy, cx = q.popleft()
                    c += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n
                            q.append((ny, nx))
                if c > best_n:
                    best, best_n = n, c
    return lab == best


def icon(box, name, pad=3):
    rgb = IM[box[1]:box[3], box[0]:box[2]]
    paper, err = like(rgb, CREAM, 0.6, 1.15, 26)
    m = flood(paper)
    keep = largest(~m)
    a = np.where(keep, 255.0, 0.0)
    a = np.array(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))).astype(float)
    arr = np.dstack([rgb, a])
    # 정사각형 캔버스 가운데에
    h, w = arr.shape[:2]
    n = max(h, w) + pad * 2
    sq = np.zeros((n, n, 4))
    oy, ox = (n - h) // 2, (n - w) // 2
    sq[oy:oy + h, ox:ox + w] = arr
    save(up(sq), name)


# ------------------------------------------------------------------ 공간 진행 막대 (박 넝쿨)
def progress():
    bar = cut((48, 508, 794, 608))
    ox, oy = 48, 508
    # 초록 채움을 걷어 내고 빈 홈으로: 오른쪽 빈 홈의 줄을 왼쪽으로 옮겨 깔아요.
    x0, x1, y0, y1 = 110 - ox, 418 - ox, 540 - oy, 579 - oy
    src = bar[y0:y1, 425 - ox:690 - ox]
    track = bar.copy()
    fill_w = x1 - x0
    rep = np.concatenate([src, src[:, ::-1], src], axis=1)[:, :fill_w]
    track[y0:y1, x0:x1] = rep
    # 왼쪽 끝 둥근 마개: 오른쪽 끝 마개를 뒤집어서
    cap = bar[y0:y1, 690 - ox:700 - ox][:, ::-1]
    track[y0:y1, x0:x0 + cap.shape[1]] = cap
    save(up(track), "progressTrack")
    # 채움: 초록 알약 (둥근 끝은 모양으로 잘라요)
    fx0, fx1, fy0, fy1 = 113, 415, 542, 577
    rgb = IM[fy0:fy1, fx0:fx1]
    hh, ww = rgb.shape[:2]
    yy, xx = np.mgrid[0:hh, 0:ww] + 0.5
    r = hh / 2.0
    cxl, cxr = r, ww - r
    dx = np.where(xx < cxl, cxl - xx, np.where(xx > cxr, xx - cxr, 0))
    d = np.sqrt(dx ** 2 + (yy - r) ** 2)
    a = np.clip(r - d + 0.5, 0, 1) * 255.0
    fill = np.dstack([rgb, a])
    fill = hstretch(fill, 30, 30, 140)
    save(up(fill), "progressFill")
    # 게임 코드가 쓰는 비율: 막대 그림 안에서 홈의 왼쪽/오른쪽/위/아래 (0~1)
    W, H = bar.shape[1], bar.shape[0]
    print(f"progress track inner: x {(110 - ox) / W:.4f}..{(699 - ox) / W:.4f}, y(from top) {(540 - oy) / H:.4f}..{(579 - oy) / H:.4f}, aspect {W / H:.4f}")


def main():
    os.makedirs(OUT, exist_ok=True)
    c, _ = popup_frame()
    print(f"popupFrameBody corner px: {c}")
    knot()
    close_button()
    b, g = buttons()
    print(f"buttonPrimary border px: L/R {92 * S}, height {b[0] * S}; buttonSecondary L/R {60 * S}, height {g[0] * S}")
    p = counter()
    print(f"counterFrame border px: L/R {30 * S}, height {p[0] * S}")
    icon((336, 434, 391, 488), "iconHeart")
    icon((58, 428, 122, 488), "iconStar")
    icon((592, 430, 652, 488), "iconCoin")
    progress()


if __name__ == "__main__":
    main()

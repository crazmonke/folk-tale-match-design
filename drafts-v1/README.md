# 임시 그림 v1 (코드로 그린 시안)

> 2026-12-08. 상위 폴더의 [외주 아트 명세서](../README.md) v1.1에 적힌 묶음 A~H를 **전부** 명세서의 파일 이름, 캔버스 크기, 레이어 구성대로 그렸어요.
> 그림은 Claude(AI)가 SVG 코드로 그렸어요. 명세서 2.4절에 따라 **최종 납품물이 아니에요.**

## 이 폴더의 쓰임

| 누가 | 어떻게 쓰나요 |
|---|---|
| 개발 | 지금 게임에 들어간 임시 그림(v0)과 빈자리를 대신해요. 파일 이름이 명세서와 같아서 그대로 넣을 수 있어요 |
| 작가님 | **크기, 파일 이름, 레이어를 어떻게 나누는지** 보는 예시예요. 그림체는 따라 하지 않으셔도 돼요. 최종 그림은 작가님 스타일로 새로 그려 주세요 |

## 미리보기

| 레벨 화면 합성 | 홈 화면 합성 (복원 전) |
|---|---|
| ![](previews/mock_level.png) | ![](previews/mock_home.png) |

묶음별 한눈에 보기: [A 보드](previews/A_board.png), [B 부스터](previews/B_boosters.png), [C UI](previews/C_ui.png), [D 캐릭터](previews/D_characters.png), [E 복원 공간](previews/E_spaces.png), [F 컷툰](previews/F_cutscenes.png), [G 효과](previews/G_fx.png), [H 스토어](previews/H_store.png)

블록 흑백 구분 확인 (명세서 A-1): ![](previews/blocks_bw_check.png)

## 폴더

| 폴더 | 내용 | PNG |
|---|---|---|
| `A_board/` | 일반 블록 6(박꽃 포함), 특수 블록 5 + 제비 날개 분리 3, 장애물 11, 칸 바닥·틀·레벨 배경 4 | 29 |
| `B_boosters/` | 부스터 4, 시작 부스터 3, 배지 3, 안내 손가락 2 | 12 |
| `C_ui/` | 아이콘 15, 틀·버튼 20, 연승 넝쿨 4, 결과 연출 7 | 46 |
| `D_characters/` | 7명 × (설정화 1 + 표정 상반신 3) | 28 |
| `E_spaces/` | 공간 2곳 × (base, done, 과제 6개의 before/after/icon) | 40 |
| `F_cutscenes/` | 컷툰 3편 13컷 × 레이어(bg, mid, char_*, fg) + 컷별 미리보기 | 75 |
| `G_fx/` | 효과 소재 15 (흰색, 게임이 색을 입혀요) | 15 |
| `H_store/` | 앱 아이콘, 로고 2, 로딩, 스토어 배경 5 | 9 |
| `svg/` | 모든 그림의 SVG 원본 (아래 "원본" 참고) | |
| `previews/` | 한눈에 보기와 합성 화면 (확인용, 게임에 넣지 않아요) | |
| `tools/` | 그림을 만드는 Python 코드 | |

## 명세서와 다른 점

- **원본 형식**: PSD 대신 SVG예요. SVG 안의 `<g id="...">` 하나가 레이어 하나예요 (Figma, Illustrator, Inkscape에서 레이어로 열려요).
  - 상반신 원본 `svg/D_characters/<이름>_bust.svg`: `hairBack`, `body`, `armL`, `face`, `eyes_open`, `eyes_closed`, `brows_<표정>`, `mouth_<표정>`, `hairFront`, `armR`. 지금 보이지 않는 표정 레이어는 숨김(`display="none"`)이에요. 제비와 아이들은 표정별 묶음 레이어예요.
  - 복원 공간 원본 `svg/E_spaces/<공간>.svg`: `base_under`(과제와 상관없는 바탕), `task<N>_before`, `task<N>_after`(숨김).
  - 컷툰 원본 `svg/F_cutscenes/<컷툰>_<컷>.svg`: `bg`, `mid`, `char_<인물>`, `fg`.
- **컷툰 미리보기**: `<컷툰>_<컷>_preview.png`를 더 만들었어요. 빨간 점선 안(1440×1920)이 화면에 보이는 곳이에요. 게임에는 레이어 파일을 써요.
- **복원 공간의 after 레이어**: 새 모습만이 아니라 "그 자리의 바탕을 다시 칠한 조각"을 함께 담아서 before를 완전히 덮어요 (명세서 6절 검수 기준).
- **로고 글자**: 게임 이름은 아직 가제예요. `logo_en`은 가제 "Folk Tale Match", `logo_ko`는 임시 표기 "포크테일 매치"예요. 이름이 정해지면 바꿔요.
- **스토어 배경 크기**: 명세서에 크기가 없어서 1242×2688(6.5인치 아이폰 세로)로 만들었어요.
- **용량**: 300KB가 넘는 PNG는 256색(투명 유지)으로 줄였어요. 한지 질감 잡음 때문에 원본이 커서예요. 원본 품질이 필요하면 `tools/build.py`에서 `shrink`를 빼고 다시 만들면 돼요.

## 게임에 쓰지 않은 그림 (2026-12-08)

주문자가 v0 그림이 더 낫다고 봐서 게임에는 v0을 다시 넣었어요: `red`, `green`, `blue`, `purple`, `pouch`, `swallow`, `straw1`, `straw2`, `strawBits`. 파일은 비교용으로 남겨 둬요.

## 9-slice 모서리 크기

| 파일 | 캔버스 | 모서리 (px) |
|---|---|---|
| `boardFrame.png` | 512×512 | 128 (가운데는 투명) |
| `popupFrame.png` | 1024×1024 | 160 (매듭은 위쪽 가운데 칸에만 있어서 가로로 늘릴 때 가운데 칸을 늘리지 말고 양옆 칸을 늘려 주세요) |
| `popupFrameBody.png` | 1024×1024 | 160 (매듭 없는 틀. 게임은 이것을 늘리고 `popupKnot.png`(128×272)를 윗변 가운데에 얹어요) |
| `popupPaper.png` | 512×512 | 48 |
| `buttonPrimary*.png`, `buttonDisabled.png` | 512×200 | 좌우 90, 위아래 80 |
| `buttonSecondary*.png` | 384×140 | 좌우 64, 위아래 56 |
| `topBar.png` | 1080×160 | 좌우 80, 위아래 70 |
| `hudPanel.png` | 1000×240 | 좌우 80, 위아래 70 (칸 나눔 선은 늘어나는 칸에 있어서 고정 너비로 쓸 때만 맞아요) |
| `counterFrame.png` | 320×100 | 좌우 48, 위아래 44 |
| `badgeHard.png`, `badgeVeryHard.png` | 384×96 | 좌우 48 |
| `bannerWin.png`, `bannerLose.png` | 1024×256 | 좌우 200 |
| `speechBubble.png` | 512×384 | 좌우 60, 위 60, 아래 90 (꼬리 포함) |

## 확인한 것

- 파일 이름과 캔버스 크기: 명세서 표와 같아요 (`tools/` 코드의 `add(...)` 목록).
- 복원 공간 덮임 검사 (`python3 tools/mock.py`): 과제 12개 모두 after가 before를 완전히 덮고, 다른 과제의 before를 가리지 않아요.
- 블록 흑백 구분: 모양(세로 타원, 줄무늬 원, 뾰족한 잎, 둥근 나팔, 다섯 꼭지 별, 다섯 꽃잎)으로 구분돼요. 대추(빨강)와 박잎(초록)은 흑백 명도가 비슷해서 모양에 기대요.
- 그림 안에 글자가 없어요 (로고만 예외).

## 알려진 한계

- 코드로 그린 평면 그림이라 민화의 붓맛, 손그림 질감이 약해요. 한지 질감은 잡음 필터로 흉내만 냈어요.
- 캐릭터 옆모습과 뒷모습은 정면 그림을 단순하게 바꾼 것이에요. 설정화로서는 참고만 해 주세요.
- 컷툰의 인물 자세는 서 있기, 팔 들기 정도뿐이에요. 장면의 구도와 등장 인물 배치를 보는 용도예요.

## 다시 만들기

macOS, Google Chrome, Python 3 + Pillow가 필요해요.

```bash
cd drafts-v1
python3 tools/build.py          # 전부 (약 2분). 폴더 이름이나 파일 이름을 붙이면 그것만
python3 tools/sheet.py          # 한눈에 보기
python3 tools/mock.py           # 합성 화면, 흑백 확인, 덮임 검사
```

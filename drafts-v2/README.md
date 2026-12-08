# 임시 UI 키트 v2 (`drafts-v2/`)

무드보드 UI 키트 시안([`refs/mood-ui-kit.png`](../refs/mood-ui-kit.png))을 잘라 만든 게임용 임시 UI 그림이에요 (2026-12-08). 시안의 단청 무늬를 게임에서 그대로 보려고 만들었고, **최종 납품물이 아니에요.** 시안이 840px라 3배로 키워서 가까이 보면 흐려요. 작가님은 같은 파일 이름으로 새로 그려 주시면 돼요.

- 만든 방법: [`ui_kit_v2.py`](ui_kit_v2.py) (바탕 지우기 → 3배 키우기 → 9-slice용으로 가운데 줄이기)
- 게임 화면: [`preview.png`](preview.png) (공간 창, 레벨 시작 창, 레벨 화면)

| 파일 | 크기 | 9-slice 모서리 (왼, 아래, 오른, 위 px) |
|---|---|---|
| `popupFrameBody.png` | 816×1047 | 198, 198, 198, 198 |
| `popupKnot.png` | 132×240 | 없음 (고리 약 35%가 틀 위로 나와요) |
| `iconClose.png` | 150×150 | 없음 |
| `buttonPrimary.png`, `buttonPrimaryPressed.png`, `buttonDisabled.png` | 588×276 | 276, 136, 276, 136 |
| `buttonSecondary.png`, `buttonSecondaryPressed.png` | 396×189 | 180, 92, 180, 92 |
| `counterFrame.png` | 240×210 | 90, 103, 90, 103 |
| `iconHeart.png`, `iconStar.png`, `iconCoin.png` | 약 200×200 | 없음 |
| `progressTrack.png` | 2238×300 | 없음 (빈 홈: 가로 8.3%~87.3%, 위에서 32%~71%) |
| `progressFill.png` | 216×105 | 90, 50, 90, 50 |

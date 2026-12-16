# MANUSCRIPT LINK 로고 가이드

씽크온웹(Full Stop) 브랜드 시스템의 소브랜드입니다. 한 장 요약은 `manuscriptlink-logo-guide.png`를 보세요.

## 1. 의미
원고 **세 줄** 끝에 **고리(링크)** 가 달린 모양입니다. 원고(MANUSCRIPT)가 투고·심사·출판·회원관리로 **연결(LINK)** 된다는 뜻입니다.
씽크온웹 심볼(두 줄 + 마침표)과 막대 두께, 간격, 둥근 끝, 그라데이션이 같습니다. 마침표(완성)가 고리(연결)로 바뀐 것만 다릅니다.

## 2. 파일 (`logo/`)
| 종류 | 파일 | 쓰는 곳 |
|---|---|---|
| **2줄형 (기본)** | `manuscriptlink-compact-*.svg` | 시스템 상단, 로그인 화면, 대부분의 곳 |
| 1줄형 | `manuscriptlink-horizontal-*.svg` | 가로로 넓고 낮은 공간 |
| 세로형 | `manuscriptlink-stacked-*.svg` | 정사각 공간, 표지 |
| 보증형 | `manuscriptlink-endorsed-*.svg` | 소개서·제안서·홈페이지 등 씽크온웹 서비스임을 밝힐 곳 |
| 워드마크 | `manuscriptlink-wordmark-*.svg` | 심볼을 쓸 수 없는 좁은 곳 |
| 심볼 | `manuscriptlink-symbol(-gradient/-twotone).svg` | 아이콘, 파비콘, 프로필 |
| 소형 심볼 | `manuscriptlink-symbol-small(-gradient).svg` | 24px 이하 (간격·고리 구멍을 키운 버전) |

각 조합은 `color`(흰 배경) · `color-reversed`(Ink 배경) · `flat`(단색) · `black` · `white` 버전이 있습니다.
웹 아이콘(`web/`): 파비콘, Ink 바탕 앱 아이콘(그라데이션), 웹 매니페스트, `head-snippet.html`.

## 3. 여백과 최소 크기
- 최소 여백 **x = 고리의 지름**. SVG 파일에는 이미 포함되어 있습니다.
- 최소 크기: 2줄형 가로 130px / 30mm, 1줄형 170px / 40mm, 심볼 16px / 6mm (24px 이하는 `-small`).

## 4. 색상
씽크온웹과 같은 팔레트를 씁니다.

| 이름 | HEX | 쓰임 |
|---|---|---|
| Think Blue | `#2747F0` | 단색 로고, LINK 글자(단색) |
| Sky | `#3FA8FF` | 그라데이션 끝, 고리 |
| Ink | `#0B1430` | MANUSCRIPT 글자, **MANUSCRIPT LINK 대표 배경**(앱 아이콘, 소개 섹션) |

- 씽크온웹은 **블루** 바탕, MANUSCRIPT LINK는 **Ink(남색)** 바탕을 대표로 써서 두 브랜드를 구분합니다.
- 그라데이션: 45° 대각선 `#2747F0 → #3FA8FF`, 고리는 `#3B8BFF → #5CC6FF`.

## 5. 서체
워드마크는 Plus Jakarta Sans ExtraBold 대문자(자간 +3%)를 윤곽선으로 바꾼 것입니다. 로고를 타이핑해서 만들지 마세요.

## 6. 하지 마세요
늘이기·찌그러뜨리기, 팔레트 밖 색, 그림자·효과 추가, 회전, 다른 서체로 타이핑, 씽크온웹 심볼과 붙여 새 마크 만들기, 대소문자 바꾸기(Manuscript Link).

## 7. 다시 만들기
```bash
python3 tools/build_ml.py   # brand/kit-ml/logo/*.svg
```

상표 등록 전에는 전문 기관의 유사 상표 검색을 권합니다.

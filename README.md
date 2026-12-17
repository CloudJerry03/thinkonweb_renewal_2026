# thinkonweb_renewal_2026

(주)씽크온웹 브랜드·홈페이지 리뉴얼 작업 저장소.

## 구성
| 경로 | 내용 |
|---|---|
| `brand/kit/` | 확정 로고 키트 — 마침표(Full Stop) 심볼, 대표색 Think Blue `#2747F0`. `logo/`(SVG 원본), `web/`(파비콘·앱 아이콘), `board/`(목업 보드), `GUIDELINES.md`, `guide.html` |
| `brand/kit-ml/` | MANUSCRIPT LINK 소브랜드 로고 키트 — 이어지는 줄 + 마침표 심볼. `logo/`, `web/`, `GUIDELINES.md`, `guide.html` |
| `brand/explorations/` | 로고 시안 라운드 기록(r1 `concepts`·`color` → `r2`~`r8`) |
| `docs/` | 홈페이지(GitHub Pages, Jekyll). 메뉴는 `_data/nav.yml`, 도입 사례 `_data/cases.yml`, 고객사 수 `_data/clients.yml`, 업데이트 소식 글 `_updates/` — 올리는 방법은 [`UPDATE_GUIDE.md`](UPDATE_GUIDE.md) |
| `tools/` | `build_kit.py`(씽크온웹 로고 SVG), `build_ml.py`(MANUSCRIPT LINK 로고 SVG), `shot*.js`(Playwright 스크린샷) |
| `fonts/` | Plus Jakarta Sans ExtraBold (SIL OFL) — 워드마크 윤곽선 생성용 |
| `reference/` | 기존 홈페이지·티스토리 블로그 HTML과 스크린샷(참고용) |

## 다시 만들기
```bash
pip install fonttools uharfbuzz brotli shapely
python3 tools/build_kit.py     # brand/kit/logo/*.svg
python3 tools/build_ml.py      # brand/kit-ml/logo/*.svg (씽크온웹 로고를 함께 씀)
```
홈페이지를 내 컴퓨터에서 미리 보려면 `gem install jekyll` 후 `cd docs && jekyll serve` 를 실행하세요.

로고 키트 zip은 `brand/kit` 폴더를 압축해서 만듭니다(저장소에는 넣지 않음).

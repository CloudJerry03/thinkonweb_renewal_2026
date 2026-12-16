# thinkonweb_renewal_2026

(주)씽크온웹 브랜드·홈페이지 리뉴얼 작업 저장소.

## 구성
| 경로 | 내용 |
|---|---|
| `brand/kit/` | 확정 로고 키트 — 마침표(Full Stop) 심볼, 대표색 Think Blue `#2747F0`. `logo/`(SVG 원본), `web/`(파비콘·앱 아이콘), `board/`(목업 보드), `GUIDELINES.md`, `guide.html` |
| `brand/explorations/` | 로고 시안 라운드 기록(r1 `concepts`·`color` → `r2`~`r8`) |
| `site/` | 홈페이지 시안. `src.html`이 원본, `index.html`은 로고를 넣어 만든 결과물(단독 실행 가능) |
| `tools/` | `build_kit.py`(로고 SVG 생성), `build_site.py`(시안 HTML 생성), `shot*.js`(Playwright 스크린샷) |
| `fonts/` | Plus Jakarta Sans ExtraBold (SIL OFL) — 워드마크 윤곽선 생성용 |
| `reference/` | 기존 홈페이지·티스토리 블로그 HTML과 스크린샷(참고용) |

## 다시 만들기
```bash
pip install fonttools uharfbuzz brotli
python3 tools/build_kit.py     # brand/kit/logo/*.svg
python3 tools/build_site.py    # site/index.html
```
로고 키트 zip은 `brand/kit` 폴더를 압축해서 만듭니다(저장소에는 넣지 않음).

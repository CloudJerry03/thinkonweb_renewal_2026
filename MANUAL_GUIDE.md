# 매뉴얼 올리는 방법

매뉴얼 센터(`…/manuals/`)의 글은 `docs/_manuals/` 폴더의 파일 하나가 글 하나입니다.
GitHub 웹사이트에서 글을 쓰듯이 올리면 1~2분 뒤 홈페이지에 자동으로 반영됩니다.

## 새 매뉴얼 쓰기
1. GitHub 저장소에서 `docs/_manuals` 폴더로 들어갑니다.
2. **Add file → Create new file** 을 누릅니다.
3. 파일 이름을 영문으로 적습니다. 예: `journal-reviewer-accept-invite.md` (이 이름이 글 주소가 됩니다)
4. 아래 틀을 붙여 넣고 내용을 씁니다.
5. **Commit changes** 를 누르면 끝입니다.

```markdown
---
title: 심사 초빙 수락하기
system: journal
role: 심사위원
date: 2026-12-20
---

## 순서
1. 초빙 메일의 링크를 누릅니다.
2. ...
```

### 맨 위 4줄(머리말) 규칙
| 항목 | 쓰는 값 |
|---|---|
| `title` | 글 제목 |
| `system` | `journal`(학술지 투고·심사) · `conference`(학술대회 투고·심사) · `membership`(학회 회원관리) |
| `role` | 저자, 심사위원, 편집장, 부편집장, 초빙편집장, 관리자, 위원장, 회원 중 하나. 모든 역할에 보이게 하려면 `공통` |
| `date` | 올린 날짜 `YYYY-MM-DD`. 최신 날짜가 위에 나옵니다. 고친 날짜를 보여 주려면 `updated: 2027-01-05` 줄을 추가 |

시스템·역할 목록 자체를 바꾸려면 `docs/_data/manual_systems.yml` 을 고치세요.

## 본문 쓰는 법 (Markdown)
- 소제목: `## 제목`
- 순서 목록: `1. 내용`
- 굵게: `**강조**`
- 안내 상자: 줄 앞에 `> `
- 표: 앞에 빈 줄을 하나 둡니다.

## 화면 캡처 넣기
1. `docs/assets/manuals` 폴더에서 **Add file → Upload files** 로 이미지를 올립니다.
2. 본문에 이렇게 씁니다 (파일 이름만 바꾸세요).

```
![투고 화면]({{ '/assets/manuals/submit-step1.png' | relative_url }})
```

## 고치기·지우기
- 고치기: 파일을 열고 연필(Edit) 아이콘 → 수정 → Commit changes
- 지우기: 파일을 열고 `…` → Delete file
- 예시 글 `docs/_manuals/journal-author-example.md` 는 실제 매뉴얼을 올린 뒤 지우세요.

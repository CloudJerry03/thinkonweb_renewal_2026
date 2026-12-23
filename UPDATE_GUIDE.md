# 홈페이지 내용 고치는 법

GitHub 웹 화면에서 파일을 열고 연필(✏️) 버튼으로 고친 뒤 **Commit changes**를 누르면, 1~2분 뒤 사이트에 반영돼요.

## 1. 업데이트 소식 글 올리기

1. `docs/_updates/` 폴더에서 **Add file → Create new file**
2. 파일 이름: `날짜-영문-짧은이름.md` (예: `2027-01-15-review-reminder.md`)
3. 맨 위에 아래 정보를 적고, 그 아래에 본문을 써요.

```
---
title: 심사위원 초빙 메일 일괄 재발송 기능 추가
date: 2027-01-15
product: 논문투고시스템
lede: 목록에 보이는 한 줄 요약
---

본문은 여기부터. 소제목은 ## , 목록은 - 로 시작.
```

- `product`는 목록의 필터 버튼이 돼요. 같은 이름을 쓰면 같은 버튼으로 묶여요.
  예: `MANUSCRIPT LINK`, `논문투고시스템`, `학술대회 관리`, `회원관리`, `디지털 라이브러리`, `홈페이지`
- 최신 글 3개는 메인 화면에도 자동으로 나와요.
- 이미지는 `docs/assets/updates/`에 올리고 본문에
  `![설명](/thinkonweb_renewal_2026/assets/updates/파일이름.png)` 로 넣어요.
- 표를 넣을 때는 표 위에 빈 줄을 한 줄 두세요.
- `(작성 예시)` 글은 실제 글을 올린 뒤 지워도 돼요.

## 2. 도입 사례 추가 (`docs/_data/cases.yml`)

새 사례는 한 줄 추가하고, 캡쳐는 `docs/assets/cases/id.jpg`로 올리면 자동으로 붙어요. 한 번에 찍는 방법은 [`tools/capture/README.md`](tools/capture/README.md).

```
- { name: 한국○○학회, title: 학회 홈페이지, service: homepage, kind: 학회, url: "https://...", image: kxx-home.png }
```

- `service`: homepage / submission / conference / membership / custom
- `kind`: 학회 / 학술대회 / 논문지 / 기관
- `example: true`가 붙은 줄은 시안용 자리표시라 실제 사례로 바꾸거나 지워요.

## 3. 고객사 숫자 (`docs/_data/clients.yml`)

`total`과 항목별 `n`에 숫자를 넣으면 메인 화면 숫자와 "외 ○○곳"이 바뀌어요. 0이면 `000` 자리표시로 보여요.

## 4. 메뉴 (`docs/_data/nav.yml`)

메뉴 이름과 하위 메뉴 순서를 여기서 바꿔요.

## 5. 자주 묻는 질문 (`docs/_data/faq.yml`)

질문 하나가 세 줄이에요. `tags`에 `main`을 넣으면 메인 페이지에, `price`를 넣으면 요금 안내에 나와요. 고객지원 페이지에는 전부 나와요.

```yaml
- q: 질문
  a: 답변
  tags: [main, price]
```

## 6. AWS 로고

AWS에서 받은 공식 로고 파일을 `docs/assets/img/powered-by-aws.svg` (또는 `.png`) 이름으로 넣으면, 모든 페이지의 AWS 띠에 있는 "AWS 로고 자리"가 그 로고로 바뀌어요.

## 7. 메인 화면 대표 사례 (`docs/_data/showcase.yml`)

메인 화면 "이 학회들이 이렇게 쓰고 있어요"에 크게 나오는 사례예요. 첫 번째 항목이 큰 칸이니, 여러 서비스를 함께 쓰는 학회를 맨 위에 두세요.

```yaml
- name: 대한화학회
  services: [학회 홈페이지, 논문 투고, 학술대회]   # 파란 꼬리표로 나와요
  kinds: [soc, jnl, conf]                          # 거르기 버튼: soc 학회, conf 학술대회, jnl 논문지
  text: 한 줄 설명 (없어도 돼요)
  url: https://kchem.org/
  image: kchem.png                                 # docs/assets/cases/ 에 올린 캡처 파일 이름
```

캡처 파일이 없으면 "화면 캡처 준비 중" 자리표시가 나와요. 가로 1600px 이상 PNG를 권해요.

"함께하는 곳"의 흘러가는 이름 띠는 `cases.yml`의 이름을 자동으로 모아서 보여줘요. 위쪽 큰 칸 5곳은 `clients.yml`의 `featured`예요.

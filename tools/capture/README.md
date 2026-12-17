# 도입 사례 캡쳐 자동으로 찍기

`docs/_data/cases.yml`에 있는 사이트를 PC 화면 크기(1440×900)로 한 번에 찍어 `docs/assets/cases/`에 저장해요.
회사 PC처럼 고객사 사이트가 정상으로 보이는 곳에서 실행하세요.

## 처음 한 번 준비

1. [Node.js](https://nodejs.org/) LTS 설치
2. 이 저장소를 내려받기 (GitHub에서 **Code → Download ZIP** 후 압축 풀기, 또는 `git clone`)
3. 터미널(윈도우는 PowerShell)에서:

```
cd tools/capture
npm install
npx playwright install chromium
```

## 실행

저장소 맨 위 폴더에서:

```
node tools/capture/capture.mjs
```

- 크롬 창이 뜨고 사이트가 차례로 열려요. 끝날 때까지 창을 건드리지 마세요. (89곳, 10분 정도)
- 특정 사이트만 다시 찍기: `node tools/capture/capture.mjs kchem kips`
- 팝업이 남아 찍힌 사이트는 직접 닫고 다시 찍거나, 브라우저에서 직접 캡쳐해 같은 이름(`id.jpg`)으로 저장해요.

## 올리기

`docs/assets/cases/` 안의 `.jpg` 파일을 GitHub 웹에서 같은 폴더에 **Add file → Upload files**로 끌어다 놓고 Commit.
파일 이름이 `cases.yml`의 id와 같으면 사이트에 자동으로 붙어요. (yml을 고칠 필요 없음)

## 직접 캡쳐할 때 (스크립트 없이)

크롬에서 사이트를 열고 `F12` → `Ctrl+Shift+P` → `Capture screenshot` 입력 → 저장된 파일 이름을 `id.jpg`(또는 `.png`)로 바꿔 올리면 돼요.

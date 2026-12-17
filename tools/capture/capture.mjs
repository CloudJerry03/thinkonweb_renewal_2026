// 도입 사례 사이트를 자동으로 캡쳐합니다. (회사 PC에서 실행)
// 사용법은 tools/capture/README.md 참고.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const yml = fs.readFileSync(path.join(root, 'docs/_data/cases.yml'), 'utf8');
const out = path.join(root, 'docs/assets/cases');
fs.mkdirSync(out, { recursive: true });

// cases.yml 한 줄에서 id와 url만 읽음
const items = [...yml.matchAll(/id:\s*([\w-]+).*?url:\s*"([^"]+)"/g)].map(m => ({ id: m[1], url: m[2] }));
const only = process.argv.slice(2);              // 특정 id만: node capture.mjs kchem kips
const todo = only.length ? items.filter(i => only.includes(i.id)) : items;

const browser = await chromium.launch({ headless: false, channel: 'chrome' }).catch(() => chromium.launch({ headless: false }));
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: 'ko-KR' });
const fail = [];
for (const [n, it] of todo.entries()) {
  const page = await ctx.newPage();
  try {
    await page.goto(it.url, { waitUntil: 'load', timeout: 45000 });
    await page.waitForTimeout(3000);                 // 슬라이드·애니메이션 대기
    // "오늘 하루 보지 않기" 같은 팝업 닫기 시도
    for (const t of ['닫기', '오늘 하루 보지 않기', 'Close', '×']) {
      const b = page.getByText(t, { exact: true }).first();
      if (await b.isVisible().catch(() => false)) await b.click({ timeout: 1000 }).catch(() => {});
    }
    await page.waitForTimeout(500);
    await page.screenshot({ path: path.join(out, `${it.id}.jpg`), type: 'jpeg', quality: 82 });
    console.log(`[${n + 1}/${todo.length}] ✓ ${it.id}`);
  } catch (e) {
    fail.push(it.id); console.log(`[${n + 1}/${todo.length}] ✗ ${it.id} — ${e.message.split('\n')[0]}`);
  }
  await page.close();
}
await browser.close();
console.log(`\n완료: ${todo.length - fail.length}곳 저장 → docs/assets/cases/`);
if (fail.length) console.log(`실패: ${fail.join(' ')}\n다시 찍기: node tools/capture/capture.mjs ${fail.join(' ')}`);

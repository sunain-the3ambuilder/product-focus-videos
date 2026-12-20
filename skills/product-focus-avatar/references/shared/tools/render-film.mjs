// Renders an HTML page frame by frame (window.render(t) → screenshot) into PNGs.
// The page must set window.DURATION (seconds), window.render(t) and, if it loads assets, window.ready (a Promise).
// Usage: PAGE=/abs/path/page.html W=1080 H=1920 [QR_URL=https://your.site/] node render-film.mjs <frames-dir> [fps=30] [from] [to]
// Also: QUERY=9x16 (added to the page's address as ?9x16), TRANSPARENT=1 (no background), CHROME_PATH=/path/to/chrome.
// Every element with a data-qr attribute is filled with a real, scannable QR to QR_URL (needs react, react-dom, qrcode.react).
// Packages are looked up from the folder you run it in (your product repo or video/ folder), then next to this file,
// so the script works from inside the installed skill without its own node_modules.
import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

async function need(name) {
  for (const from of [join(process.cwd(), 'noop.js'), import.meta.url]) {
    let file; try { file = createRequire(from).resolve(name); } catch { continue; }
    const m = await import(pathToFileURL(file).href); return { ...(m.default ?? {}), ...m };
  }
  console.error(`render-film: can't find "${name}". Run it from the folder where it's installed (npm i -D ${name}; see PIPELINE.md, Setup).`);
  process.exit(1);
}
const { chromium } = await need('playwright');

const dir = process.argv[2]; const fps = Number(process.argv[3] ?? 30);
if (!dir || !process.env.PAGE) { console.error('Usage: PAGE=page.html W=1080 H=1920 node render-film.mjs <frames-dir> [fps] [from] [to]'); process.exit(1); }
mkdirSync(dir, { recursive: true });
let qr = null;
if (process.env.QR_URL) {
  const { createElement } = await need('react'); const { renderToStaticMarkup } = await need('react-dom/server');
  const { QRCodeSVG } = await need('qrcode.react');
  qr = renderToStaticMarkup(createElement(QRCodeSVG, { value: process.env.QR_URL, size: 300, level: 'M', fgColor: '#111111', bgColor: '#FFFFFF' }));
}
const browser = await chromium.launch({ ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : { channel: 'chrome' }),
  args: ['--allow-file-access-from-files', '--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage({ viewport: { width: Number(process.env.W ?? 1920), height: Number(process.env.H ?? 1080) } });
page.on('pageerror', (e) => console.error('page error:', e.message));
await page.goto(pathToFileURL(process.env.PAGE).href + (process.env.QUERY ? `?${process.env.QUERY}` : ''));
if (qr) await page.evaluate((svg) => document.querySelectorAll('[data-qr]').forEach((el) => { el.innerHTML = svg; }), qr);
await page.evaluate(() => window.ready);
const dur = await page.evaluate(() => window.DURATION);
const from = Number(process.argv[4] ?? 0), to = Number(process.argv[5] ?? dur);
for (let n = Math.round(from * fps); n < Math.round(to * fps); n++) {
  await page.evaluate((t) => window.render(t), n / fps);
  await page.screenshot({ path: `${dir}/f${String(n).padStart(5, '0')}.png`, omitBackground: !!process.env.TRANSPARENT });
  if (n % 60 === 0) console.log(`frame ${n}`);
}
await browser.close();

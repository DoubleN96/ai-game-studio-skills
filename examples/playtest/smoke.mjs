// First gate before any human or agent plays: does it load, react and stay free of errors on a phone size?
//   npm install && node smoke.mjs http://localhost:8000/ shots
import { mkdirSync } from 'node:fs';
import { chromium } from 'playwright-core';

const [url, out = 'shots'] = process.argv.slice(2);
if (!url) { console.error('usage: node smoke.mjs <url> [folder]   (CHROME=/path/to/chrome if it is not found)'); process.exit(2); }
mkdirSync(out, { recursive: true });
const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : { channel: 'chrome' });
let failed = 0;
try {
  for (const [w, h] of [[360, 740], [390, 844], [1280, 720]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h }, hasTouch: w < 800, isMobile: w < 800 }), errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    page.on('console', m => m.type() === 'error' && errors.push(m.text()));
    page.on('response', r => r.status() >= 400 && errors.push(`${r.status()} ${r.url()}`));
    await page.goto(url); await page.waitForTimeout(1500); await page.screenshot({ path: `${out}/${w}x${h}-start.png` });
    for (let i = 0; i < 12; i++) { await page.mouse.click(w * (0.2 + 0.6 * Math.random()), h * (0.2 + 0.6 * Math.random())); await page.waitForTimeout(250); }
    await page.screenshot({ path: `${out}/${w}x${h}-after.png` });
    const wide = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
    if (wide) errors.push('the page scrolls sideways');
    console.log(`${w}x${h}: ${errors.length ? 'FAIL ' + [...new Set(errors)].join(' | ') : 'ok'}`); failed += errors.length; await page.close();
  }
} finally { await browser.close(); }
process.exit(failed ? 1 : 0);

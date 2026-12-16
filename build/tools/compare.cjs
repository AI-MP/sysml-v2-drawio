// Side-by-side check: each library shape (cut from the overview PNG) next to the OMG pictures it re-draws.
// Internal evidence only: the sheets contain OMG's pictures, so they are not part of the distributable package.
// Usage: python crops.py <overview.png> <overview-boxes.json> <cropsDir>, then
//        node compare.cjs <cropsDir> <traceability.csv> <omgImagesDir> <outDir>
// Env: PW = path to @playwright/test, CHROME = chrome.exe
const fs = require('fs');
const path = require('path');
const { chromium } = require(process.env.PW || 'playwright');

const [cropDir, csvFile, imgDir, outDir] = process.argv.slice(2);
const PER_PAGE = 14;
const lines = fs.readFileSync(csvFile, 'utf8').replace(/^﻿/, '').trim().split(/\r?\n/);
const head = lines[0].split(',');
const parse = (l) => { const out = []; let cur = '', q = false;
  for (const ch of l) { if (ch === '"') q = !q; else if (ch === ',' && !q) { out.push(cur); cur = ''; } else cur += ch; }
  out.push(cur); return Object.fromEntries(head.map((h, i) => [h, out[i]])); };
const rows = lines.slice(1).map(parse);
const url = (p) => 'file:///' + path.resolve(p).replace(/\\/g, '/');
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

const cells = rows.map((r, i) => {
  // crops are numbered in overview order, which is the CSV's order
  const ours = `<img class="crop" src="${url(path.join(cropDir, String(i + 1).padStart(3, '0') + '.png'))}">`;
  const omg = r.omg_pictures.split(' ').map((p) =>
    `<figure><img src="${url(path.join(imgDir, p + '.svg'))}"><figcaption>${p}</figcaption></figure>`).join('');
  return `<div class="row"><div class="t"><b>${i + 1}. ${esc(r.shape)}</b> <span class="n">${r.note}</span><br><small>${r.clauses}</small></div>
    <div class="ours">${ours}</div><div class="omg">${omg}</div></div>`;
});

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const page = await browser.newPage({ viewport: { width: 1500, height: 800 } });
  for (let p = 0; p * PER_PAGE < cells.length; p++) {
    const html = `<html><head><style>
      body{font:12px Arial;margin:10px;background:#fff}
      .row{display:grid;grid-template-columns:200px 440px 1fr;gap:10px;border-bottom:1px solid #ccc;padding:6px 0;align-items:center}
      .n{background:#222f37;color:#fff;padding:0 4px;border-radius:3px}
      .omg{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
      .crop{max-width:430px;max-height:280px} figure{margin:0;text-align:center} figure img{max-width:380px;max-height:170px}
      figcaption{color:#c00;font-size:10px}
      .hdr{display:grid;grid-template-columns:200px 440px 1fr;gap:10px;font-weight:bold;border-bottom:2px solid #000}
    </style></head><body><div class="hdr"><div>shape · note · clause</div><div>this library</div><div>OMG bnf/images</div></div>
    ${cells.slice(p * PER_PAGE, (p + 1) * PER_PAGE).join('')}</body></html>`;
    const f = path.join(outDir, `compare-${String(p + 1).padStart(2, '0')}.html`);
    fs.writeFileSync(f, html);
    await page.goto(url(f));
    await page.waitForTimeout(300);
    await page.screenshot({ path: f.replace(/\.html$/, '.png'), fullPage: true });
    fs.unlinkSync(f);
  }
  await browser.close();
  console.log(`${cells.length} rows in ${Math.ceil(cells.length / PER_PAGE)} sheets → ${outDir}`);
})();

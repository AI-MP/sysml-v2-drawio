// usage: node sheet.cjs <imagesDir> <outPng> <cols> name1 name2 ...
const path = require('path');
const fs = require('fs');
const { chromium } = require(process.env.PW || 'playwright');
(async () => {
  const [dir, out, cols, ...names] = process.argv.slice(2);
  const cells = names.map(n => {
    const svg = fs.readFileSync(path.join(dir, n + '.svg')).toString('base64');
    return `<figure><img src="data:image/svg+xml;base64,${svg}"><figcaption>${n}</figcaption></figure>`;
  }).join('');
  const html = `<html><body style="margin:8px;background:#fff;font:12px sans-serif">
  <div style="display:grid;grid-template-columns:repeat(${cols},1fr);gap:10px">${cells}</div>
  <style>figure{margin:0;border:1px solid #ddd;padding:4px;text-align:center}img{max-width:100%;max-height:190px}figcaption{color:#c00;font-weight:bold}</style></body></html>`;
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const p = await b.newPage({ viewport: { width: 1500, height: 800 } });
  await p.setContent(html);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();

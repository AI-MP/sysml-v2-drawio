// node verify.cjs <webappDir> <libDir> <outPng>
// Serves draw.io's own web editor locally, opens every library file the way "Open Library from > Device" does
// (LocalLibrary + loadLibrary), then decodes every entry with draw.io's own code and checks it.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PW || 'playwright');
const [ROOT, LIBS, OUT] = process.argv.slice(2);
const PORT = 5299;
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.xml': 'application/xml', '.svg': 'image/svg+xml', '.png': 'image/png', '.gif': 'image/gif' };
const srv = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p); if (!f.startsWith(path.resolve(ROOT))) { res.writeHead(403); return res.end(); }
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); res.end(d); });
}).listen(PORT, '127.0.0.1');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const page = await b.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', (e) => errors.push(String(e)));
  await page.goto(`http://127.0.0.1:${PORT}/?offline=1&stealth=1&splash=0&lang=en&mode=device`);
  await page.waitForSelector('.geMenubar a', { timeout: 60000 });
  await page.evaluate(() => { const o = mxEventSource.prototype.fireEvent; mxEventSource.prototype.fireEvent = function () { if (!window.__ui && this instanceof EditorUi) window.__ui = this; return o.apply(this, arguments); }; });
  await page.evaluate(() => { for (const m of ['updateActionStates', 'refresh', 'updateDocumentTitle']) { const o = EditorUi.prototype[m]; if (o) EditorUi.prototype[m] = function () { if (!window.__ui) window.__ui = this; return o.apply(this, arguments); }; } });
  await page.waitForTimeout(1000);
  await page.mouse.click(1181, 202); await page.waitForTimeout(300); await page.mouse.click(1181, 202);
  await page.setViewportSize({ width: 1401, height: 1000 }); await page.waitForTimeout(1500);
  const files = fs.readdirSync(LIBS).filter((f) => f.endsWith('.xml')).sort();
  const libs = files.map((f) => ({ name: f, text: fs.readFileSync(path.join(LIBS, f), 'utf8') }));
  const report = await page.evaluate((libs) => {
    const ui = window.__ui; if (!ui) return { fatal: 'no EditorUi' };
    const out = [];
    for (const l of libs) {
      const r = { name: l.name, entries: 0, bad: [], kinds: 0 };
      try {
        ui.loadLibrary(new LocalLibrary(ui, l.text, l.name));
        const doc = mxUtils.parseXml(l.text);
        const items = JSON.parse(mxUtils.getTextContent(doc.documentElement));
        r.entries = items.length;
        for (const it of items) {
          try {
            const cells = ui.stringToCells(Graph.decompress(it.xml));
            if (!cells.length) r.bad.push(it.title + ': no cells');
            if (cells.some((c) => c.value && c.value.getAttribute && c.value.getAttribute('kind'))) r.kinds++;
            else r.bad.push(it.title + ': no kind');
          } catch (e) { r.bad.push(it.title + ': ' + e.message); }
        }
      } catch (e) { r.bad.push('load: ' + e.message); }
      out.push(r);
    }
    out.push({ sidebarTitles: [...document.querySelectorAll('.geSidebarContainer .geTitle')].map((e) => e.textContent.trim()).filter((t) => /SysML| diagram$/.test(t)) });
    return out;
  }, libs);
  console.log(JSON.stringify(report, null, 1));
  console.log('page errors:', errors.length ? errors : 'none');
  await page.screenshot({ path: OUT });
  await b.close(); srv.close();
})();

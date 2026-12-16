// node url_test.cjs <webappDir> <libDir> <outPng>
// Loads the libraries the way a one-click link does (?splash=0&clibs=U<url>;U<url>...) and reports the sidebar
// sections draw.io built and how many shapes each holds.
// The editor runs on one port, the library files on another with CORS open, standing in for
// raw.githubusercontent.com. draw.io fetches a cross-origin library directly only from hosts it trusts
// (Editor.isCorsEnabledForUrl: raw.githubusercontent.com is hard-coded); the test adds its own host with draw.io's
// `cors` URL parameter, so the same code path runs. Not `stealth=1`: draw.io treats that as offline and then skips
// URL libraries. Every request that is not to 127.0.0.1 is blocked.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PW || 'playwright');
const [ROOT, LIBS, OUT] = process.argv.slice(2);
const APP = 5301, RAW = 5302;
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.xml': 'application/xml', '.svg': 'image/svg+xml', '.png': 'image/png', '.gif': 'image/gif' };
const serve = (root, cors) => (req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(root, p); if (!path.resolve(f).startsWith(path.resolve(root))) { res.writeHead(403); return res.end(); }
  fs.readFile(f, (e, d) => {
    if (e) { res.writeHead(404); return res.end(); }
    const h = { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }; if (cors) h['Access-Control-Allow-Origin'] = '*';
    res.writeHead(200, h); res.end(d);
  });
};
const app = http.createServer(serve(ROOT, false)).listen(APP, '127.0.0.1');
const raw = http.createServer(serve(LIBS, true)).listen(RAW, '127.0.0.1');
(async () => {
  const files = fs.readdirSync(LIBS).filter((f) => f.endsWith('.xml')).sort();
  // A section is named by the file's <mxlibrary title="..."> (entities decoded), else by the file name without .xml.
  const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
  const titles = files.map((f) => { const m = /^<mxlibrary title="([^"]*)"/.exec(fs.readFileSync(path.join(LIBS, f), 'utf8'));
    return m ? unesc(m[1]) : f.replace(/\.xml$/, ''); });
  const clibs = files.map((f) => 'U' + encodeURIComponent(`http://127.0.0.1:${RAW}/${f}`)).join(';');
  const cors = encodeURIComponent(`^http://127\\.0\\.0\\.1:${RAW}/`);
  const url = `http://127.0.0.1:${APP}/?splash=0&lang=en&cors=${cors}&clibs=${clibs}`;
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const page = await b.newPage({ viewport: { width: 1400, height: 1000 } });
  await page.route('**/*', (r) => (new URL(r.request().url()).hostname === '127.0.0.1' ? r.continue() : r.abort()));
  const errors = []; page.on('pageerror', (e) => errors.push(String(e)));
  const fetched = []; page.on('response', (res) => { if (res.url().includes(`:${RAW}/`)) fetched.push(`${res.status()} ${res.url().split('/').pop()}`); });
  await page.goto(url);
  await page.waitForSelector('.geMenubar a', { timeout: 60000 });
  await page.waitForTimeout(8000);
  const sections = [];
  for (const t of await page.$$('.geSidebarContainer a.geTitle')) {
    const name = (await t.textContent()).trim();
    if (!titles.includes(name)) continue;
    const count = () => t.evaluate((e) => (e.nextElementSibling ? e.nextElementSibling.querySelectorAll('a.geItem').length : -1));
    if ((await count()) === 0) { await t.click(); await page.waitForTimeout(1500); }  // collapsed sections render on open
    sections.push({ name, shapes: await count() });
  }
  await page.screenshot({ path: OUT });
  console.log(JSON.stringify({ fetched: fetched.length, sections, errors }));
  await b.close(); app.close(); raw.close();
})();

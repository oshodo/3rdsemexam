// Serve ExamPrep/web/out and screenshot pages: node tools/shots.mjs <outdir> <path> [path...]
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("../../Motivation3D/node_modules/playwright-core");
const OUT = path.resolve("web/out");
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".txt": "text/plain", ".svg": "image/svg+xml", ".ico": "image/x-icon" };
const srv = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0].split("#")[0]);
  let f = path.join(OUT, p);
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
  if (!fs.existsSync(f)) { res.writeHead(404); return res.end("404"); }
  res.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
}).listen(3007);
const [dir, ...pages] = process.argv.slice(2);
fs.mkdirSync(dir, { recursive: true });
const browser = await chromium.launch({ channel: "chrome", headless: true });
const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
for (const [i, p] of pages.entries()) {
  const [url, action] = p.split("|");
  await page.goto("http://localhost:3007" + url, { waitUntil: "networkidle" });
  if (action === "submit") { await page.click("text=Submit & show answers"); await page.waitForTimeout(300); }
  if (action === "open") { await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true))); }
  await page.screenshot({ path: path.join(dir, `${i}.png`), fullPage: false });
  console.log(i, url, action || "", "height", await page.evaluate(() => document.body.scrollHeight));
}
console.log("errors:", errors.length ? errors.slice(0, 5) : "none");
await browser.close(); srv.close();

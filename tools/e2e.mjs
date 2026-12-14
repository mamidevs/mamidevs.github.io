#!/usr/bin/env node
// End-to-end checks in a real Chrome, over the DevTools protocol. No dependencies (Node 22+).
//
//   python3 -m http.server 8765 --bind 127.0.0.1     # in the repository root
//   node tools/e2e.mjs [http://127.0.0.1:8765]
//
// Exit code 0 when every check passes, 1 otherwise.
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const BASE = (process.argv[2] || "http://127.0.0.1:8765").replace(/\/$/, "");
const CHROME = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9335;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const profile = mkdtempSync(join(tmpdir(), "e2e-"));
const chrome = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, "--no-first-run", "about:blank"], { stdio: "ignore" });

let wsUrl;
for (let i = 0; i < 60 && !wsUrl; i++) {
  try { wsUrl = (await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json()).webSocketDebuggerUrl; } catch { await sleep(200); }
}
if (!wsUrl) { console.error("Chrome did not start"); process.exit(1); }
const sock = new WebSocket(wsUrl);
await new Promise((r) => (sock.onopen = r));
let seq = 0;
const waiting = new Map();
sock.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
const send = (method, params = {}, sessionId) => new Promise((res, rej) => {
  const n = ++seq;
  waiting.set(n, (d) => (d.error ? rej(new Error(`${method}: ${d.error.message}`)) : res(d.result)));
  sock.send(JSON.stringify({ id: n, method, params, sessionId }));
});

async function open(path, width, height, { reduce = false } = {}) {
  const { targetId } = await send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
  const s = (m, p) => send(m, p, sessionId);
  await s("Page.enable");
  await s("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: width < 600 });
  await s("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: reduce ? "reduce" : "no-preference" }] });
  await s("Page.navigate", { url: BASE + path });
  await sleep(2600);
  const js = async (expression) => {
    const r = await s("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
    return r.result.value;
  };
  const click = async (selector) => {
    const p = await js(`(() => { const el = document.querySelector(${JSON.stringify(selector)}); el.scrollIntoView({ block: "center", behavior: "instant" }); const b = el.getBoundingClientRect(); return { x: b.left + Math.min(b.width / 2, 120), y: b.top + 28 }; })()`);
    await sleep(350);
    for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) {
      await s("Input.dispatchMouseEvent", { type, x: p.x, y: p.y, button: "left", clickCount: 1 });
    }
  };
  const move = (x, y) => s("Input.dispatchMouseEvent", { type: "mouseMoved", x, y });
  const close = () => send("Target.closeTarget", { targetId });
  return { js, click, move, close };
}

const results = [];
const check = (name, pass, detail = "") => { results.push(pass); console.log(`${pass ? "PASS" : "FAIL"}  ${name}${detail ? "  — " + detail : ""}`); };
// position of a card in page coordinates, so scrolling does not count as movement
const where = (id) => `(() => { const c = document.getElementById(${JSON.stringify(id)}); const b = c.getBoundingClientRect(); const m = c.querySelector(".more"); return { left: Math.round(b.left), top: Math.round(b.top + scrollY), width: Math.round(b.width), height: Math.round(b.height), open: c.open, more: Math.round(m.getBoundingClientRect().height), inView: b.top >= 90 && b.top < innerHeight - 60 }; })()`;
const same = (a, b) => Math.abs(a.left - b.left) <= 1 && Math.abs(a.top - b.top) <= 1 && Math.abs(a.width - b.width) <= 1;

async function cardSuite(label, path, width, height, target, neighbour) {
  const page = await open(path, width, height);
  check(`${label}: no horizontal overflow`, await page.js("document.documentElement.scrollWidth <= innerWidth"), `scrollWidth ${await page.js("document.documentElement.scrollWidth")} / ${width}`);
  check(`${label}: language switch is lowercase`, (await page.js("[...document.querySelectorAll('.lang a')].map(a => a.textContent).join(',')")) === "en,tr");

  // bring the card on screen first and let its entrance finish, so only the click can move it
  await page.js(`document.getElementById(${JSON.stringify(target)}).scrollIntoView({ block: "center", behavior: "instant" })`);
  await sleep(1500);
  const before = await page.js(where(target));
  const beside = neighbour ? await page.js(where(neighbour)) : null;
  await page.click(`#${CSS.escape(target)} summary`);
  const samples = [];
  for (let k = 0; k < 9; k++) { await sleep(55); samples.push(await page.js(where(target))); }
  await sleep(900);
  const after = await page.js(where(target));
  check(`${label}: ${target} opens`, after.open && after.more > 60, `details height ${after.more}px`);
  check(`${label}: ${target} keeps its column and width while opening`, samples.every((x) => same(x, before)) && same(after, before), `x ${before.left}→${after.left}, y ${before.top}→${after.top}, w ${before.width}→${after.width}`);
  const steps = new Set(samples.map((x) => x.more).filter((v) => v > 4 && v < after.more - 4)).size;
  const rising = samples.every((x, i) => i === 0 || x.more >= samples[i - 1].more);
  check(`${label}: opening is gradual, not a jump`, steps >= 3 && rising, `heights ${samples.map((x) => x.more).join(", ")} → ${after.more}`);
  check(`${label}: the opened card is on screen`, after.inView);
  if (neighbour) {
    const besideAfter = await page.js(where(neighbour));
    check(`${label}: neighbour ${neighbour} does not move`, same(besideAfter, beside), `x ${beside.left}→${besideAfter.left}, y ${beside.top}→${besideAfter.top}, w ${beside.width}→${besideAfter.width}`);
  }

  await page.click(`#${CSS.escape(target)} summary`);
  await sleep(140);
  const closing = await page.js(where(target));
  await sleep(900);
  const closed = await page.js(where(target));
  check(`${label}: closing is gradual`, closing.open && closing.more > 4 && closing.more < after.more, `height at 140ms ${closing.more}px of ${after.more}px`);
  check(`${label}: ${target} closes and stays in place`, !closed.open && same(closed, before), `x ${before.left}→${closed.left}, y ${before.top}→${closed.top}`);
  return page;
}
// CSS.escape is not defined in Node
globalThis.CSS ??= { escape: (v) => v.replace(/([^\w-])/g, "\\$1") };

try {
  // ── desktop, English ──
  const d = await cardSuite("desktop 1440", "/", 1440, 900, "crawlkit", "curlx");
  const box = await d.js(`(() => { const c = document.getElementById("exitloom"); c.scrollIntoView({ block: "center", behavior: "instant" }); const b = c.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 }; })()`);
  await sleep(300);
  await d.move(box.x - 20, box.y - 10); await d.move(box.x, box.y);
  await sleep(250);
  const lit = await d.js(`(() => { const c = document.getElementById("exitloom"); return { lit: c.style.getPropertyValue("--lit"), mx: c.style.getPropertyValue("--mx"), sx: c.style.getPropertyValue("--sx") }; })()`);
  check("desktop 1440: the pointer lights the glass under it", lit.lit === "1" && lit.mx.endsWith("px") && lit.sx.endsWith("%"), JSON.stringify(lit));
  await d.move(5, 5);
  await sleep(250);
  check("desktop 1440: the light leaves with the pointer", (await d.js(`document.getElementById("exitloom").style.getPropertyValue("--lit")`)) === "0");
  check("desktop 1440: the flagship card starts open with its diagram", await d.js(`(() => { const c = document.getElementById("readback"); return c.open && !!c.querySelector(".dia svg"); })()`));
  check("desktop 1440: contact email is the new address", await d.js(`[...document.querySelectorAll('a[href^="mailto:"]')].every(a => a.href === "mailto:dev.muhammed.korkmaz@gmail.com") && !document.documentElement.innerHTML.includes("typkmz@gmail.com")`));
  await d.close();

  // ── deep link opens a card ──
  const h = await open("/#exitloom", 1440, 900);
  await sleep(900);
  check("deep link #exitloom opens that card", await h.js(`document.getElementById("exitloom").open`));
  await h.close();

  // ── phone, Turkish ──
  const m = await cardSuite("phone 390", "/tr/", 390, 844, "curlx", null);
  check("phone 390: the email sits on one line", await m.js(`(() => { const a = document.querySelector(".mail"); return a.getClientRects().length === 1; })()`));
  check("phone 390: every dock link and the switch are inside the screen", await m.js(`[...document.querySelectorAll(".bar a")].filter(a => a.offsetParent).every(a => { const b = a.getBoundingClientRect(); return b.left >= 0 && b.right <= innerWidth; })`));
  check("phone 390: the phone diagram is the tall one", await m.js(`(() => { const d = document.querySelector("#readback .dia"); return getComputedStyle(d.querySelector(".tall")).display !== "none" && getComputedStyle(d.querySelector(".wide")).display === "none"; })()`));
  await m.close();

  // ── reduced motion: instant, no animation ──
  const r = await open("/", 1440, 900, { reduce: true });
  await r.click("#flotilla summary");
  await sleep(120);
  check("reduced motion: a card opens at once", await r.js(`(() => { const c = document.getElementById("flotilla"); return c.open && c.querySelector(".more").getBoundingClientRect().height > 60; })()`));
  check("reduced motion: nothing stays hidden", await r.js(`[...document.querySelectorAll("[data-r]")].every(el => el.classList.contains("in"))`));
  await r.close();
} catch (err) {
  check("test run completed", false, String(err.message || err));
}

sock.close();
chrome.kill();
await sleep(300);
rmSync(profile, { recursive: true, force: true });
const failed = results.filter((x) => !x).length;
console.log(`\n${results.length - failed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);

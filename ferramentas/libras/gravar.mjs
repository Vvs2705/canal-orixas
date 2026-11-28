// Grava o avatar oficial do VLibras sinalizando glosas, quadro a quadro, em PNG com alfa.
// Relógio virtual: requestAnimationFrame/performance.now/Date.now são controlados pela página,
// então cada quadro avança exatamente 1/fps de tempo do Unity (independe da lentidão do SwiftShader).
// Antes de cada quadro espera as requisições de rede terminarem: a espera pelos sinais do
// dicionário não vira tempo parado no vídeo.
// uso: node gravar.mjs --unity <pasta app/unity> --outroot <pasta> --lote lote.json [--w 720 --h 960 --avatar icaro --perso avatar_retinto.json]
//   --perso: cores do avatar (corpo, cabelo, sombrancelhas, camisa, calca, iris, olhos). O player só aceita
//   personalização vinda de vlibras.gov.br; a requisição é respondida localmente aqui, sem sair da máquina.
//   lote.json = [{"id":"L01","glosa":"...","speed":1.5}, ...]  -> <outroot>/<id>_<speed>x/f_0000.png... + meta.json
import { chromium } from "playwright-core";
import { mkdirSync, writeFileSync, readFileSync, existsSync } from "node:fs";
import { join, extname } from "node:path";

const arg = (k, d) => { const i = process.argv.indexOf("--" + k); return i < 0 ? d : (process.argv[i + 1] ?? true); };
const UNITY = arg("unity"), ROOT = arg("outroot"), LOTE = JSON.parse(readFileSync(arg("lote"), "utf8"));
const W = +arg("w", 720), H = +arg("h", 960), FPS = 24, DT = 1000 / FPS;
const AVATAR = arg("avatar", "icaro"), MAX_S = +arg("max", 40), TAIL = +arg("tail", 8), PERSO = arg("perso");
const PERSO_URL = "https://vlibras.gov.br/config/perso.json";
const DICT = "https://dicionario2.vlibras.gov.br/2018.3.1/WEBGL/";
if (!UNITY || !ROOT) throw new Error("faltou --unity ou --outroot");
const log = (...a) => process.stdout.write(a.join(" ") + "\n");

const CLOCK = () => {
  const rRAF = window.requestAnimationFrame.bind(window), rCAF = window.cancelAnimationFrame.bind(window);
  const rNow = performance.now.bind(performance), rDate = Date.now;
  let manual = false, vt = 0, date0 = 0, id = 1e9; const q = new Map();
  window.__ev = [];
  window.requestAnimationFrame = (cb) => { if (!manual) return rRAF(cb); q.set(++id, cb); return id; };
  window.cancelAnimationFrame = (i) => { q.delete(i); rCAF(i); };
  performance.now = () => (manual ? vt : rNow());
  Date.now = () => (manual ? date0 + vt : rDate());
  window.__vc = {
    start() { vt = rNow(); date0 = rDate() - vt; manual = true; },
    // passo + captura na MESMA tarefa: com preserveDrawingBuffer=false o buffer é limpo depois da apresentação
    step(ms, grab) {
      vt += ms; const cbs = [...q.values()]; q.clear(); for (const cb of cbs) cb(vt);
      return [cbs.length, grab ? document.querySelector("#gameContainer canvas").toDataURL("image/png").split(",")[1] : null];
    },
    now: () => vt,
  };
  window.addEventListener("message", (e) => {
    if (e.data && e.data.type === "unity_event") window.__ev.push({ ev: e.data.event, data: e.data.data, t: manual ? vt : -1 });
  });
};

// Usa o Chrome instalado (perfil temporário próprio do Playwright; não mexe no Chrome aberto do usuário).
// --chrome <caminho> troca o executável.
const CHROME = arg("chrome", "C:/Program Files/Google/Chrome/Application/chrome.exe");
const browser = await chromium.launch({ executablePath: CHROME, headless: true, args: ["--enable-unsafe-swiftshader", "--mute-audio"] });
try {
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await ctx.route("http://vl.local/**", (route) => {
    const p = join(UNITY, decodeURIComponent(new URL(route.request().url()).pathname));
    if (!existsSync(p)) return route.fulfill({ status: 404, body: "" });
    const ct = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json" }[extname(p)] || "application/octet-stream";
    return route.fulfill({ status: 200, contentType: ct, body: readFileSync(p) });
  });
  // perso.json -> arquivo local; qualquer imagem (logo da camisa) -> PNG transparente, senão o Unity estampa um placeholder
  const VAZIO = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAJ0lEQVR4nO3BAQ0AAADCoPdPbQ43oAAAAAAAAAAAAAAAAAAAAIDODUBAAAENBzWNAAAAAElFTkSuQmCC", "base64");
  if (PERSO) await ctx.route("https://vlibras.gov.br/config/**", (route) => {
    const json = route.request().url() === PERSO_URL;
    return route.fulfill({ status: 200, contentType: json ? "application/json" : "image/png", body: json ? readFileSync(PERSO) : VAZIO, headers: { "Access-Control-Allow-Origin": "*" } });
  });
  await ctx.addInitScript(CLOCK);
  const page = await ctx.newPage();
  let inflight = 0; const falhas = [];
  page.on("request", () => inflight++);
  page.on("requestfinished", () => inflight--);
  page.on("requestfailed", (r) => { inflight--; falhas.push(r.url()); });
  page.on("console", (m) => { if (m.type() === "error") log("[console.error]", m.text().slice(0, 200)); });
  page.on("pageerror", (e) => log("[pageerror]", String(e).slice(0, 200)));

  const send = (method, params) => page.evaluate(([m, p]) => window.getUnityInstance().SendMessage("PlayerManager", m, p), [method, params]);
  const events = () => page.evaluate(() => window.__ev);
  const idle = async () => { const t = Date.now(); while (inflight > 0 && Date.now() - t < 20000) await new Promise((r) => setTimeout(r, 15)); };
  const step = async (grab) => { await idle(); return page.evaluate(([ms, g]) => window.__vc.step(ms, g), [DT, grab]); };
  const isEnd = (e) => e.ev === "on_playing_state_change" && e.data[0] === "False" && e.data[3] === "False";
  const isPlay = (e) => e.ev === "on_playing_state_change" && e.data[0] === "True";
  // o Unity manda um "parado" antes do "tocando" ao receber playNow: o fim só vale depois do primeiro "tocando"
  const ended = (ev) => { const p = ev.findIndex(isPlay); return p >= 0 && ev.slice(p + 1).some(isEnd); };

  const t0 = Date.now();
  await page.goto("http://vl.local/index.html");
  while (!(await events()).some((e) => e.ev === "on_load_player")) {
    if (Date.now() - t0 > 240000) throw new Error("player não carregou");
    await page.waitForTimeout(250);
  }
  log("player carregado em", ((Date.now() - t0) / 1000).toFixed(1), "s");
  await send("setBaseUrl", DICT);
  await send("Change", AVATAR);
  await send("setSubtitlesState", 0);
  await page.waitForTimeout(3000);
  if (PERSO) { await send("setURL", PERSO_URL); await page.waitForTimeout(6000); }
  await page.evaluate(() => window.__vc.start());
  for (let i = 0; i < 24; i++) await step(false); // assenta o repouso
  mkdirSync(ROOT, { recursive: true });
  writeFileSync(join(ROOT, "repouso.png"), Buffer.from((await step(true))[1], "base64"));

  for (const item of LOTE) {
    const out = join(ROOT, `${item.id}_${item.speed}x`);
    mkdirSync(out, { recursive: true });
    await send("setSlider", item.speed);
    for (let i = 0; i < 6; i++) await step(false);
    const k = (await events()).length, tv0 = await page.evaluate(() => window.__vc.now()), tr = Date.now();
    await send("playNow", item.glosa);
    let fim = -1, f = 0;
    for (; f < MAX_S * FPS; f++) {
      const [n, png] = await step(true);
      if (n === 0) throw new Error("Unity parou de pedir requestAnimationFrame");
      writeFileSync(join(out, `f_${String(f).padStart(4, "0")}.png`), Buffer.from(png, "base64"));
      if (fim < 0 && ended((await events()).slice(k))) fim = f;
      if (fim >= 0 && f >= fim + TAIL) break;
    }
    const ev = (await events()).slice(k).map((e) => ({ ...e, t: e.t < 0 ? null : +((e.t - tv0) / 1000).toFixed(3) }));
    writeFileSync(join(out, "meta.json"), JSON.stringify({ ...item, fps: FPS, w: W, h: H, frame_fim_evento: fim, quadros: f + 1, eventos: ev }, null, 1));
    log(item.id, item.speed + "x", "fim_evento", fim, "quadros", f + 1, "em", ((Date.now() - tr) / 1000).toFixed(1), "s");
    for (let i = 0; i < 12; i++) await step(false); // volta ao repouso antes da próxima
  }
  if (falhas.length) log("requisições com falha:", falhas.slice(0, 10).join(" "));
  log("total", ((Date.now() - t0) / 1000).toFixed(1), "s");
} finally {
  await browser.close();
}

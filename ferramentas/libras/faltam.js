// uso: node faltam.js glosas.json signs.txt velocidade saida.json [glosa1|glosa2...]
// lista as glosas da cadeia (ou só as passadas) ainda não gravadas nessa velocidade em ../raw*
const fs = require("fs"), path = require("path");
const [gj, st, sp, out, so] = process.argv.slice(2);
const g = JSON.parse(fs.readFileSync(gj, "utf8")), dic = new Set(fs.readFileSync(st, "utf8").split(/\r?\n/));
const feitos = new Set();
for (const r of fs.readdirSync("..").filter((d) => /^raw[\w]*$/.test(d)))
  for (const d of fs.readdirSync(path.join("..", r))) {
    const m = path.join("..", r, d, "meta.json");
    if (fs.existsSync(m)) { const j = JSON.parse(fs.readFileSync(m, "utf8")); feitos.add(j.glosa + "|" + j.speed); }
  }
const filtro = so ? new Set(so.split("|")) : null, lote = [];
for (const [id, vs] of Object.entries(g.falas)) vs.forEach(([gl], i) => {
  const bad = gl.split(" ").filter((t) => !dic.has(t) && !g.datilologia.includes(t));
  if (bad.length) throw new Error(id + " nível " + i + " fora do dicionário: " + bad);
  if ((!filtro || filtro.has(gl)) && !feitos.has(gl + "|" + Number(sp))) lote.push({ id: id + "r" + i, glosa: gl, speed: Number(sp) });
});
for (const [id, v] of g.passos) if (!g.falas[id][v]) throw new Error("passo inválido " + id + " " + v);
fs.writeFileSync(out, JSON.stringify(lote, null, 1));
process.stdout.write(lote.length + " a gravar: " + lote.map((x) => x.id).join(" ") + "\n");

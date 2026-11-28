# Acrescenta um nível 0 ultracurto (rascunho) antes da cadeia de glosas das falas indicadas, para a Libras caber no vídeo.
# O nível 0 antigo vira nível 1; os "passos" são deslocados e ganham (fala, 1) na frente, então
# montar_libras.py devolve a glosa anterior sempre que ela couber.
# uso: python -I encurtar_glosas.py <glosas_revisao.json> <signs.txt> L01="FOLHA PODER" L02="..." ...
import json
import sys

NOTA = "nivel0 encurtado 25/11 para caber, revisar"
arq, signs = sys.argv[1], sys.argv[2]
novas = dict(a.split("=", 1) for a in sys.argv[3:])
g = json.load(open(arq, encoding="utf-8"))
dic = set(open(signs, encoding="utf-8").read().split("\n"))
for fid, gl in novas.items():
    ruins = [t for t in gl.split() if t not in dic and t not in g["datilologia"]]
    if ruins:
        sys.exit(f"{fid}: fora do dicionário: {ruins}")
    if fid not in g["falas"]:
        sys.exit(f"{fid} não existe")
    if g["falas"][fid][0][1] == NOTA:
        sys.exit(f"{fid} já foi encurtada")
for fid, gl in novas.items():
    g["falas"][fid].insert(0, [gl, NOTA])
g["passos"] = [[f, 1] for f in novas] + [
    [f, v + 1] if f in novas else [f, v] for f, v in g["passos"]
]
json.dump(g, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sys.stdout.write(f"encurtadas: {', '.join(novas)}\n")

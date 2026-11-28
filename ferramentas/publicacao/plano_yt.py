import json, re, datetime, pathlib

R = pathlib.Path(r"C:\Users\VINICIUS\Videos\MEUS PROJETOS\Canal dark Orixas")
VF = R / "VIDEOS FINAIS"
vids = {}
for p in VF.rglob("*.mp4"):
    m = re.match(r"Ep (\d+) - ", p.name)
    vids[int(m.group(1))] = p
start = datetime.date(2026, 11, 28)
horas = ["12:00", "19:00"]
out = []
for i, n in enumerate(sorted(vids)):
    p = vids[n]
    capa = p.parent / "capas" / (p.stem + ".jpg")
    assert capa.exists(), capa
    d = (
        (R / "episodios" / f"ep{n:02d}" / "texto" / "descricao.txt")
        .read_text(encoding="utf-8")
        .strip()
        .splitlines()
    )
    titulo = d[0].strip()
    corpo = "\n".join(d[1:]).strip()
    corpo = corpo.replace("(imagem, 3D e voz)", "(imagem e voz)")
    corpo = re.sub(r"#fyp\b", "#shorts", corpo)
    if "#shorts" not in corpo:
        corpo += " #shorts"
    corpo += "\n\nContos Ancestrais: histórias do candomblé e da umbanda."
    assert len(titulo) <= 100, titulo
    dia = start + datetime.timedelta(days=i // 2)
    out.append(
        {
            "ep": n,
            "serie": p.parent.name,
            "video": str(p),
            "capa": str(capa),
            "titulo": titulo,
            "descricao": corpo,
            "data": dia.strftime("%d/%m/%Y"),
            "hora": horas[i % 2],
            "status": "pendente",
        }
    )
(VF / "agenda_youtube.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"
)
print(len(out), out[0]["titulo"], out[-1]["data"], out[-1]["hora"])
print(max(len(o["descricao"]) for o in out))


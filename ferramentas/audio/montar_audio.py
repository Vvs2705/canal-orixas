# Audio de um episodio: falas soltas + efeitos + trilha -> audio/final/ (mix.wav, voz.wav, tempos.json, palavras.json)
# Mesmo metodo do Ep. 1 (episodios/ep01/scripts/refazer_audio.py), mas generico.
# Entrada em episodios/epNN/audio/fonte/:
#   falas/LNN.mp3      uma fala por arquivo (ElevenLabs)
#   falas/LNN.json     opcional: palavras do Scribe [{"w","ini","fim"}] relativas a fala; sem ele, divide por letras
#   sfx/<nome>.mp3, trilha.mp3
#   plano.json         pausas, planos e deixas dos efeitos (ver ep02)
# Texto das falas: episodios/epNN/texto/roteiro.md (tabela | Lxx | plano | tag | narracao | ...).
# Uso: python ferramentas/audio/montar_audio.py ep02
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EP = os.path.join(RAIZ, "episodios", sys.argv[1])
FONTE, FINAL = os.path.join(EP, "audio", "fonte"), os.path.join(EP, "audio", "final")
FMT = "aformat=sample_fmts=fltp:channel_layouts=stereo:sample_rates=48000"


def duracao(arq):
    r = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            arq,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(r.stdout)


def falas_do_roteiro():
    out = []
    for l in open(os.path.join(EP, "texto", "roteiro.md"), encoding="utf-8"):
        if re.match(r"\|\s*L\d", l):
            c = [x.strip() for x in l.split("|")]
            out.append({"id": c[1], "texto": c[4]})
    return out


def main():
    plano = json.load(open(os.path.join(FONTE, "plano.json"), encoding="utf-8"))
    pausa, depois = plano.get("pausa", 0.9), plano.get("pausa_depois", {})
    seq, t = [], plano.get("inicio", 0.8)
    for f in falas_do_roteiro():
        arq = os.path.join(FONTE, "falas", f["id"] + ".mp3")
        if not os.path.exists(arq):
            sys.exit(f"falta {arq}")
        d = duracao(arq)
        seq.append(
            {**f, "arq": arq, "dur": d, "inicio": round(t, 3), "fim": round(t + d, 3)}
        )
        t += d + depois.get(f["id"], pausa)
    total = round(seq[-1]["fim"] + plano.get("fim_extra", 7.0), 3)
    F = {f["id"]: f for f in seq}
    os.makedirs(FINAL, exist_ok=True)
    json.dump(
        {
            "duracao_total": total,
            "falas": [{k: f[k] for k in ("id", "inicio", "fim", "texto")} for f in seq],
        },
        open(os.path.join(FINAL, "tempos.json"), "w", encoding="utf-8"),
        ensure_ascii=False,
        indent=1,
    )

    # palavras: do Scribe quando existe (o texto vem do roteiro, o tempo do Scribe); senao, por numero de letras
    pal = []
    for f in seq:
        ws, js = f["texto"].split(), os.path.join(FONTE, "falas", f["id"] + ".json")
        sc = json.load(open(js, encoding="utf-8")) if os.path.exists(js) else None
        if sc and len(sc) == len(ws):
            for w, s in zip(ws, sc):
                pal.append(
                    {
                        "w": w,
                        "ini": round(f["inicio"] + s["ini"], 3),
                        "fim": round(f["inicio"] + s["fim"], 3),
                        "linha": f["id"],
                    }
                )
            continue
        if sc:
            print(
                f"aviso {f['id']}: Scribe deu {len(sc)} palavras, roteiro tem {len(ws)}; usei divisao por letras"
            )
        tot, acc = sum(len(w) + 1 for w in ws), 0
        for w in ws:
            a = f["inicio"] + f["dur"] * acc / tot
            acc += len(w) + 1
            pal.append(
                {
                    "w": w,
                    "ini": round(a, 3),
                    "fim": round(f["inicio"] + f["dur"] * acc / tot, 3),
                    "linha": f["id"],
                }
            )
    json.dump(
        pal,
        open(os.path.join(FINAL, "palavras.json"), "w", encoding="utf-8"),
        ensure_ascii=False,
        indent=1,
    )

    planos = plano["planos"]
    nomes = list(planos)
    cortes = {
        b: (F[planos[a][-1]]["fim"] + F[planos[b][0]]["inicio"]) / 2
        for a, b in zip(nomes, nomes[1:])
    }
    cortes[nomes[0]] = 0.0

    def ponto(
        ref,
    ):  # "L04" inicio da fala, "L04.fim", "P3" corte, "fim" fim da ultima fala, numero = segundos
        if isinstance(ref, (int, float)):
            return float(ref)
        if ref == "fim":
            return seq[-1]["fim"]
        if ref.endswith(".fim"):
            return F[ref[:-4]]["fim"]
        return cortes[ref] if ref in cortes else F[ref]["inicio"]

    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    fg, pecas, cursor, k = [], [], 0.0, 0
    for j, f in enumerate(
        seq
    ):  # voz = silencio real + fala (concat). Nunca adelay+amix na voz (ver CANAL.md)
        fg.append(f"aevalsrc=0|0:s=48000:d={f['inicio'] - cursor:.4f},{FMT}[g{j}]")
        cmd += ["-i", f["arq"]]
        fg.append(
            f"[{k}:a]loudnorm=I=-16:TP=-2,aresample=48000,atrim=0:{f['dur']:.4f},asetpts=PTS-STARTPTS,{FMT}[f{j}]"
        )
        k += 1
        pecas += [f"[g{j}]", f"[f{j}]"]
        cursor = f["inicio"] + f["dur"]
    fg.append(
        "".join(pecas)
        + f"concat=n={len(pecas)}:v=0:a=1,apad=whole_dur={total},atrim=0:{total}[voz]"
    )

    efeitos = []
    for e in plano["sfx"]:  # {"nome", "em", "desloca", "lufs", "ate", "fade"}
        ini = ponto(e["em"]) + e.get("desloca", 0)
        dmax = ponto(e["ate"]) - ini if e.get("ate") is not None else None
        fade = e.get("fade", 0)
        cmd += ["-i", os.path.join(FONTE, "sfx", e["nome"] + ".mp3")]
        corte = f"atrim=0:{dmax:.3f}," if dmax else ""
        fo = (
            f"afade=t=out:st={max(dmax - fade, 0):.3f}:d={fade},"
            if (dmax and fade)
            else ""
        )
        ms = max(int(ini * 1000), 0)
        fg.append(
            f"[{k}:a]aformat=channel_layouts=stereo:sample_rates=48000,{corte}{fo}loudnorm=I={e.get('lufs', -24)}:TP=-3,adelay={ms}|{ms}[e{k}]"
        )
        efeitos.append(f"[e{k}]")
        k += 1
    for p in nomes[1:]:  # whoosh em toda troca de plano
        if os.path.exists(os.path.join(FONTE, "sfx", "whoosh_corte.mp3")):
            ms = int((cortes[p] - 0.3) * 1000)
            cmd += ["-i", os.path.join(FONTE, "sfx", "whoosh_corte.mp3")]
            fg.append(
                f"[{k}:a]aformat=channel_layouts=stereo:sample_rates=48000,loudnorm=I=-27:TP=-3,adelay={ms}|{ms}[e{k}]"
            )
            efeitos.append(f"[e{k}]")
            k += 1
    fg.append(
        "".join(efeitos)
        + f"amix=inputs={len(efeitos)}:normalize=0,apad=whole_dur={total},atrim=0:{total}[sfx]"
    )

    trilha = os.path.join(FONTE, "trilha.mp3")
    cmd += ["-i", trilha]
    fator = min(
        max(duracao(trilha) / (total + 0.3), 0.5), 2.0
    )  # estica a trilha sem mudar o tom
    fg.append(
        f"[{k}:a]aformat=channel_layouts=stereo:sample_rates=48000,atempo={fator:.4f},loudnorm=I=-27:TP=-3,"
        f"afade=t=in:d=1,afade=t=out:st={total - 3:.3f}:d=3,"
        # trilha_volume: [[ini, fim, volume]] corta/abaixa a trilha num trecho (ex. silencio de tensao)
        + "".join(f"volume=enable='between(t,{a},{b})':volume={vv}," for a, b, vv in plano.get("trilha_volume", []))
        + f"apad=whole_dur={total},atrim=0:{total}[mus]"
    )
    fg.append("[voz]asplit=3[voz1][voz2][voz3]")
    fg.append(
        "[mus][voz1]sidechaincompress=threshold=0.05:ratio=4:attack=50:release=400[musd]"
    )
    fg.append(
        "[voz2][sfx][musd]amix=inputs=3:normalize=0,alimiter=limit=0.75:level=disabled[mix]"
    )
    cmd += [
        "-filter_complex",
        ";".join(fg),
        "-map",
        "[mix]",
        "-ar",
        "48000",
        os.path.join(FINAL, "mix.wav"),
        "-map",
        "[voz3]",
        "-ar",
        "48000",
        os.path.join(FINAL, "voz.wav"),
    ]
    subprocess.run(cmd, check=True)
    print(
        "total",
        total,
        "| fator trilha",
        round(fator, 3),
        "| cortes",
        {p: round(v, 2) for p, v in cortes.items()},
    )


if __name__ == "__main__":
    main()

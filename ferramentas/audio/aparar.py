# uso: python ferramentas/audio/aparar.py epNN -> corta silencio final (>=0.6 s) das falas, deixando 0.3 s; ajusta o .json
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(RAIZ, "episodios", sys.argv[1], "audio", "fonte", "falas")


def dur(a):
    return float(
        subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "csv=p=0",
                a,
            ],
            capture_output=True,
            text=True,
        ).stdout
    )


for f in sorted(os.listdir(D)):
    if not f.endswith(".mp3"):
        continue
    a = os.path.join(D, f)
    d = dur(a)
    r = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            a,
            "-af",
            "silencedetect=n=-35dB:d=0.4",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    ).stderr
    st = re.findall(r"silence_start: ([\d.]+)", r)
    du = re.findall(r"silence_duration: ([\d.]+)", r)
    if not st or len(st) != len(du):
        print(f, "sem corte")
        continue
    s, l = float(st[-1]), float(du[-1])
    if abs(s + l - d) > 0.06 or l < 0.6:
        print(f, "sem corte")
        continue
    novo = round(s + 0.3, 2)
    tmp = a + ".tmp.mp3"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            a,
            "-t",
            str(novo),
            "-c",
            "copy",
            tmp,
        ],
        check=True,
    )
    os.replace(tmp, a)
    j = os.path.join(D, f[:-4] + ".json")
    p = json.load(open(j, encoding="utf-8"))
    nd = dur(a)
    for w in p:
        w["fim"] = round(min(w["fim"], nd), 3)
        w["ini"] = round(min(w["ini"], nd), 3)
    json.dump(p, open(j, "w", encoding="utf-8"), ensure_ascii=False)
    print(f, round(d, 2), "->", round(nd, 2))

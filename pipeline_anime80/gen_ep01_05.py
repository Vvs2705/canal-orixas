# Gera ep01.py a ep05.py (anime80) sem decupagem_anime80.md: planos montados a partir do roteiro
# e das imagens novas da fila docs/fila_ep01_05.json. Mesmo formato dos epNN.py do gen_ep.py.
# uso: python gen_ep01_05.py [1 2 3 4 5]
import os
import sys

A = "episodios/ep{:02d}/anime80/arte/cenarios/{}"
G = (255, 210, 72)

# cada plano: (falas, imagem, (c0, c1, z0, z1), efeitos, legenda dourada)
EPS = {
    1: dict(
        titulo="A Criação, Parte 1: A criação do mundo",
        TITLE=[("PARTE 1", 50, "g"), ("A CRIAÇÃO", 66, "w"), ("DO MUNDO", 66, "w")],
        END=[
            ("NA PARTE 2", 50, "g"),
            ("O VINHO", 66, "w"),
            ("DE PALMA", 66, "w"),
            ("SIGA O CANAL", 44, "g"),
        ],
        planos=[
            (
                ["L01", "L02", "L03"],
                A.format(54, "B1_mar_amanhecer.png"),
                ((0.5, 0.35), (0.5, 0.55), 1.15, 1.0),
                ["particles"],
                None,
            ),
            (
                ["L03B"],
                A.format(1, "N2_griot_nova.png"),
                ((0.42, 0.62), (0.4, 0.6), 1.18, 1.25),
                ["particles"],
                None,
            ),
            (
                ["L04", "L05"],
                A.format(9, "B1_vazio_dourado.png"),
                ((0.5, 0.6), (0.52, 0.32), 1.0, 1.4),
                ["god_rays"],
                "OLODUMARÊ",
            ),
            (
                ["L06"],
                A.format(1, "N4_recebendo.png"),
                ((0.45, 0.5), (0.45, 0.45), 1.0, 1.12),
                ["glow"],
                "OBATALÁ",
            ),
            (
                ["L07"],
                A.format(1, "N5_recebendo_mao.png"),
                ((0.45, 0.48), (0.45, 0.42), 1.0, 1.12),
                ["glints"],
                None,
            ),
            (
                ["L08"],
                A.format(3, "B5_caminhada.png"),
                ((0.35, 0.45), (0.45, 0.43), 1.0, 1.05),
                ["particles"],
                None,
            ),
            (
                ["L09"],
                A.format(1, "N7_olhar_mar.png"),
                ((0.45, 0.45), (0.45, 0.55), 1.12, 1.0),
                ["particles"],
                None,
            ),
            (
                ["L10"],
                A.format(1, "N8_festa_orum.png"),
                ((0.35, 0.5), (0.5, 0.48), 1.15, 1.15),
                ["particles"],
                None,
            ),
            (
                ["L11"],
                A.format(1, "N9_tentado.png"),
                ((0.4, 0.3), (0.4, 0.3), 1.0, 1.08),
                ["glow"],
                None,
            ),
        ],
        cel=A.format(1, "C_obatala_andando.png"),
    ),
    2: dict(
        titulo="A Criação, Parte 2: O vinho de palma",
        TITLE=[("PARTE 2", 50, "g"), ("O VINHO", 66, "w"), ("DE PALMA", 66, "w")],
        END=[
            ("NA PARTE 3", 50, "g"),
            ("A DISPUTA ENTRE", 66, "w"),
            ("OBATALÁ E", 66, "w"),
            ("ODUDUWA", 66, "w"),
            ("SIGA O CANAL", 44, "g"),
        ],
        planos=[
            (
                ["L01", "L02"],
                A.format(2, "N1_festa_obatala.png"),
                ((0.42, 0.5), (0.45, 0.45), 1.0, 1.15),
                ["particles"],
                None,
            ),
            (
                ["L03", "L04"],
                A.format(2, "N2_obatala_dorme.png"),
                ((0.45, 0.5), (0.42, 0.45), 1.0, 1.15),
                ["particles"],
                None,
            ),
            (
                ["L05", "L06"],
                A.format(2, "N3_oduduwa_concha.png"),
                ((0.45, 0.55), (0.45, 0.42), 1.0, 1.15),
                ["glints"],
                "ODUDUWA",
            ),
            (
                ["L07"],
                A.format(2, "N4_descida_corrente.png"),
                ((0.5, 0.3), (0.5, 0.6), 1.15, 1.15),
                ["god_rays"],
                None,
            ),
            (
                ["L08"],
                A.format(54, "B2_ondas_largas.png"),
                ((0.45, 0.5), (0.55, 0.5), 1.1, 1.2),
                ["particles"],
                None,
            ),
            (
                ["L09", "L10"],
                A.format(2, "N6_terra_cai.png"),
                ((0.45, 0.5), (0.45, 0.45), 1.0, 1.12),
                ["particles"],
                None,
            ),
            (
                ["L11", "L12"],
                A.format(2, "N7_galinha_cisca.png"),
                ((0.5, 0.5), (0.5, 0.45), 1.12, 1.0),
                ["glints"],
                "IFÉ",
            ),
            (
                ["L13"],
                A.format(2, "N9_obatala_dorme_close.png"),
                ((0.5, 0.3), (0.5, 0.3), 1.0, 1.06),
                ["particles"],
                None,
            ),
        ],
    ),
    3: dict(
        titulo="Origens: Obatalá, o rei do pano branco",
        TITLE=[
            ("ORIGENS", 50, "g"),
            ("OBATALÁ,", 66, "w"),
            ("O REI DO", 66, "w"),
            ("PANO BRANCO", 66, "w"),
        ],
        END=[
            ("A SAGA DA CRIAÇÃO CONTINUA NA PARTE 3", 50, "g"),
            ("A DISPUTA ENTRE", 66, "w"),
            ("OBATALÁ E", 66, "w"),
            ("ODUDUWA", 66, "w"),
            ("SIGA O CANAL", 44, "g"),
        ],
        planos=[
            (
                ["L01", "L02"],
                A.format(3, "B1_obatala_orum.png"),
                ((0.45, 0.5), (0.42, 0.45), 1.0, 1.12),
                ["god_rays"],
                "OBATALÁ",
            ),
            (
                ["L03", "L04"],
                A.format(3, "B2_rosto.png"),
                ((0.4, 0.45), (0.4, 0.38), 1.25, 1.3),
                ["particles"],
                None,
            ),
            (
                ["L05", "L06"],
                A.format(3, "B3_contas.png"),
                ((0.45, 0.6), (0.45, 0.45), 1.0, 1.15),
                ["glints"],
                None,
            ),
            (
                ["L07"],
                A.format(3, "B4_opaxoro.png"),
                ((0.42, 0.65), (0.42, 0.35), 1.1, 1.1),
                ["glints"],
                None,
            ),
            (
                ["L08", "L09"],
                A.format(3, "B5_caminhada.png"),
                ((0.35, 0.5), (0.45, 0.48), 1.1, 1.1),
                ["particles"],
                None,
            ),
            (
                ["L10"],
                A.format(3, "B6_olhar_luz.png"),
                ((0.45, 0.55), (0.45, 0.4), 1.0, 1.15),
                ["god_rays"],
                None,
            ),
            (
                ["L11"],
                A.format(3, "B7_cabaca_vinho.png"),
                ((0.42, 0.5), (0.42, 0.48), 1.0, 1.15),
                ["glints"],
                None,
            ),
            (
                ["L12"],
                A.format(3, "B8_olhar_aguas.png"),
                ((0.45, 0.45), (0.45, 0.4), 1.12, 1.0),
                ["particles"],
                None,
            ),
        ],
    ),
    4: dict(
        titulo="A Criação, Parte 3: A disputa entre Obatalá e Oduduwa",
        TITLE=[
            ("PARTE 3", 50, "g"),
            ("A DISPUTA ENTRE", 66, "w"),
            ("OBATALÁ E", 66, "w"),
            ("ODUDUWA", 66, "w"),
        ],
        END=[
            ("NA PARTE 4", 50, "g"),
            ("OS HUMANOS", 66, "w"),
            ("DE BARRO", 66, "w"),
            ("SIGA O CANAL", 44, "g"),
        ],
        planos=[
            (
                ["L01", "L02"],
                A.format(4, "B1_desperta.png"),
                ((0.45, 0.4), (0.45, 0.6), 1.15, 1.0),
                ["particles"],
                None,
            ),
            (
                ["L03", "L04"],
                A.format(4, "B2_oduduwa_ife.png"),
                ((0.5, 0.3), (0.5, 0.6), 1.1, 1.1),
                ["particles"],
                "ODUDUWA",
            ),
            (
                ["L05", "L06"],
                A.format(4, "B3_obatala_fala.png"),
                ((0.45, 0.48), (0.42, 0.44), 1.0, 1.12),
                ["particles"],
                None,
            ),
            (
                ["L07"],
                A.format(4, "B4_oduduwa_fala.png"),
                ((0.62, 0.45), (0.62, 0.42), 1.3, 1.3),
                ["particles"],
                None,
            ),
            (
                ["L08"],
                A.format(4, "B5_tensao.png"),
                ((0.46, 0.53), (0.48, 0.52), 1.45, 1.55),
                ["sweep"],
                None,
            ),
            (
                ["L09", "L10"],
                A.format(4, "B6_luz.png"),
                ((0.55, 0.55), (0.55, 0.45), 1.1, 1.2),
                ["god_rays"],
                "OLODUMARÊ",
            ),
            (
                ["L11"],
                A.format(4, "B7_trono.png"),
                ((0.45, 0.5), (0.42, 0.45), 1.0, 1.12),
                ["glints"],
                None,
            ),
            (
                ["L12"],
                A.format(4, "B8_maos_abertas.png"),
                ((0.45, 0.58), (0.45, 0.55), 1.15, 1.2),
                ["glow"],
                None,
            ),
            (
                ["L13"],
                A.format(4, "B9_barro_vazio.png"),
                ((0.45, 0.58), (0.45, 0.55), 1.05, 1.12),
                ["particles"],
                None,
            ),
        ],
    ),
    5: dict(
        titulo="Origens: Oduduwa, o fundador de Ifé",
        TITLE=[
            ("ORIGENS", 50, "g"),
            ("ODUDUWA,", 66, "w"),
            ("O FUNDADOR", 66, "w"),
            ("DE IFÉ", 66, "w"),
        ],
        END=[
            ("A SAGA DA CRIAÇÃO CONTINUA NA PARTE 4", 50, "g"),
            ("OS HUMANOS", 66, "w"),
            ("DE BARRO", 66, "w"),
            ("SIGA O CANAL", 44, "g"),
        ],
        planos=[
            (
                ["L01", "L02"],
                A.format(4, "B2_oduduwa_ife.png"),
                ((0.5, 0.7), (0.5, 0.55), 1.1, 1.0),
                ["particles"],
                None,
            ),
            (
                ["L03", "L04"],
                A.format(5, "B2_oduduwa_rei.png"),
                ((0.45, 0.5), (0.42, 0.44), 1.0, 1.12),
                ["particles"],
                "ODUDUWA",
            ),
            (
                ["L05", "L06"],
                A.format(5, "B3_ade.png"),
                ((0.38, 0.42), (0.4, 0.45), 1.35, 1.3),
                ["glints"],
                None,
            ),
            (
                ["L07"],
                A.format(5, "B4_ife_cidade.png"),
                ((0.4, 0.5), (0.55, 0.5), 1.12, 1.12),
                ["particles"],
                "IFÉ",
            ),
            (
                ["L08", "L09"],
                A.format(5, "B5_ife_filhos.png"),
                ((0.5, 0.5), (0.5, 0.45), 1.15, 1.0),
                ["glints"],
                None,
            ),
            (
                ["L10"],
                A.format(5, "B6_dissolve.png"),
                ((0.45, 0.45), (0.45, 0.42), 1.0, 1.12),
                ["particles"],
                None,
            ),
            (
                ["L11"],
                A.format(5, "B7_rios_luz.png"),
                ((0.5, 0.6), (0.5, 0.4), 1.0, 1.0),
                ["glints"],
                None,
            ),
            (
                ["L12"],
                A.format(5, "B8_olhar.png"),
                ((0.45, 0.45), (0.42, 0.42), 1.12, 1.0),
                ["particles"],
                None,
            ),
        ],
    ),
}

FX = {
    "glow": "        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))\n",
    "particles": "        particles(fr, t, {seed}, 24, (0, 0, W, H), rise=30, size=(2, 5))\n",
    "glints": "        glints(fr, t, {seed}, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))\n",
    "god_rays": "        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)\n",
    "sweep": "        sweep(fr, t, CUTS[{i}] + 0.6, 2.0)\n",
}


def gen(ep):
    d = EPS[ep]
    groups = [p[0] for p in d["planos"]]
    o = [
        f"# Ep. {ep}: {d['titulo']}  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)\n",
        "import os, json, math, random\nfrom animelib import *\n\n",
        f"ROOT = os.environ.get('ROOT', '/tmp/art/')\nOUT = os.environ.get('OUT', '/tmp/ep{ep:02d}')\n",
        "TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))\n",
        "F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS\n",
        "TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))\n",
        f"GROUPS = {groups!r}\n",
        "CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]\nFLASH = {}\n",
        f"CARTELA = F['{groups[-1][-1]}']['fim'] + 0.4\n\n",
        f"TITLE = {d['TITLE']!r}\nEND = {d['END']!r}\n\n",
        "def render(t):\n    i, u = shot_of(CUTS, t)\n",
    ]
    for i, (falas, img, cam, fx, nome) in enumerate(d["planos"]):
        (c0, c1, z0, z1) = cam
        o.append(
            f"    {'if' if i == 0 else 'elif'} i == {i}:  # P{i + 1} [{', '.join(falas)}]\n"
        )
        o.append(
            f"        fr = pan(ROOT + '{img}', u, ({c0[0]}, {c0[1]}), ({c1[0]}, {c1[1]}), {z0}, {z1})\n"
        )
        for k in fx:
            if k == "cel":
                o.append(
                    f"        cel(fr, fr, celimg(ROOT + '{d['cel']}'), lerp(260, 470, u), 1640 - abs(math.sin(step12(t) * 3)) * 8, 1150)\n"
                )
            else:
                o.append(FX[k].format(seed=ep * 10 + i, i=i))
        if nome:
            o.append(
                f"        text(fr, '{nome}', 64, 1560, {G}, fadein(t, CUTS[{i}] + 0.6, CUTS[{i}] + 4.2))\n"
            )
    o.append(
        "    title(fr, t, TITLE)\n    endcard(fr, t, CARTELA, TOTAL, END)\n    return fr\n"
    )
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, f"ep{ep:02d}.py"), "w", encoding="utf-8").write("".join(o))
    return len(groups)


if __name__ == "__main__":
    for a in sys.argv[1:] or ["1", "2", "3", "4", "5"]:
        print(a, gen(int(a)))

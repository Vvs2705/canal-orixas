# Ep. 3: Origens: Obatalá, o rei do pano branco  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep03')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OBATALÁ,', 66, 'w'), ('O REI DO', 66, 'w'), ('PANO BRANCO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 3', 50, 'g'), ('A DISPUTA ENTRE', 66, 'w'), ('OBATALÁ E', 66, 'w'), ('ODUDUWA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # P1 [L01, L02]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B1_obatala_orum.png', u, (0.45, 0.5), (0.42, 0.45), 1.0, 1.12)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        text(fr, 'OBATALÁ', 64, 1560, (255, 210, 72), fadein(t, CUTS[0] + 0.6, CUTS[0] + 4.2))
    elif i == 1:  # P2 [L03, L04]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B2_rosto.png', u, (0.4, 0.45), (0.4, 0.38), 1.25, 1.3)
        particles(fr, t, 31, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 2:  # P3 [L05, L06]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B3_contas.png', u, (0.45, 0.6), (0.45, 0.45), 1.0, 1.15)
        glints(fr, t, 32, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # P4 [L07]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B4_opaxoro.png', u, (0.42, 0.65), (0.42, 0.35), 1.1, 1.1)
        glints(fr, t, 33, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # P5 [L08, L09]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B5_caminhada.png', u, (0.35, 0.5), (0.45, 0.48), 1.1, 1.1)
        particles(fr, t, 34, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 5:  # P6 [L10]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B6_olhar_luz.png', u, (0.45, 0.55), (0.45, 0.4), 1.0, 1.15)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # P7 [L11]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B7_cabaca_vinho.png', u, (0.42, 0.5), (0.42, 0.48), 1.0, 1.15)
        glints(fr, t, 36, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # P8 [L12]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B8_olhar_aguas.png', u, (0.45, 0.45), (0.45, 0.4), 1.12, 1.0)
        particles(fr, t, 37, 24, (0, 0, W, H), rise=30, size=(2, 5))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

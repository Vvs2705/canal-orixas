# Ep. 1: A Criação, Parte 1: A criação do mundo  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep01')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02', 'L03'], ['L03B'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10'], ['L11']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L11']['fim'] + 0.4

TITLE = [('PARTE 1', 50, 'g'), ('A CRIAÇÃO', 66, 'w'), ('DO MUNDO', 66, 'w')]
END = [('NA PARTE 2', 50, 'g'), ('O VINHO', 66, 'w'), ('DE PALMA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # P1 [L01, L02, L03]
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B1_mar_amanhecer.png', u, (0.5, 0.35), (0.5, 0.55), 1.15, 1.0)
        particles(fr, t, 10, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # P2 [L03B]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N2_griot_nova.png', u, (0.42, 0.62), (0.4, 0.6), 1.18, 1.25)
        particles(fr, t, 11, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 2:  # P3 [L04, L05]
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B1_vazio_dourado.png', u, (0.5, 0.6), (0.52, 0.32), 1.0, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        text(fr, 'OLODUMARÊ', 64, 1560, (255, 210, 72), fadein(t, CUTS[2] + 0.6, CUTS[2] + 4.2))
    elif i == 3:  # P4 [L06]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N4_recebendo.png', u, (0.45, 0.5), (0.45, 0.45), 1.0, 1.12)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        text(fr, 'OBATALÁ', 64, 1560, (255, 210, 72), fadein(t, CUTS[3] + 0.6, CUTS[3] + 4.2))
    elif i == 4:  # P5 [L07]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N5_recebendo_mao.png', u, (0.45, 0.48), (0.45, 0.42), 1.0, 1.12)
        glints(fr, t, 14, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # P6 [L08]
        fr = pan(ROOT + 'episodios/ep03/anime80/arte/cenarios/B5_caminhada.png', u, (0.35, 0.45), (0.45, 0.43), 1.0, 1.05)
        particles(fr, t, 15, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 6:  # P7 [L09]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N7_olhar_mar.png', u, (0.45, 0.45), (0.45, 0.55), 1.12, 1.0)
        particles(fr, t, 16, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 7:  # P8 [L10]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N8_festa_orum.png', u, (0.35, 0.5), (0.5, 0.48), 1.15, 1.15)
        particles(fr, t, 17, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 8:  # P9 [L11]
        fr = pan(ROOT + 'episodios/ep01/anime80/arte/cenarios/N9_tentado.png', u, (0.4, 0.3), (0.4, 0.3), 1.0, 1.08)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 5: Origens: Oduduwa, o fundador de Ifé  (gerado por gen_ep01_05.py; imagens novas de docs/fila_ep01_05.json)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep05')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('ODUDUWA,', 66, 'w'), ('O FUNDADOR', 66, 'w'), ('DE IFÉ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 4', 50, 'g'), ('OS HUMANOS', 66, 'w'), ('DE BARRO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # P1 [L01, L02]
        fr = pan(ROOT + 'episodios/ep04/anime80/arte/cenarios/B2_oduduwa_ife.png', u, (0.5, 0.7), (0.5, 0.55), 1.1, 1.0)
        particles(fr, t, 50, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # P2 [L03, L04]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B2_oduduwa_rei.png', u, (0.45, 0.5), (0.42, 0.44), 1.0, 1.12)
        particles(fr, t, 51, 24, (0, 0, W, H), rise=30, size=(2, 5))
        text(fr, 'ODUDUWA', 64, 1560, (255, 210, 72), fadein(t, CUTS[1] + 0.6, CUTS[1] + 4.2))
    elif i == 2:  # P3 [L05, L06]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B3_ade.png', u, (0.38, 0.42), (0.4, 0.45), 1.35, 1.3)
        glints(fr, t, 52, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # P4 [L07]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B4_ife_cidade.png', u, (0.4, 0.5), (0.55, 0.5), 1.12, 1.12)
        particles(fr, t, 53, 24, (0, 0, W, H), rise=30, size=(2, 5))
        text(fr, 'IFÉ', 64, 1560, (255, 210, 72), fadein(t, CUTS[3] + 0.6, CUTS[3] + 4.2))
    elif i == 4:  # P5 [L08, L09]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B5_ife_filhos.png', u, (0.5, 0.5), (0.5, 0.45), 1.15, 1.0)
        glints(fr, t, 54, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # P6 [L10]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B6_dissolve.png', u, (0.45, 0.45), (0.45, 0.42), 1.0, 1.12)
        particles(fr, t, 55, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 6:  # P7 [L11]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B7_rios_luz.png', u, (0.5, 0.6), (0.5, 0.4), 1.0, 1.0)
        glints(fr, t, 56, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # P8 [L12]
        fr = pan(ROOT + 'episodios/ep05/anime80/arte/cenarios/B8_olhar.png', u, (0.45, 0.45), (0.42, 0.42), 1.12, 1.0)
        particles(fr, t, 57, 24, (0, 0, W, H), rise=30, size=(2, 5))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 12: A Criação, Parte 7: O dia em que o céu se afastou da terra  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep12')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02', 'L03'], ['L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 7', 50, 'g'), ('O DIA EM QUE', 66, 'w'), ('O CÉU SE AFASTOU', 66, 'w'), ('DA TERRA', 66, 'w')]
END = [('NA PARTE 8', 50, 'g'), ('XANGÔ,', 66, 'w'), ('O REI DE OYÓ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Céu ao alcance da mão   [L01, L02, L03] · ~0,0 a 19,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B1_orum_perto.png', u, (0.35, 0.5), (0.55, 0.52), 1.0, 1.5)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 120, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A mão que toca o céu   [L04] · ~21,6 a 26,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B2_mao_toca_ceu.png', u, (0.4, 0.7), (0.45, 0.5), 1.1, 1.25)
        glints(fr, t, 121, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Pedaços de céu para comer   [L05, L06] · ~26,7 a 38,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B3_colhendo_ceu.png', u, (0.3, 0.55), (0.42, 0.57), 1.2, 1.2)
        glints(fr, t, 122, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A mulher e a mancha de barro   [L07] · ~39,2 a 45,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B4_mulher_barro.png', u, (0.45, 0.58), (0.45, 0.5), 1.1, 1.25)
        particles(fr, t, 123, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O resto no chão   [L08] · ~46,0 a 51,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B5_pedacos_chao.png', u, (0.5, 0.68), (0.5, 0.46), 1.1, 1.25)
        particles(fr, t, 124, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Olodumarê viu tudo   [L09] · ~52,0 a 56,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B1_vazio_dourado.png', u, (0.5, 0.78), (0.5, 0.3), 1.0, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 125, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # O céu sobe   [L10, L11] · ~56,7 a 70,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B6_ceu_sobe.png', u, (0.5, 0.78), (0.5, 0.28), 1.2, 1.0)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A estrada para Oyó   [L12] · ~71,9 a 78,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep12/anime80/arte/cenarios/B7_estrada_oyo.png', u, (0.45, 0.5), (0.5, 0.5), 1.5, 1.0)
        particles(fr, t, 127, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

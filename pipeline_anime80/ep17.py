# Ep. 17: Origens: Oyá, a mulher búfalo  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep17')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01'], ['L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('A MULHER BÚFALO', 66, 'w'), ('(OYÁ)', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 10', 50, 'g'), ('A RIVALIDADE', 66, 'w'), ('ENTRE OGUM', 66, 'w'), ('E XANGÔ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O búfalo na beira da mata   [L01] · ~0,0 a 5,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B1_bufalo_capim.png', u, (0.45, 0.32), (0.42, 0.55), 1.6, 1.25)
        particles(fr, t, 170, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A mulher sai da pele   [L02] · ~5,6 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B2_oya_surge.png', u, (0.45, 0.72), (0.45, 0.42), 1.05, 1.25)
        glints(fr, t, 171, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O caçador no capim   [L03, L04] · ~14,3 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B3_ogum_capim.png', u, (0.3, 0.55), (0.32, 0.5), 1.0, 1.25)
        glints(fr, t, 172, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A pele escondida   [L05, L06] · ~27,6 a 39,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B4_pele_escondida.png', u, (0.3, 0.6), (0.5, 0.45), 1.3, 1.0)
        glints(fr, t, 173, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Nove filhos   [L07, L08] · ~40,0 a 52,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B5_nove_filhos.png', u, (0.45, 0.5), (0.4, 0.45), 1.0, 1.15)
        glints(fr, t, 174, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # O segredo escapa   [L09] · ~52,9 a 57,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B6_crianca_cesto.png', u, (0.35, 0.45), (0.5, 0.55), 1.2, 1.4)
        particles(fr, t, 175, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # Oyá veste a pele e corre   [L10] · ~57,6 a 65,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B7_oya_veste_pele.png', u, (0.3, 0.5), (0.6, 0.48), 1.15, 1.3)
        glints(fr, t, 176, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Vento e rio   [L11] · ~65,8 a 73,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B8_niger_aereo.png', u, (0.4, 0.25), (0.55, 0.7), 1.0, 1.4)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # A mulher e o horizonte   [L12] · ~74,9 a 80,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep17/anime80/arte/cenarios/B9_oya_horizonte.png', u, (0.5, 0.45), (0.5, 0.5), 1.4, 1.0)
        particles(fr, t, 178, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

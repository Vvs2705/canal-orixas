# Ep. 19: Origens: Obá e a coroa de Xangô  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep19')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OBÁ E A COROA', 66, 'w'), ('DE XANGÔ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 11', 50, 'g'), ('O RAIO QUE', 66, 'w'), ('CAIU NO', 66, 'w'), ('PALÁCIO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A rainha valente   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B1_oba_xango_campo.png', u, (0.4, 0.62), (0.5, 0.42), 1.5, 1.2)
        glints(fr, t, 190, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # A rainha de Oyó   [L03, L04] · ~13,8 a 24,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B2_oba_patio_oyo.png', u, (0.35, 0.55), (0.6, 0.5), 1.1, 1.3)
        glints(fr, t, 191, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O conselho de Oxum   [L05, L06] · ~25,0 a 36,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B3_oxum_oba_conselho.png', u, (0.3, 0.45), (0.3, 0.4), 1.2, 1.4)
        glints(fr, t, 192, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A cozinha   [L07] · ~37,0 a 41,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B4_oba_cozinha.png', u, (0.4, 0.55), (0.45, 0.45), 1.05, 1.3)
        glints(fr, t, 193, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # O prato na mesa   [L08] · ~42,1 a 48,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B5_xango_mesa.png', u, (0.35, 0.5), (0.65, 0.45), 1.1, 1.3)
        glints(fr, t, 194, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O pano e a estrada   [L09, L10] · ~48,5 a 61,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B6_oba_pano_estrada.png', u, (0.4, 0.4), (0.4, 0.45), 1.4, 1.25)
        glints(fr, t, 195, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Dois rios   [L11, L12] · ~61,4 a 73,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B7_rios_encontro.png', u, (0.3, 0.25), (0.4, 0.5), 1.0, 1.2)
        glints(fr, t, 196, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A rainha e o horizonte   [L13] · ~74,8 a 80,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep19/anime80/arte/cenarios/B8_oba_margem_horizonte.png', u, (0.5, 0.45), (0.5, 0.5), 1.4, 1.0)
        particles(fr, t, 197, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

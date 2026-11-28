# Ep. 15: Origens: Xangô, o filho do trovão  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep15')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('XANGÔ, O FILHO', 66, 'w'), ('DO TROVÃO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 9', 50, 'g'), ('OYÁ E O FOGO', 66, 'w'), ('DE XANGÔ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O menino e a tempestade   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B1_menino_tempestade.png', u, (0.45, 0.55), (0.45, 0.6), 1.0, 1.35)
        particles(fr, t, 150, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Sangue de reis   [L03, L04] · ~13,8 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B2_orania_ife.png', u, (0.5, 0.62), (0.5, 0.42), 1.1, 1.3)
        glints(fr, t, 151, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A estrada para Tapa   [L05] · ~27,6 a 34,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B3_estrada_tapa.png', u, (0.7, 0.55), (0.3, 0.55), 1.15, 1.3)
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # Força e temperamento   [L06] · ~34,9 a 40,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B4_xango_jovem_forca.png', u, (0.5, 0.5), (0.5, 0.47), 1.0, 1.15)
        glints(fr, t, 153, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # A volta a Oyó   [L07] · ~40,9 a 45,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B5_xango_chega_oyo.png', u, (0.5, 0.5), (0.5, 0.5), 1.3, 1.0)
        particles(fr, t, 154, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # O rei no trono   [L08] · ~46,0 a 49,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B3_xango_trono.png', u, (0.5, 0.6), (0.5, 0.42), 1.0, 1.2)
        glints(fr, t, 155, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # O trovão a cada passo   [L09, L10] · ~49,4 a 60,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B6_trovao_passos.png', u, (0.5, 0.7), (0.5, 0.42), 1.2, 1.3)
        glints(fr, t, 156, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # O oxê, sinal da força   [L11] · ~60,6 a 67,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B5_oxe_close.png', u, (0.62, 0.5), (0.5, 0.42), 1.2, 1.3)
        glints(fr, t, 157, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # O rei e o horizonte   [L12] · ~68,8 a 72,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep15/anime80/arte/cenarios/B7_xango_horizonte.png', u, (0.5, 0.45), (0.5, 0.5), 1.4, 1.0)
        glints(fr, t, 158, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

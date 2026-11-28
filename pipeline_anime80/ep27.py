# Ep. 27: Origens: Oxum, a senhora do rio  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep27')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OXUM, A SENHORA', 66, 'w'), ('DO RIO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 15', 50, 'g'), ('OXUM E A REUNIÃO', 66, 'w'), ('DOS ORIXÁS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O rio que também é orixá   [L01, L02] · ~0,0 a 10,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B1_rio_amanhecer.png', u, (0.45, 0.75), (0.5, 0.45), 1.05, 1.4)
        glints(fr, t, 270, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # Bela como o ouro, doce como o mel   [L03, L04] · ~12,5 a 23,8 s (estim
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B2_oxum_pedra.png', u, (0.45, 0.72), (0.42, 0.38), 1.1, 1.5)
        glints(fr, t, 271, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Os viajantes e Larô   [L05, L06] · ~24,1 a 34,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B3_viajantes_laro.png', u, (0.25, 0.55), (0.5, 0.55), 1.25, 1.2)
        glints(fr, t, 272, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # O rio mostra o lugar certo   [L07, L08] · ~35,2 a 47,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B4_margem_caminho.png', u, (0.35, 0.8), (0.6, 0.45), 1.3, 1.1)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # As primeiras casas   [L09, L10] · ~48,1 a 58,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B5_casas_nascem.png', u, (0.35, 0.55), (0.5, 0.5), 1.35, 1.0)
        glints(fr, t, 274, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # A cidade que cuida do rio   [L11, L12] · ~58,4 a 70,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B6_cidade_rio.png', u, (0.45, 0.55), (0.55, 0.7), 1.1, 1.2)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A que ficou de fora   [L13] · ~72,7 a 78,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep27/anime80/arte/cenarios/B7_oxum_horizonte.png', u, (0.42, 0.72), (0.45, 0.32), 1.25, 1.0)
        particles(fr, t, 276, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

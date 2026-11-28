# Ep. 29: Origens: Logunedé, o filho do rio e da mata  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep29')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12', 'L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('LOGUNEDÉ, O FILHO', 66, 'w'), ('DO RIO', 66, 'w'), ('E DA MATA', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 16', 50, 'g'), ('OXUMARÉ,', 66, 'w'), ('O ARCO-ÍRIS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Um pé no rio e outro na mata   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B1_rio_encontra_mata.png', u, (0.3, 0.78), (0.62, 0.4), 1.05, 1.4)
        glints(fr, t, 290, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # O pai e a mãe   [L03, L04] · ~14,7 a 24,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B2_pais_divididos.png', u, (0.25, 0.45), (0.75, 0.43), 1.4, 1.4)
        glints(fr, t, 291, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Os dois e a criança   [L05, L06] · ~24,5 a 35,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B3_beira_agua_trio.png', u, (0.35, 0.5), (0.65, 0.5), 1.2, 1.25)
        glints(fr, t, 292, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # A distância entre o rio e a mata   [L07, L08] · ~36,1 a 46,9 s (estima
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B4_caminho_rio_mata.png', u, (0.25, 0.8), (0.45, 0.6), 1.2, 1.2)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Andar em silêncio e seguir rastros   [L09] · ~47,2 a 52,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B5_rastros_mata.png', u, (0.35, 0.75), (0.5, 0.5), 1.4, 1.1)
        particles(fr, t, 294, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # O rio, o peixe e a luz do sol na água   [L10, L11] · ~53,2 a 64,5 s (e
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B6_logunede_nada.png', u, (0.3, 0.55), (0.65, 0.52), 1.2, 1.35)
        glints(fr, t, 295, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Entre dois mundos   [L12, L13] · ~64,8 a 78,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep29/anime80/arte/cenarios/B7_logunede_horizonte.png', u, (0.5, 0.6), (0.52, 0.56), 1.2, 1.3)
        particles(fr, t, 296, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

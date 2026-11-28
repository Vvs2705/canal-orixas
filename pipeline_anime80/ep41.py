# Ep. 41: Origens: Iroko, a árvore do tempo  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep41')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('IROKO, A', 66, 'w'), ('ÁRVORE', 66, 'w'), ('DO TEMPO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 22', 50, 'g'), ('OS IBEJIS', 66, 'w'), ('E A MORTE', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O vale e a árvore sem idade   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B1_vale_tronco_sobe.png', u, (0.5, 0.82), (0.5, 0.22), 1.25, 1.05)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 410, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A copa que toca as nuvens   [L03, L04] · ~12,4 a 25,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B2_copa_nuvens.png', u, (0.4, 0.7), (0.6, 0.4), 1.2, 1.4)
        glints(fr, t, 411, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 2:  # Os orixás descem entre os galhos   [L05] · ~25,7 a 31,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B3_orum_luz_galhos.png', u, (0.45, 0.8), (0.45, 0.3), 1.1, 1.3)
        glints(fr, t, 412, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # Raízes largas como uma casa   [L06] · ~31,3 a 35,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B4_raizes_casa.png', u, (0.3, 0.75), (0.55, 0.6), 1.05, 1.3)
        particles(fr, t, 413, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O tempo passa em volta   [L07, L08] · ~36,0 a 46,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B5_estacoes_vila.png', u, (0.3, 0.5), (0.6, 0.55), 1.2, 1.3)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # A sombra que anda devagar   [L09, L10] · ~47,1 a 57,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B6_sombra_do_dia.png', u, (0.4, 0.45), (0.55, 0.65), 1.2, 1.3)
        glints(fr, t, 415, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # A madeira forte e os anéis   [L11] · ~58,3 a 63,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B7_casca_aneis.png', u, (0.45, 0.55), (0.4, 0.5), 1.15, 1.5)
        glints(fr, t, 416, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Iroko sozinha ao pôr do sol   [L12] · ~64,3 a 69,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B8_iroko_por_do_sol.png', u, (0.4, 0.55), (0.45, 0.4), 1.4, 1.0)
        glints(fr, t, 417, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 46: A Criação, Parte 24: O desafio de Olokun e o camaleão  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep46')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12', 'L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 24', 50, 'g'), ('O DESAFIO DE', 66, 'w'), ('OLOKUN', 66, 'w'), ('E O CAMALEÃO', 66, 'w')]
END = [('NA PARTE 25', 50, 'g'), ('OS FILHOS DE', 66, 'w'), ('ODUDUWA', 66, 'w'), ('E OS REINOS', 66, 'w'), ('IORUBÁS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A rainha desafia   [L01, L02] · ~0,0 a 13,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B1_olokun_degraus.png', u, (0.45, 0.55), (0.45, 0.4), 1.0, 1.2)
        glints(fr, t, 460, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # A luz não responde   [L03, L04] · ~14,2 a 25,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B2_luz_dourada_desce.png', u, (0.5, 0.15), (0.4, 0.8), 1.0, 1.3)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Um passo de cada vez   [L05] · ~26,2 a 32,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B3_camaleao_desce.png', u, (0.3, 0.62), (0.55, 0.6), 1.2, 1.3)
        glints(fr, t, 462, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # O pano azul   [L06, L07] · ~32,6 a 44,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B4_pano_azul.png', u, (0.35, 0.4), (0.5, 0.42), 1.1, 1.1)
        glints(fr, t, 463, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # O pano dourado   [L08] · ~44,6 a 50,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B5_pano_dourado.png', u, (0.4, 0.5), (0.5, 0.45), 1.1, 1.35)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Dia após dia   [L09] · ~50,6 a 57,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B6_panos_cores.png', u, (0.3, 0.5), (0.45, 0.5), 1.25, 1.25)
        glints(fr, t, 465, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # Sem mais nenhum pano   [L10, L11] · ~57,5 a 68,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep46/anime80/arte/cenarios/B7_olokun_camaleao_frente.png', u, (0.55, 0.62), (0.55, 0.55), 1.15, 1.25)
        glints(fr, t, 466, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # A paz de Olokun, e Ifé cresce   [L12, L13] · ~69,1 a 82,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B3_olokun_palacio.png', u, (0.4, 0.55), (0.5, 0.2), 1.3, 1.0)
        glints(fr, t, 467, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

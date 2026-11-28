# Ep. 45: Origens: Olokun, a senhora do fundo do mar  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep45')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OLOKUN,', 66, 'w'), ('A SENHORA DO', 66, 'w'), ('FUNDO DO MAR', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 24', 50, 'g'), ('O DESAFIO DE', 66, 'w'), ('OLOKUN', 66, 'w'), ('E O CAMALEÃO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # As águas que já existiam   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B2_foz_ceu_vazio.png', u, (0.5, 0.3), (0.5, 0.7), 1.2, 1.2)
        glints(fr, t, 450, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # A câmera mergulha   [L03, L04] · ~12,4 a 24,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B2_mergulho_luz_perola.png', u, (0.5, 0.12), (0.5, 0.85), 1.0, 1.25)
        glints(fr, t, 451, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O palácio onde a luz não chega   [L05] · ~24,4 a 31,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B3_olokun_palacio.png', u, (0.4, 0.7), (0.4, 0.45), 1.1, 1.3)
        glints(fr, t, 452, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A terra aparece lá em cima   [L06] · ~32,2 a 37,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B4_corrente_terra_de_baixo.png', u, (0.5, 0.75), (0.5, 0.35), 1.1, 1.3)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Olokun observa de longe   [L07] · ~37,8 a 43,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B5_olokun_ombro_recuo.png', u, (0.4, 0.4), (0.5, 0.38), 1.0, 1.1)
        glints(fr, t, 454, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 5:  # O que ninguém viu   [L08] · ~43,8 a 49,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B6_tesouros_contas.png', u, (0.3, 0.7), (0.5, 0.5), 1.2, 1.4)
        glints(fr, t, 455, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # Uma senhora, um senhor   [L09, L10] · ~50,2 a 63,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B7_duas_aguas.png', u, (0.45, 0.4), (0.5, 0.38), 1.05, 1.2)
        glints(fr, t, 456, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # A senhora olha o mar   [L11, L12] · ~63,9 a 73,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep45/anime80/arte/cenarios/B8_olokun_horizonte.png', u, (0.45, 0.45), (0.5, 0.4), 1.15, 1.0)
        glints(fr, t, 457, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

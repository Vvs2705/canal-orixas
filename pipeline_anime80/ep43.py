# Ep. 43: Origens: Ibeji, os gêmeos sagrados  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep43')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('IBEJI,', 66, 'w'), ('OS GÊMEOS', 66, 'w'), ('SAGRADOS', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 23', 50, 'g'), ('EXU E O CHAPÉU', 66, 'w'), ('DE DUAS CORES', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Duas luzinhas juntas   [L01, L02] · ~0,0 a 11,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B1_duas_luzes_ceu.png', u, (0.45, 0.3), (0.45, 0.5), 1.3, 1.0)
        glints(fr, t, 430, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 1:  # O rio dourado e a luz do trovão   [L03] · ~12,0 a 20,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B2_rio_e_luz.png', u, (0.3, 0.55), (0.7, 0.55), 1.2, 1.2)
        glints(fr, t, 431, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Dois irmãos lado a lado   [L04] · ~21,1 a 26,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B3_gemeos_lado_a_lado.png', u, (0.45, 0.6), (0.45, 0.52), 1.05, 1.15)
        glints(fr, t, 432, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Taiwo prova o mundo   [L05] · ~27,1 a 32,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B4_taiwo_passo.png', u, (0.42, 0.55), (0.45, 0.5), 1.05, 1.15)
        glints(fr, t, 433, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Kehinde chega e dão as mãos   [L06, L07] · ~33,1 a 43,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B5_kehinde_maos_dadas.png', u, (0.42, 0.55), (0.45, 0.5), 1.25, 1.1)
        glints(fr, t, 434, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # A mesa farta e a risada   [L08, L09] · ~43,8 a 55,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B6_mesa_farta.png', u, (0.35, 0.4), (0.55, 0.42), 1.15, 1.2)
        glints(fr, t, 435, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # Correndo no campo   [L10] · ~56,2 a 61,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B7_criancas_correm.png', u, (0.3, 0.6), (0.6, 0.55), 1.15, 1.3)
        glints(fr, t, 436, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A dupla olha o pôr do sol   [L11, L12] · ~62,2 a 72,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep43/anime80/arte/cenarios/B8_gemeos_horizonte.png', u, (0.4, 0.6), (0.5, 0.35), 1.35, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

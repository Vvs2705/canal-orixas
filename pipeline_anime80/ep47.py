# Ep. 47: Origens: Oraniã, o príncipe fundador de Oyó  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep47')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04', 'L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('ORANIÃ, O', 66, 'w'), ('PRÍNCIPE', 66, 'w'), ('FUNDADOR DE OYÓ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 25', 50, 'g'), ('OS FILHOS DE', 66, 'w'), ('ODUDUWA', 66, 'w'), ('E OS REINOS', 66, 'w'), ('IORUBÁS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Ifé ao amanhecer   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B1_ife_amanhecer_muralha.png', u, (0.5, 0.75), (0.5, 0.35), 1.2, 1.0)
        glints(fr, t, 470, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 1:  # O pai rei e o filho inquieto   [L03, L04, L05] · ~14,7 a 34,5 s (estim
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B2_oduduwa_orania_palacio.png', u, (0.3, 0.5), (0.45, 0.45), 1.1, 1.2)
        glints(fr, t, 471, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A estrada para o norte   [L06, L07] · ~34,9 a 46,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B3_estrada_companheiros.png', u, (0.45, 0.65), (0.55, 0.5), 1.1, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # O camaleão guia   [L08] · ~46,5 a 52,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B4_camaleao_terra.png', u, (0.3, 0.62), (0.6, 0.6), 1.2, 1.3)
        glints(fr, t, 473, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # O animal para   [L09] · ~52,9 a 59,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B5_campos_largos_porsol.png', u, (0.25, 0.7), (0.5, 0.45), 1.4, 1.0)
        glints(fr, t, 474, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Oyó nasce   [L10, L11] · ~59,8 a 72,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B6_oyo_nasce_colina.png', u, (0.25, 0.6), (0.4, 0.62), 1.1, 1.2)
        glints(fr, t, 475, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A luz sobre Oyó   [L12] · ~72,6 a 79,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B6_oyo_nasce_colina.png', u, (0.35, 0.55), (0.45, 0.4), 1.2, 1.0)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
        particles(fr, t, 476, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # O fundador olha a cidade   [L13] · ~81,3 a 84,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep47/anime80/arte/cenarios/B8_orania_costas_oyo.png', u, (0.4, 0.65), (0.5, 0.35), 1.4, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

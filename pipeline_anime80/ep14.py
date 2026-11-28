# Ep. 14: A Criação, Parte 8: Xangô, o rei de Oyó  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep14')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 8', 50, 'g'), ('XANGÔ,', 66, 'w'), ('O REI DE OYÓ', 66, 'w')]
END = [('NA PARTE 9', 50, 'g'), ('OYÁ E O FOGO', 66, 'w'), ('DE XANGÔ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O trovão sobre Oyó   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png', u, (0.5, 0.2), (0.45, 0.7), 1.05, 1.4)
        particles(fr, t, 140, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O alafim no pátio   [L03, L04] · ~14,3 a 28,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B2_xango_patio.png', u, (0.5, 0.62), (0.5, 0.4), 1.1, 1.3)
        glints(fr, t, 141, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O rei sentado   [L05] · ~28,5 a 34,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B3_xango_trono.png', u, (0.35, 0.5), (0.6, 0.5), 1.2, 1.2)
        glints(fr, t, 142, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Duas vozes e um ouvido   [L06, L07] · ~34,5 a 46,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B4_duas_vozes.png', u, (0.3, 0.55), (0.6, 0.5), 1.2, 1.2)
        glints(fr, t, 143, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O oxê de duas lâminas   [L08] · ~46,5 a 52,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B5_oxe_close.png', u, (0.4, 0.55), (0.6, 0.45), 1.1, 1.4)
        glints(fr, t, 144, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O som do trovão, a luz do raio   [L09] · ~52,5 a 59,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B6_xango_raios.png', u, (0.5, 0.65), (0.5, 0.4), 1.1, 1.3)
        glints(fr, t, 145, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # Oyó ao entardecer   [L10, L11] · ~59,3 a 69,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B7_oyo_entardecer.png', u, (0.5, 0.75), (0.5, 0.4), 1.3, 1.1)
        glints(fr, t, 146, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # A senhora do vento   [L12] · ~71,0 a 78,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B8_oya_colina.png', u, (0.45, 0.55), (0.4, 0.38), 1.0, 1.5)
        glints(fr, t, 147, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

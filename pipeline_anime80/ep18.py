# Ep. 18: A Criação, Parte 10: A rivalidade entre Ogum e Xangô  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep18')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 10', 50, 'g'), ('A RIVALIDADE', 66, 'w'), ('ENTRE OGUM', 66, 'w'), ('E XANGÔ', 66, 'w')]
END = [('NA PARTE 11', 50, 'g'), ('O RAIO QUE', 66, 'w'), ('CAIU NO', 66, 'w'), ('PALÁCIO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Ferro contra raio   [L01, L02] · ~0,0 a 10,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B1_forja_acesa.png', u, (0.5, 0.5), (0.42, 0.52), 1.0, 1.5)
        particles(fr, t, 180, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A casa junto da forja   [L03] · ~12,1 a 17,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B1_oya_ogum_forja.png', u, (0.5, 0.5), (0.45, 0.45), 1.0, 1.2)
        glints(fr, t, 181, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O ferro abre caminhos   [L04] · ~17,7 a 22,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep10/anime80/arte/cenarios/B7_ogum_avanca.png', u, (0.5, 0.5), (0.5, 0.5), 1.3, 1.0)
        glints(fr, t, 182, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # Xangô chega   [L05] · ~22,4 a 26,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B2_xango_chega.png', u, (0.45, 0.65), (0.45, 0.42), 1.05, 1.3)
        glints(fr, t, 183, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Oyá segue para Oyó   [L06] · ~27,1 a 32,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B3_oya_estrada.png', u, (0.35, 0.5), (0.6, 0.5), 1.15, 1.15)
        glints(fr, t, 184, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Ogum segue o rastro   [L07] · ~32,6 a 38,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B4_ogum_segue_rastro.png', u, (0.45, 0.6), (0.48, 0.48), 1.0, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 185, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # Frente a frente   [L08, L09] · ~38,6 a 53,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B5_campo_frente_a_frente.png', u, (0.5, 0.5), (0.3, 0.48), 1.0, 1.25)
        glints(fr, t, 186, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O vento de Oyá entre eles   [L10, L11] · ~53,7 a 64,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B6_vento_entre_eles.png', u, (0.4, 0.5), (0.4, 0.45), 1.0, 1.3)
        glints(fr, t, 187, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    elif i == 8:  # O rei e o trono   [L12] · ~65,3 a 71,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B7_xango_oya_trono.png', u, (0.35, 0.5), (0.55, 0.45), 1.1, 1.3)
        glints(fr, t, 188, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[8] + 0.6, 2.0)
    elif i == 9:  # O céu vai cair   [L13] · ~73,1 a 79,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep18/anime80/arte/cenarios/B8_ceu_sobre_oyo.png', u, (0.5, 0.7), (0.45, 0.25), 1.0, 1.45)
        particles(fr, t, 189, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

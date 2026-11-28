# Ep. 16: A Criação, Parte 9: Oyá e o fogo de Xangô  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep16')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 9', 50, 'g'), ('OYÁ E O FOGO', 66, 'w'), ('DE XANGÔ', 66, 'w')]
END = [('NA PARTE 10', 50, 'g'), ('A RIVALIDADE', 66, 'w'), ('ENTRE OGUM', 66, 'w'), ('E XANGÔ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O fogo na boca da mulher   [L01, L02] · ~0,0 a 13,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B1_oya_sopro_fogo.png', u, (0.42, 0.2), (0.45, 0.5), 1.5, 1.0)
        glints(fr, t, 160, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # O jarro guardado   [L03, L04] · ~15,6 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B2_xango_jarro.png', u, (0.3, 0.5), (0.55, 0.45), 1.2, 1.25)
        glints(fr, t, 161, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A senhora do vento   [L05, L06] · ~27,6 a 37,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B3_oya_campo.png', u, (0.45, 0.65), (0.45, 0.42), 1.05, 1.3)
        glints(fr, t, 162, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A curiosidade   [L07] · ~37,8 a 43,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B4_oya_jarro.png', u, (0.35, 0.5), (0.45, 0.58), 1.0, 1.4)
        particles(fr, t, 163, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O vento gira, as chamas saem   [L08] · ~43,4 a 49,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B5_oya_vento_chamas.png', u, (0.3, 0.5), (0.62, 0.45), 1.2, 1.3)
        particles(fr, t, 164, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Raios sobre Oyó   [L09] · ~50,3 a 55,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png', u, (0.45, 0.75), (0.5, 0.2), 1.4, 1.05)
        glints(fr, t, 165, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # O rei volta e entende   [L10, L11] · ~55,9 a 68,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B6_xango_porta.png', u, (0.45, 0.42), (0.42, 0.36), 1.15, 1.35)
        glints(fr, t, 166, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Ogum na forja   [L12] · ~70,1 a 76,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep16/anime80/arte/cenarios/B7_ogum_forja_costas.png', u, (0.45, 0.5), (0.42, 0.48), 1.0, 1.4)
        particles(fr, t, 167, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

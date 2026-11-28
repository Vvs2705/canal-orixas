# Ep. 20: A Criação, Parte 11: O raio que caiu no palácio  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep20')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 11', 50, 'g'), ('O RAIO QUE', 66, 'w'), ('CAIU NO', 66, 'w'), ('PALÁCIO', 66, 'w')]
END = [('NA PARTE 12', 50, 'g'), ('OBÁ KOSSÔ,', 66, 'w'), ('O REI QUE', 66, 'w'), ('NÃO MORREU', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O céu que gira   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B1_nuvens_giram.png', u, (0.5, 0.75), (0.45, 0.3), 1.0, 1.5)
        particles(fr, t, 200, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O rei de Oyó   [L03, L04] · ~14,3 a 28,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B2_xango_patio.png', u, (0.5, 0.62), (0.45, 0.4), 1.1, 1.3)
        glints(fr, t, 201, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A colina   [L05, L06] · ~28,9 a 37,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B2_xango_colina.png', u, (0.45, 0.55), (0.42, 0.38), 1.0, 1.35)
        glints(fr, t, 202, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # O raio desce   [L07, L08] · ~38,3 a 47,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B3_raio_desce.png', u, (0.56, 0.4), (0.56, 0.45), 1.15, 1.3)
        particles(fr, t, 203, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O fogo no telhado   [L09] · ~47,7 a 52,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B4_palacio_fogo.png', u, (0.45, 0.55), (0.45, 0.5), 1.4, 1.0)
        glints(fr, t, 204, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Cinza e silêncio   [L10, L11] · ~53,2 a 61,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B5_xango_ruinas.png', u, (0.4, 0.55), (0.42, 0.45), 1.0, 1.25)
        glints(fr, t, 205, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # O trovão que traz luto   [L12] · ~61,8 a 66,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B6_xango_rosto_luto.png', u, (0.42, 0.42), (0.4, 0.4), 1.0, 1.15)
        glints(fr, t, 206, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # O mistério do amanhecer   [L13] · ~68,3 a 75,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep20/anime80/arte/cenarios/B7_ruinas_amanhecer.png', u, (0.45, 0.7), (0.5, 0.22), 1.0, 1.4)
        particles(fr, t, 207, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

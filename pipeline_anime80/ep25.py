# Ep. 25: Origens: Iemanjá e o rio que fugiu para o mar  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep25')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12', 'L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('IEMANJÁ E O RIO', 66, 'w'), ('QUE FUGIU', 66, 'w'), ('PARA O MAR', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 14', 50, 'g'), ('OXUM E O MEL', 66, 'w'), ('QUE TROUXE', 66, 'w'), ('OGUM DE VOLTA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O pote que se quebrou   [L01, L02] · ~0,0 a 11,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B1_pote_quebrado.png', u, (0.42, 0.78), (0.45, 0.42), 1.25, 1.0)
        glints(fr, t, 250, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # A janela de Abeokutá   [L03, L04] · ~13,4 a 25,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B2_abeokuta_janela.png', u, (0.42, 0.33), (0.44, 0.31), 1.45, 1.6)
        glints(fr, t, 251, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A partida   [L05, L06] · ~25,4 a 37,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B3_estrada_corrida.png', u, (0.3, 0.55), (0.6, 0.45), 1.25, 1.05)
        glints(fr, t, 252, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # O tropeço   [L07, L08] · ~37,8 a 46,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B4_tropeco_pote.png', u, (0.4, 0.6), (0.5, 0.55), 1.1, 1.25)
        glints(fr, t, 253, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # O rio nasce   [L09] · ~46,8 a 52,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B5_rio_nasce.png', u, (0.4, 0.85), (0.6, 0.25), 1.3, 1.0)
        particles(fr, t, 254, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # O marido que ficou para trás   [L10] · ~52,8 a 58,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B6_morro_marido.png', u, (0.65, 0.6), (0.3, 0.5), 1.1, 1.25)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # O rio Ogum   [L11] · ~59,2 a 65,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B7_rio_largo.png', u, (0.5, 0.78), (0.5, 0.25), 1.2, 1.05)
        glints(fr, t, 256, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # O azul infinito   [L12, L13] · ~66,1 a 75,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep25/anime80/arte/cenarios/B8_iemanja_mar.png', u, (0.4, 0.52), (0.47, 0.48), 1.4, 1.0)
        glints(fr, t, 257, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 51: Origens: Aganju, o vulcão de Oyó  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep51')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('AGANJU,', 66, 'w'), ('O VULCÃO', 66, 'w'), ('DE OYÓ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 27', 50, 'g'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O fogo que nunca dorme   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png', u, (0.5, 0.3), (0.5, 0.72), 1.15, 1.3)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 510, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 510, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # Três tronos   [L03, L04] · ~13,5 a 24,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B2_tres_tronos.png', u, (0.28, 0.5), (0.72, 0.52), 1.15, 1.25)
        glints(fr, t, 511, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O passo que a terra obedece   [L05, L06] · ~25,1 a 37,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B3_aganju_passo.png', u, (0.45, 0.5), (0.45, 0.4), 1.0, 1.1)
        particles(fr, t, 512, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 512, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # O fogo dentro da terra   [L07] · ~37,5 a 43,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B4_aganju_vulcao.png', u, (0.35, 0.5), (0.5, 0.48), 1.1, 1.15)
        glints(fr, t, 513, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # A lava e o chão que brilha   [L08] · ~43,5 a 49,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B5_lava_chao_rachando.png', u, (0.45, 0.7), (0.5, 0.4), 1.1, 1.4)
        particles(fr, t, 514, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O fogo que cai e o fogo que sobe   [L09, L10] · ~49,5 a 64,6 s (estima
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B6_raio_e_lava.png', u, (0.5, 0.5), (0.5, 0.56), 1.0, 1.2)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Raio e lava juntos   [L11, L12] · ~65,0 a 77,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B7_duas_luzes_centro.png', u, (0.42, 0.55), (0.5, 0.5), 1.5, 1.0)
        particles(fr, t, 516, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # A brasa no cume   [L13] · ~78,5 a 82,0 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep51/anime80/arte/cenarios/B8_montanha_amanhecer.png', u, (0.42, 0.75), (0.46, 0.38), 1.0, 1.25)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

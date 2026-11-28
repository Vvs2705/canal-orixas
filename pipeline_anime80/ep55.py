# Ep. 55: Nações, Parte 4: Tempo, o senhor das árvores  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep55')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('NAÇÕES · PARTE 4', 50, 'g'), ('TEMPO,', 66, 'w'), ('O SENHOR', 66, 'w'), ('DAS ÁRVORES', 66, 'w')]
END = [('A SAGA CONTINUA', 50, 'g'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Um dia curto demais   [L01, L02] · ~0,8 a 10,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B1_savana_amanhecer.png', u, (0.5, 0.55), (0.5, 0.55), 1.0, 1.06)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 550, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # Tempo, o inquice   [L03, L04] · ~11,1 a 24,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B2_gameleira_vento.png', u, (0.3, 0.6), (0.55, 0.45), 1.1, 1.35)
        particles(fr, t, 551, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 551, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # O feixe de Nzambi   [L05, L06] · ~25,4 a 37,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B3_turbilhao_feixe.png', u, (0.38, 0.82), (0.45, 0.3), 1.1, 1.35)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 552, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 3:  # A luz envolve a árvore   [L07, L08] · ~38,3 a 47,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B2_gameleira_vento.png', u, (0.3, 0.5), (0.35, 0.42), 1.4, 1.2)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 553, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 4:  # Calor, frio, seca e tempestade   [L09] · ~49,2 a 55,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B5_copa_estacoes.png', u, (0.3, 0.5), (0.6, 0.48), 1.2, 1.3)
        particles(fr, t, 554, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 5:  # Quitembu, a ventania   [L10] · ~55,6 a 60,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B6_ventania_espiral.png', u, (0.3, 0.6), (0.65, 0.38), 1.2, 1.35)
        particles(fr, t, 555, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 555, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # As raízes fundas   [L11, L12] · ~62,2 a 73,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep55/anime80/arte/cenarios/B7_raizes_tronco.png', u, (0.35, 0.75), (0.4, 0.45), 1.15, 1.35)
        glints(fr, t, 556, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # As folhas caem e brotam   [L13] · ~74,9 a 80,1 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep41/anime80/arte/cenarios/B8_iroko_por_do_sol.png', u, (0.4, 0.7), (0.5, 0.4), 1.3, 1.0)
        particles(fr, t, 557, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

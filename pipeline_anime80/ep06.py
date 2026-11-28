# Ep. 6: Ep. 6: A Criação, Parte 4: Os humanos de barro  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep06')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 4', 50, 'g'), ('OS HUMANOS DE', 66, 'w'), ('BARRO', 66, 'w')]
END = [('NA PARTE 5', 50, 'g'), ('EXU, O MENSAGEIRO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Mãos vazias   [falas L01, L02] · ~0,0 a 8,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B1_maos_vazias.png', u, (0.5, 0.66), (0.5, 0.6), 1.15, 1.3)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 60, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 1:  # Busca do barro   [falas L03, L04] · ~8,7 a 21,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B2_terras.png', u, (0.3, 0.55), (0.62, 0.55), 1.0, 1.15)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 61, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 2:  # Nanã   [falas L05, L06] · ~21,8 a 35,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B3_nana_lago.png', u, (0.45, 0.7), (0.45, 0.42), 1.0, 1.35)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        glints(fr, t, 62, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        text(fr, 'NANÃ', 64, 1560, (255, 210, 72), fadein(t, CUTS[2] + 0.6, CUTS[2] + 4.2))
    elif i == 3:  # Moldando   [falas L07, L08] · ~35,8 a 48,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B4_moldando.png', u, (0.4, 0.58), (0.52, 0.5), 1.15, 1.4)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 63, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 63, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Corpos parados   [fala L09] · ~48,5 a 55,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B5_corpos.png', u, (0.3, 0.52), (0.62, 0.52), 1.1, 1.2)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 64, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 5:  # Sopro   [fala L10] · ~55,2 a 60,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B6_sopro.png', u, (0.5, 0.7), (0.5, 0.4), 1.1, 1.25)
        particles(fr, t, 65, 24, (0, 0, W, H), rise=30, size=(2, 5))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Vida   [fala L11] · ~60,9 a 68,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B7_vida_rosto.png', u, (0.5, 0.46), (0.5, 0.4), 1.0, 1.25)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 66, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 7:  # Final   [fala L12] · ~68,4 a 76,8 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B8_final.png', u, (0.5, 0.65), (0.5, 0.42), 1.0, 1.15)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 67, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 67, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 7: Ep. 7: Origens: Nanã, a senhora da lama  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep07')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('NANÃ,', 66, 'w'), ('A SENHORA', 66, 'w'), ('DA LAMA', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 5', 50, 'g'), ('EXU, O MENSAGEIRO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Lago de água parada   [falas L01, L02] · ~0,0 a 12,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B1_lago_amanhecer.png', u, (0.3, 0.62), (0.62, 0.6), 1.1, 1.25)
        particles(fr, t, 70, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 70, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # Margem do lago com Nanã de costas   [falas L03, L04] · ~12,2 a 28,4 s 
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B2_margem_costas.png', u, (0.4, 0.55), (0.5, 0.78), 1.15, 1.4)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 71, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 71, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Fundo do lago: a lama   [fala L05] · ~28,4 a 34,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B3_fundo_lago.png', u, (0.5, 0.3), (0.5, 0.75), 1.1, 1.3)
        particles(fr, t, 72, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 72, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Nanã em pé na margem   [falas L06, L07] · ~34,1 a 49,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep06/anime80/arte/cenarios/B3_nana_lago.png', u, (0.45, 0.72), (0.45, 0.48), 1.0, 1.3)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 73, 24, (0, 0, W, H), rise=30, size=(2, 5))
    elif i == 4:  # As mãos e o ibiri   [fala L08] · ~49,0 a 57,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B5_ibiri_maos.png', u, (0.5, 0.66), (0.62, 0.64), 1.2, 1.3)
        particles(fr, t, 74, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 74, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Bruma lilás e o sol   [fala L09] · ~57,3 a 65,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B6_bruma_dourada.png', u, (0.5, 0.65), (0.5, 0.45), 1.05, 1.2)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 75, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 75, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # Obatalá olha de longe   [fala L10] · ~65,7 a 73,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B7_obatala_longe.png', u, (0.3, 0.55), (0.45, 0.55), 1.1, 1.25)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 76, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A lama se ergue   [fala L11] · ~73,2 a 78,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B8_lama_torroes.png', u, (0.5, 0.62), (0.5, 0.5), 1.1, 1.45)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 77, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 77, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 8:  # Fim do dia   [fala L12] · ~78,1 a 82,9 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep07/anime80/arte/cenarios/B9_lago_fim_dia.png', u, (0.5, 0.75), (0.5, 0.25), 1.0, 1.15)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        particles(fr, t, 78, 24, (0, 0, W, H), rise=30, size=(2, 5))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 30: A Criação, Parte 16: Oxumaré, o arco-íris  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep30')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 16', 50, 'g'), ('OXUMARÉ,', 66, 'w'), ('O ARCO-ÍRIS', 66, 'w')]
END = [('NA PARTE 17', 50, 'g'), ('OXÓSSI E O', 66, 'w'), ('PÁSSARO', 66, 'w'), ('GIGANTE', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # De onde a água volta?   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B1_rios_ao_mar.png', u, (0.45, 0.85), (0.55, 0.32), 1.25, 1.0)
        glints(fr, t, 300, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # A água que só vai embora   [L03] · ~13,8 a 21,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B2_foz_ceu_vazio.png', u, (0.5, 0.82), (0.5, 0.3), 1.2, 1.05)
        particles(fr, t, 301, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 2:  # A luz escolheu alguém   [L04, L05] · ~21,6 a 29,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B1_terra_seca_alto.png', u, (0.45, 0.75), (0.5, 0.2), 1.4, 1.0)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # A serpente que se veste de cores   [L06, L07] · ~30,1 a 41,8 s (estima
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B3_oxumare_emerge.png', u, (0.4, 0.75), (0.45, 0.3), 1.2, 1.3)
        glints(fr, t, 303, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # A subida em espiral   [L08, L09] · ~42,1 a 52,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B4_serpente_sobe.png', u, (0.45, 0.85), (0.5, 0.55), 1.25, 1.2)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O arco-íris   [L10] · ~52,4 a 57,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B5_arco_iris_chuva.png', u, (0.25, 0.45), (0.7, 0.4), 1.2, 1.2)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A que sustenta o mundo   [L11, L12] · ~57,9 a 69,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B6_serpente_globo.png', u, (0.61, 0.54), (0.62, 0.46), 1.3, 1.4)
        particles(fr, t, 306, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # As asas sobre o reino   [L13] · ~70,9 a 77,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B7_reino_asas.png', u, (0.5, 0.55), (0.5, 0.35), 1.0, 1.35)
        glints(fr, t, 307, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

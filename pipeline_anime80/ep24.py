# Ep. 24: A Criação, Parte 13: Iemanjá, a mãe das águas  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep24')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 13', 50, 'g'), ('IEMANJÁ,', 66, 'w'), ('A MÃE', 66, 'w'), ('DAS ÁGUAS', 66, 'w')]
END = [('NA PARTE 14', 50, 'g'), ('OXUM E O MEL', 66, 'w'), ('QUE TROUXE', 66, 'w'), ('OGUM DE VOLTA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A terra sem rios   [L01, L02] · ~0,0 a 10,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B1_terra_seca_alto.png', u, (0.5, 0.35), (0.45, 0.72), 1.0, 1.5)
        particles(fr, t, 240, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A senhora do mar   [L03, L04] · ~12,1 a 24,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B2_iemanja_mar.png', u, (0.35, 0.55), (0.4, 0.4), 1.1, 1.35)
        glints(fr, t, 241, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Os campos mudos   [L05, L06] · ~24,5 a 35,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B3_campos_secos.png', u, (0.3, 0.65), (0.7, 0.5), 1.05, 1.25)
        glints(fr, t, 242, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A compaixão de Iemanjá   [L07] · ~36,1 a 39,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B4_iemanja_rosto.png', u, (0.4, 0.42), (0.4, 0.38), 1.0, 1.4)
        particles(fr, t, 243, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # Os rios nascem   [L08, L09] · ~39,9 a 49,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B5_fios_prata.png', u, (0.4, 0.45), (0.6, 0.7), 1.0, 1.45)
        particles(fr, t, 244, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # A vida no caminho da água   [L10, L11] · ~49,8 a 58,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B6_rios_vida.png', u, (0.45, 0.75), (0.5, 0.35), 1.05, 1.35)
        glints(fr, t, 245, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # A mãe de tudo que bebe água   [L12] · ~59,2 a 64,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B7_iemanja_rio.png', u, (0.4, 0.5), (0.45, 0.5), 1.4, 1.0)
        glints(fr, t, 246, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # Quem sumiu na mata   [L13] · ~66,6 a 74,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B8_ogum_mata.png', u, (0.4, 0.58), (0.45, 0.5), 1.0, 1.4)
        particles(fr, t, 247, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

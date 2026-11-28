# Ep. 33: Origens: Oxóssi, o caçador de uma flecha só  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep33')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OXÓSSI, O CAÇADOR', 66, 'w'), ('DE UMA', 66, 'w'), ('FLECHA SÓ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 18', 50, 'g'), ('OSSAIM E O', 66, 'w'), ('SEGREDO', 66, 'w'), ('DAS FOLHAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Uma flecha só   [L01, L02] · ~0,0 a 11,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B1_flecha_arco.png', u, (0.3, 0.7), (0.45, 0.45), 1.6, 1.0)
        glints(fr, t, 330, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 1:  # Perto da mata   [L03] · ~13,4 a 19,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B2_mata_trilha.png', u, (0.45, 0.8), (0.45, 0.45), 1.1, 1.25)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # O brilho da forja   [L04] · ~19,8 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B3_clareira_forja.png', u, (0.45, 0.55), (0.5, 0.5), 1.05, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 332, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # Pegadas e pássaros   [L05] · ~27,6 a 33,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B4_pegadas_passaros.png', u, (0.35, 0.75), (0.5, 0.35), 1.3, 1.3)
        glints(fr, t, 333, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 4:  # A paciência   [L06, L07] · ~34,0 a 46,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B5_oxossi_espera.png', u, (0.42, 0.5), (0.42, 0.46), 1.1, 1.15)
        particles(fr, t, 334, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # A festa de relance   [L08] · ~46,9 a 53,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep32/anime80/arte/cenarios/B2_praca_festa.png', u, (0.5, 0.45), (0.45, 0.5), 1.05, 1.2)
        glints(fr, t, 335, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # O portão de Ketu   [L09, L10] · ~54,2 a 65,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B6_ketu_portao.png', u, (0.5, 0.75), (0.4, 0.45), 1.05, 1.3)
        glints(fr, t, 336, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O senhor das matas   [L11, L12] · ~66,2 a 77,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep33/anime80/arte/cenarios/B7_oxossi_mata_fim.png', u, (0.4, 0.6), (0.5, 0.35), 1.4, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

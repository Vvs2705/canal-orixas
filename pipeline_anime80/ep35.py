# Ep. 35: Origens: Ossaim, o guardião da mata  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep35')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OSSAIM, O', 66, 'w'), ('GUARDIÃO', 66, 'w'), ('DA MATA', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 19', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('ESPALHOU', 66, 'w'), ('AS FOLHAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A folha que treme   [L01, L02] · ~0,0 a 11,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B1_folha_treme.png', u, (0.3, 0.55), (0.5, 0.5), 1.6, 1.0)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 350, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Ossaim no meio da mata   [L03] · ~13,4 a 18,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B2_ossaim_mata.png', u, (0.3, 0.6), (0.55, 0.55), 1.1, 1.2)
        glints(fr, t, 351, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A planta que cura, a que dá força, a que dá sono   [L04] · ~19,0 a 26,
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B3_plantas_toque.png', u, (0.25, 0.6), (0.6, 0.55), 1.25, 1.35)
        glints(fr, t, 352, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A regra que ele nunca quebrava   [L05, L06] · ~27,1 a 42,3 s (estimado
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B4_mao_galho.png', u, (0.45, 0.5), (0.45, 0.47), 1.0, 1.12)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 353, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # Os bichos confiam nele   [L07] · ~42,6 a 49,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B5_passaros_ombros.png', u, (0.4, 0.52), (0.4, 0.48), 1.15, 1.25)
        glints(fr, t, 354, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 5:  # Firme como uma árvore   [L08, L09] · ~49,5 a 62,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B6_sombra_arvore.png', u, (0.35, 0.75), (0.4, 0.45), 1.05, 1.3)
        glints(fr, t, 355, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 6:  # Foi a ele que olharam   [L10] · ~62,4 a 68,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B7_orixas_olham.png', u, (0.35, 0.55), (0.6, 0.5), 1.1, 1.25)
        glints(fr, t, 356, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O guardião olha a mata   [L11, L12] · ~69,2 a 81,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep35/anime80/arte/cenarios/B8_ossaim_costas_entardecer.png', u, (0.4, 0.6), (0.5, 0.35), 1.4, 1.0)
        glints(fr, t, 357, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 31: Origens: Oxumaré, a serpente do céu  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep31')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OXUMARÉ,', 66, 'w'), ('A SERPENTE', 66, 'w'), ('DO CÉU', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 17', 50, 'g'), ('OXÓSSI E O', 66, 'w'), ('PÁSSARO', 66, 'w'), ('GIGANTE', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O céu depois da chuva   [L01, L02] · ~0,0 a 11,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B1_ceu_depois_chuva.png', u, (0.45, 0.2), (0.45, 0.75), 1.3, 1.05)
        glints(fr, t, 310, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # O lago de Nanã   [L03, L04] · ~13,0 a 23,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B2_lago_nana.png', u, (0.2, 0.62), (0.7, 0.6), 1.2, 1.2)
        glints(fr, t, 311, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O feixe e as escamas   [L05, L06] · ~23,7 a 35,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B3_feixe_escamas.png', u, (0.45, 0.8), (0.5, 0.3), 1.2, 1.0)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 312, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # A serpente se desenha   [L07, L08] · ~37,5 a 47,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep30/anime80/arte/cenarios/B4_serpente_sobe.png', u, (0.4, 0.7), (0.45, 0.35), 1.1, 1.35)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
        particles(fr, t, 313, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O arco-íris no lugar do corpo   [L09, L10] · ~47,8 a 57,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B5_arcoiris_nasce.png', u, (0.3, 0.4), (0.65, 0.4), 1.15, 1.15)
        glints(fr, t, 314, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 5:  # A ponte entre a lama e as nuvens   [L11, L12] · ~59,4 a 72,4 s (estima
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B6_ponte_terra_ceu.png', u, (0.35, 0.85), (0.55, 0.2), 1.2, 1.05)
        glints(fr, t, 315, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # O horizonte do reino   [L13] · ~74,1 a 80,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep31/anime80/arte/cenarios/B7_horizonte_reino.png', u, (0.45, 0.45), (0.5, 0.5), 1.3, 1.0)
        particles(fr, t, 316, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

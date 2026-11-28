# Ep. 54: Nações, Parte 3: Kaiala, a senhora do mar  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep54')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('NAÇÕES · PARTE 3', 50, 'g'), ('KAIALA,', 66, 'w'), ('A SENHORA', 66, 'w'), ('DO MAR', 66, 'w')]
END = [('NA PARTE 4', 50, 'g'), ('TEMPO, O SENHOR', 66, 'w'), ('DAS ÁRVORES', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O mar é uma linha entre dois mundos   [L01, L02] · ~0,8 a 13,3 s (esti
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B1_mar_amanhecer.png', u, (0.5, 0.75), (0.5, 0.5), 1.0, 1.3)
        glints(fr, t, 540, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # O mar se abre   [L03, L04] · ~14,7 a 22,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B2_ondas_largas.png', u, (0.5, 0.78), (0.5, 0.55), 1.2, 1.4)
        particles(fr, t, 541, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 541, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A presença no mar   [L05, L06] · ~23,3 a 36,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B3_kaiala_silhueta.png', u, (0.45, 0.8), (0.42, 0.45), 1.1, 1.4)
        glints(fr, t, 542, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A generosa divindade das águas   [L07] · ~37,0 a 41,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B2_ondas_largas.png', u, (0.5, 0.5), (0.5, 0.6), 1.4, 1.0)
        particles(fr, t, 543, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 543, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O círculo e a linha d'água   [L08, L09] · ~43,2 a 54,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B5_calunga_circulo.png', u, (0.35, 0.5), (0.65, 0.55), 1.1, 1.35)
        glints(fr, t, 544, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Vivos em cima, antepassados embaixo   [L10] · ~55,2 a 59,1 s (estimado
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B6_linha_dois_mundos.png', u, (0.5, 0.35), (0.5, 0.72), 1.2, 1.25)
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # O mar guarda memória   [L11, L12] · ~60,5 a 73,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B7_caravela_por_do_sol.png', u, (0.3, 0.6), (0.7, 0.58), 1.2, 1.2)
        glints(fr, t, 546, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A árvore na costa   [L13] · ~74,4 a 79,2 s (estimado) + cartela
        fr = pan(ROOT + 'episodios/ep54/anime80/arte/cenarios/B8_mar_perola_arvore.png', u, (0.6, 0.6), (0.5, 0.45), 1.25, 1.0)
        particles(fr, t, 547, 24, (0, 0, W, H), rise=30, size=(2, 5))
        glints(fr, t, 547, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

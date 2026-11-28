# Ep. 26: A Criação, Parte 14: Oxum e o mel que trouxe Ogum de volta  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep26')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 14', 50, 'g'), ('OXUM E O MEL', 66, 'w'), ('QUE TROUXE', 66, 'w'), ('OGUM DE VOLTA', 66, 'w')]
END = [('NA PARTE 15', 50, 'g'), ('OXUM E A REUNIÃO', 66, 'w'), ('DOS ORIXÁS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O mundo parou   [L01, L02] · ~0,0 a 9,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B1_mundo_parado.png', u, (0.5, 0.3), (0.5, 0.55), 1.0, 1.2)
        particles(fr, t, 260, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O orixá que se recolheu   [L03, L04] · ~11,2 a 22,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B2_ogum_troncos.png', u, (0.4, 0.5), (0.4, 0.45), 1.05, 1.3)
        glints(fr, t, 261, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Chamaram, e ele foi mais fundo   [L05, L06] · ~23,2 a 33,6 s (estimado
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B3_orixas_chamam.png', u, (0.6, 0.6), (0.615, 0.55), 1.35, 1.3)
        particles(fr, t, 262, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # Oxum chega pela trilha   [L07] · ~33,9 a 38,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B4_oxum_trilha.png', u, (0.4, 0.72), (0.4, 0.5), 1.05, 1.35)
        glints(fr, t, 263, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O pote de mel e as abelhas   [L08, L09] · ~38,6 a 48,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B5_pote_mel.png', u, (0.3, 0.68), (0.5, 0.5), 1.55, 1.05)
        particles(fr, t, 264, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # A doçura que amoleceu o ferro   [L10, L11] · ~48,5 a 57,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B6_ogum_rosto.png', u, (0.45, 0.36), (0.47, 0.32), 1.3, 1.5)
        particles(fr, t, 265, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # De pé, de volta ao caminho   [L12] · ~58,3 a 63,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep26/anime80/arte/cenarios/B7_ogum_oxum_trilha.png', u, (0.4, 0.6), (0.5, 0.45), 1.2, 1.0)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O mundo voltou a andar   [L13] · ~65,3 a 73,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep24/anime80/arte/cenarios/B6_rios_vida.png', u, (0.5, 0.3), (0.45, 0.78), 1.0, 1.3)
        glints(fr, t, 267, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

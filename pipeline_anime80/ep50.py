# Ep. 50: A Criação, Parte 26: A escolha das cabeças  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep50')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 26', 50, 'g'), ('A ESCOLHA', 66, 'w'), ('DAS CABEÇAS', 66, 'w')]
END = [('NA PARTE 27', 50, 'g'), ('A SAGA CONTINUA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Três amigos no Orum   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B1_tres_amigos_porta.png', u, (0.5, 0.7), (0.5, 0.5), 1.2, 1.0)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 500, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # A casa das cabeças   [L03, L04] · ~13,8 a 23,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B4_corredor_cabecas.png', u, (0.5, 0.55), (0.5, 0.5), 1.0, 1.5)
        glints(fr, t, 501, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O primeiro agarra   [L05] · ~24,1 a 29,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B3_amigo1_agarra.png', u, (0.45, 0.55), (0.5, 0.5), 1.1, 1.4)
        glints(fr, t, 502, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # O segundo, perto da porta   [L06] · ~30,1 a 36,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B4_amigo2_porta.png', u, (0.55, 0.55), (0.5, 0.5), 1.1, 1.3)
        glints(fr, t, 503, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # O terceiro olha, uma por uma   [L07, L08] · ~36,5 a 47,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B5_amigo3_cabeca_simples.png', u, (0.4, 0.45), (0.5, 0.42), 1.0, 1.2)
        glints(fr, t, 504, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Três caminhos na terra   [L09, L10] · ~47,7 a 59,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B6_tres_caminhos_aereo.png', u, (0.5, 0.3), (0.5, 0.65), 1.0, 1.4)
        glints(fr, t, 505, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A vida que floresce   [L11, L12] · ~60,1 a 72,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep50/anime80/arte/cenarios/B7_trilha_florida.png', u, (0.5, 0.75), (0.5, 0.3), 1.3, 1.0)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A casa de Ajalá, ao longe   [L13] · ~74,4 a 78,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B1_orum_dourado_oficina.png', u, (0.4, 0.7), (0.5, 0.3), 1.5, 1.0)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 507, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

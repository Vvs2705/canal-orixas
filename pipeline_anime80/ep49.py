# Ep. 49: Origens: Ajalá, o oleiro das cabeças  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep49')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('AJALÁ, O OLEIRO', 66, 'w'), ('DAS CABEÇAS', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 26', 50, 'g'), ('A ESCOLHA', 66, 'w'), ('DAS CABEÇAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # No céu existe um oleiro   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B1_orum_dourado_oficina.png', u, (0.5, 0.3), (0.4, 0.7), 1.0, 1.5)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
        particles(fr, t, 490, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # As mãos no barro   [L03, L04] · ~14,7 a 26,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B2_ajala_bancada_maos.png', u, (0.45, 0.45), (0.45, 0.42), 1.25, 1.05)
        glints(fr, t, 491, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Ele molda a cabeça   [L05, L06] · ~27,1 a 37,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B3_ajala_molda_cabeca.png', u, (0.45, 0.38), (0.6, 0.38), 1.1, 1.15)
        glints(fr, t, 492, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # As longas fileiras   [L07] · ~37,8 a 44,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B4_corredor_cabecas.png', u, (0.5, 0.55), (0.5, 0.5), 1.0, 1.5)
        glints(fr, t, 493, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Nenhuma igual a outra   [L08, L09] · ~44,7 a 56,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B5_cabecas_variadas.png', u, (0.3, 0.62), (0.7, 0.62), 1.3, 1.3)
        glints(fr, t, 494, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Única desde antes de nascer   [L10] · ~57,2 a 63,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B6_cabeca_luz_dourada.png', u, (0.45, 0.55), (0.5, 0.5), 1.1, 1.4)
        glints(fr, t, 495, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # Pronta para descer   [L11, L12] · ~63,6 a 72,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B7_cabeca_erguida_porta.png', u, (0.4, 0.6), (0.45, 0.48), 1.1, 1.4)
        glints(fr, t, 496, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A luz atravessa a porta   [L13] · ~74,0 a 77,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep49/anime80/arte/cenarios/B8_oficina_vazia_luz.png', u, (0.5, 0.55), (0.5, 0.6), 1.3, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

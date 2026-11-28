# Ep. 40: A Criação, Parte 21: O vento que revelou Omolu  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep40')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 21', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('REVELOU', 66, 'w'), ('OMOLU', 66, 'w')]
END = [('NA PARTE 22', 50, 'g'), ('OS IBEJIS', 66, 'w'), ('E A MORTE', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Omolu num canto, quieto   [L01, L02] · ~0,0 a 14,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B1_salao_omolu_canto.png', u, (0.4, 0.55), (0.4, 0.52), 1.05, 1.12)
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # O que há por baixo?   [L03, L04] · ~16,0 a 25,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B2_orixas_olham_curiosos.png', u, (0.25, 0.55), (0.7, 0.55), 1.1, 1.2)
        glints(fr, t, 401, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Oyá entra no salão   [L05] · ~25,4 a 29,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B3_oya_entra_salao.png', u, (0.4, 0.5), (0.45, 0.52), 1.2, 1.05)
        glints(fr, t, 402, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # Oyá respira fundo e sopra   [L06] · ~30,1 a 37,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B4_oya_sopra_costas.png', u, (0.3, 0.45), (0.45, 0.45), 1.05, 1.15)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # A palha se levanta, fio a fio   [L07] · ~37,8 a 43,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B5_palha_se_levanta.png', u, (0.4, 0.5), (0.4, 0.47), 1.1, 1.35)
        glints(fr, t, 404, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # A luz que nasce por baixo da palha   [L08, L09] · ~43,4 a 54,2 s (esti
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B6_luz_sob_a_palha.png', u, (0.4, 0.55), (0.42, 0.5), 1.0, 1.4)
        particles(fr, t, 405, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # Todos imóveis, banhados de luz   [L10, L11] · ~54,6 a 64,0 s (estimado
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B7_orixas_banhados_luz.png', u, (0.45, 0.55), (0.45, 0.5), 1.0, 1.2)
        glints(fr, t, 406, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 7:  # A brisa fria entra pela porta   [L12] · ~65,8 a 72,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep40/anime80/arte/cenarios/B8_brisa_fria_porta.png', u, (0.45, 0.55), (0.5, 0.55), 1.0, 1.25)
        particles(fr, t, 407, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

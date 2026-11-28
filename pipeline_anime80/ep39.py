# Ep. 39: Origens: Omolu, o filho que Iemanjá criou  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep39')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OMOLU, O FILHO', 66, 'w'), ('QUE IEMANJÁ', 66, 'w'), ('CRIOU', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 21', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('REVELOU', 66, 'w'), ('OMOLU', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O bebê sozinho na beira do mar   [L01, L02] · ~0,0 a 13,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B1_praia_bebe_amanhecer.png', u, (0.5, 0.7), (0.4, 0.6), 1.0, 1.5)
        glints(fr, t, 390, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # Nanã ao lado do filho   [L03, L04] · ~15,1 a 27,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B2_nana_bebe_areia.png', u, (0.38, 0.45), (0.4, 0.62), 1.1, 1.2)
        glints(fr, t, 391, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Nanã se afasta   [L05] · ~28,0 a 32,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B3_nana_se_afasta.png', u, (0.5, 0.6), (0.25, 0.72), 1.0, 1.5)
        glints(fr, t, 392, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A maré e o sol sobre o pequeno   [L06] · ~33,2 a 39,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B4_mare_sol_bebe.png', u, (0.4, 0.65), (0.4, 0.6), 1.15, 1.25)
        glints(fr, t, 393, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Iemanjá caminha na areia   [L07] · ~39,6 a 43,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B5_iemanja_caminha_areia.png', u, (0.3, 0.6), (0.55, 0.58), 1.1, 1.2)
        glints(fr, t, 394, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # As mãos que pegam o bebê   [L08] · ~44,3 a 48,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B6_maos_iemanja_bebe.png', u, (0.4, 0.55), (0.4, 0.5), 1.2, 1.5)
        glints(fr, t, 395, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # A casa de Iemanjá e o menino que cresce   [L09, L10] · ~49,0 a 60,6 s 
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B7_casa_iemanja_crianca.png', u, (0.4, 0.6), (0.45, 0.55), 1.1, 1.25)
        glints(fr, t, 396, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # Duas mães e o mar   [L11, L12] · ~61,0 a 76,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep39/anime80/arte/cenarios/B8_omolu_costas_mar.png', u, (0.4, 0.65), (0.5, 0.35), 1.4, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

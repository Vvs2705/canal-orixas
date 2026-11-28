# Ep. 38: A Criação, Parte 20: Omolu e a palha na festa  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep38')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 20', 50, 'g'), ('OMOLU E A', 66, 'w'), ('PALHA', 66, 'w'), ('NA FESTA', 66, 'w')]
END = [('NA PARTE 21', 50, 'g'), ('O VENTO QUE', 66, 'w'), ('REVELOU', 66, 'w'), ('OMOLU', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O salão aceso para a festa   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B1_salao_orum_chegam.png', u, (0.3, 0.55), (0.65, 0.55), 1.15, 1.3)
        glints(fr, t, 380, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # Todos chegam, menos Omolu   [L03, L04] · ~14,3 a 24,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B2_omolu_porta_costas.png', u, (0.6, 0.45), (0.4, 0.6), 1.0, 1.3)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # As mãos fechadas e os ombros caídos   [L05] · ~25,0 a 30,6 s (estimado
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B3_omolu_maos_fechadas.png', u, (0.42, 0.42), (0.42, 0.45), 1.15, 1.25)
        particles(fr, t, 382, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # Música e riso lá dentro   [L06] · ~31,0 a 36,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B4_salao_luz_limiar.png', u, (0.3, 0.6), (0.6, 0.5), 1.0, 1.3)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Ogum vê o amigo sozinho   [L07] · ~37,0 a 43,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B5_ogum_ve_omolu.png', u, (0.35, 0.55), (0.45, 0.52), 1.2, 1.2)
        glints(fr, t, 384, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Ogum colhe folhas de palmeira   [L08] · ~43,4 a 49,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B6_ogum_palmeira_folhas.png', u, (0.4, 0.5), (0.45, 0.6), 1.1, 1.4)
        glints(fr, t, 385, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Ogum veste Omolu de palha   [L09, L10] · ~49,4 a 61,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B7_ogum_veste_palha.png', u, (0.4, 0.4), (0.45, 0.42), 1.3, 1.15)
        glints(fr, t, 386, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # Omolu entra e a festa o recebe   [L11, L12] · ~61,9 a 74,9 s (estimado
        fr = pan(ROOT + 'episodios/ep38/anime80/arte/cenarios/B8_omolu_entra_festa.png', u, (0.5, 0.5), (0.4, 0.5), 1.0, 1.35)
        glints(fr, t, 387, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

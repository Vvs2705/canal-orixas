# Ep. 23: Origens: Oxalufã na prisão de Xangô, Parte 2  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep23')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('ORIGENS · PARTE 2', 50, 'g'), ('OXALUFÃ NA', 66, 'w'), ('PRISÃO', 66, 'w'), ('DE XANGÔ', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 13', 50, 'g'), ('IEMANJÁ,', 66, 'w'), ('A MÃE', 66, 'w'), ('DAS ÁGUAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Sete anos sem chuva   [L01, L02] · ~0,0 a 11,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B1_terra_rachada.png', u, (0.3, 0.75), (0.6, 0.58), 1.2, 1.05)
        particles(fr, t, 230, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O velho na cela   [L03, L04] · ~13,4 a 24,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B1_cela_luz.png', u, (0.62, 0.52), (0.4, 0.47), 1.2, 1.4)
        glints(fr, t, 231, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A seca no povo   [L05, L06] · ~25,0 a 34,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B2_campo_murcho.png', u, (0.7, 0.55), (0.3, 0.52), 1.05, 1.3)
        glints(fr, t, 232, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # A decisão de Xangô   [L07, L08] · ~34,8 a 47,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B3_xango_mensageiros.png', u, (0.35, 0.55), (0.35, 0.45), 1.15, 1.35)
        glints(fr, t, 233, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Xangô baixa a cabeça   [L09] · ~47,7 a 53,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B4_xango_cabeca_baixa.png', u, (0.4, 0.6), (0.42, 0.42), 1.0, 1.4)
        glints(fr, t, 234, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Nos ombros do rei   [L10] · ~53,7 a 59,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B5_xango_carrega_velho.png', u, (0.3, 0.55), (0.55, 0.5), 1.1, 1.3)
        glints(fr, t, 235, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A calma é a força   [L11] · ~59,7 a 64,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B6_rosto_oxalufa.png', u, (0.4, 0.45), (0.4, 0.4), 1.0, 1.4)
        particles(fr, t, 236, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # A chuva mansa   [L12] · ~64,8 a 70,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B7_chuva_mansa_oyo.png', u, (0.45, 0.75), (0.5, 0.22), 1.0, 1.4)
        glints(fr, t, 237, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 8:  # O horizonte   [L13] · ~72,7 a 76,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep23/anime80/arte/cenarios/B8_oxalufa_horizonte.png', u, (0.4, 0.55), (0.45, 0.5), 1.4, 1.0)
        glints(fr, t, 238, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

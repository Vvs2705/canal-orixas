# Ep. 44: A Criação, Parte 23: Exu e o chapéu de duas cores  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep44')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12', 'L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 23', 50, 'g'), ('EXU E O CHAPÉU', 66, 'w'), ('DE DUAS CORES', 66, 'w')]
END = [('NA PARTE 24', 50, 'g'), ('O DESAFIO DE', 66, 'w'), ('OLOKUN', 66, 'w'), ('E O CAMALEÃO', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Dois amigos, dois campos   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B1_dois_campos_amanhecer.png', u, (0.5, 0.7), (0.5, 0.5), 1.2, 1.0)
        glints(fr, t, 440, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 1:  # O caminho entre os campos   [L03] · ~12,9 a 19,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B8_dois_campos_gancho.png', u, (0.5, 0.85), (0.5, 0.5), 1.4, 1.25)
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # Exu e o chapéu   [L04, L05] · ~19,3 a 32,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B3_exu_chapeu_close.png', u, (0.4, 0.6), (0.4, 0.4), 1.1, 1.45)
        glints(fr, t, 442, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Exu atravessa entre os campos   [L06] · ~32,6 a 37,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B4_exu_atravessa.png', u, (0.35, 0.7), (0.55, 0.5), 1.15, 1.25)
        glints(fr, t, 443, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Cada um com a sua vista   [L07] · ~38,2 a 43,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B5_amigos_olham.png', u, (0.4, 0.5), (0.6, 0.5), 1.15, 1.15)
        glints(fr, t, 444, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # "Vermelho!" "Preto!"   [L08, L09] · ~43,8 a 55,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B6_amigos_discutem.png', u, (0.3, 0.55), (0.7, 0.55), 1.2, 1.3)
        glints(fr, t, 445, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # Exu vira o chapéu   [L10, L11] · ~55,8 a 70,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B7_exu_vira_chapeu.png', u, (0.45, 0.55), (0.48, 0.5), 1.05, 1.2)
        glints(fr, t, 446, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Os dois olham o caminho   [L12, L13] · ~70,4 a 81,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep44/anime80/arte/cenarios/B8_amigos_caminho_vazio.png', u, (0.45, 0.65), (0.5, 0.4), 1.3, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 9: Origens: Exu, o primeiro a ser criado  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep09')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('EXU, O PRIMEIRO', 66, 'w'), ('A SER CRIADO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 6', 50, 'g'), ('OGUM E O FERRO', 66, 'w'), ('QUE ABRE', 66, 'w'), ('CAMINHOS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O vazio dourado   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B1_vazio_dourado.png', u, (0.5, 0.6), (0.5, 0.32), 1.0, 1.5)
        particles(fr, t, 90, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Olodumarê, só luz   [L03, L04] · ~14,4 a 24,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B1_vazio_dourado.png', u, (0.52, 0.3), (0.52, 0.28), 1.5, 1.85)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 2:  # Exu aparece   [L05] · ~25,1 a 32,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B3_exu_vazio.png', u, (0.5, 0.7), (0.5, 0.42), 1.0, 1.25)
        particles(fr, t, 92, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # O primeiro passo e a tarefa   [L06, L07] · ~32,4 a 44,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B4_primeiro_passo.png', u, (0.35, 0.5), (0.6, 0.48), 1.1, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Ao lado dos orixás   [L08] · ~45,3 a 50,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B5_com_orixas.png', u, (0.3, 0.5), (0.65, 0.5), 1.15, 1.25)
        glints(fr, t, 94, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # O rosto de Exu   [L09] · ~51,3 a 56,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B6_rosto_exu.png', u, (0.45, 0.36), (0.55, 0.38), 1.1, 1.25)
        glints(fr, t, 95, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # A encruzilhada e as portas   [L10, L11] · ~56,9 a 68,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B5_encruzilhada.png', u, (0.5, 0.45), (0.5, 0.55), 1.1, 1.35)
        cel(fr, fr, celimg(ROOT + 'episodios/ep08/anime80/arte/cenarios/C_exu.png'), lerp(380, 560, u), 1700 - abs(math.sin(step12(t) * 3)) * 8, 1100)  # REVISAR posição
        glints(fr, t, 96, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Rumo ao horizonte   [L12] · ~69,5 a 73,0 s (estimado), depois cartela
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B8_de_costas.png', u, (0.5, 0.7), (0.5, 0.4), 1.3, 1.0)
        particles(fr, t, 97, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

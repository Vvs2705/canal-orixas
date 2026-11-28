# Ep. 42: A Criação, Parte 22: Os Ibejis e a Morte  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep42')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 22', 50, 'g'), ('OS IBEJIS', 66, 'w'), ('E A MORTE', 66, 'w')]
END = [('NA PARTE 23', 50, 'g'), ('EXU E O CHAPÉU', 66, 'w'), ('DE DUAS CORES', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A aldeia que ri   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B1_aldeia_entardecer.png', u, (0.5, 0.35), (0.45, 0.6), 1.0, 1.3)
        glints(fr, t, 420, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # A névoa fria sobre os telhados   [L03, L04] · ~13,3 a 25,8 s (estimado
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B2_nevoa_telhados.png', u, (0.45, 0.55), (0.5, 0.5), 1.35, 1.05)
        glints(fr, t, 421, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Dois irmãos pequenos de pé   [L05, L06] · ~26,2 a 35,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B3_gemeos_diante_nevoa.png', u, (0.45, 0.62), (0.45, 0.52), 1.05, 1.15)
        glints(fr, t, 422, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # As mãos pequenas no tambor   [L07] · ~36,0 a 41,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B4_tambores_maos.png', u, (0.45, 0.5), (0.45, 0.45), 1.0, 1.12)
        particles(fr, t, 423, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # A névoa se inclina para ouvir   [L08] · ~41,6 a 46,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B5_nevoa_escuta.png', u, (0.35, 0.4), (0.5, 0.6), 1.25, 1.2)
        particles(fr, t, 424, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Um toca, o outro descansa   [L09, L10] · ~47,1 a 59,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B6_gemeos_alternam.png', u, (0.3, 0.65), (0.65, 0.7), 1.3, 1.3)
        particles(fr, t, 425, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # O sol nasce e a névoa vira luz   [L11] · ~59,6 a 66,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B7_amanhecer_luz.png', u, (0.4, 0.65), (0.45, 0.4), 1.05, 1.1)
        glints(fr, t, 426, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # Dois campos e um caminho   [L12] · ~66,5 a 74,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep42/anime80/arte/cenarios/B8_dois_campos_gancho.png', u, (0.5, 0.7), (0.5, 0.45), 1.05, 1.25)
        particles(fr, t, 427, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

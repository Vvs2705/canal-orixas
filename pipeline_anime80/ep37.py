# Ep. 37: Origens: Euá, a senhora da névoa  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep37')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('EUÁ, A', 66, 'w'), ('SENHORA', 66, 'w'), ('DA NÉVOA', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 20', 50, 'g'), ('OMOLU E A', 66, 'w'), ('PALHA', 66, 'w'), ('NA FESTA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O horizonte some na névoa   [L01, L02] · ~0,0 a 13,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B1_horizonte_nevoa.png', u, (0.5, 0.6), (0.5, 0.5), 1.0, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 370, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O campo com bruma baixa   [L03, L04] · ~15,6 a 27,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B2_campo_bruma.png', u, (0.3, 0.6), (0.65, 0.55), 1.2, 1.25)
        glints(fr, t, 371, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # Euá de costas, ao longe   [L05] · ~28,0 a 32,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B3_eua_horizonte_costas.png', u, (0.45, 0.55), (0.45, 0.5), 1.0, 1.5)
        glints(fr, t, 372, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Ela reaparece mais adiante   [L06] · ~32,7 a 37,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B4_eua_reaparece_plongee.png', u, (0.25, 0.55), (0.7, 0.5), 1.15, 1.3)
        glints(fr, t, 373, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # Neblina, nuvem rosada, vapor do rio   [L07, L08] · ~37,8 a 47,8 s (est
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B5_transformacoes_nevoa.png', u, (0.5, 0.28), (0.5, 0.75), 1.4, 1.4)
        glints(fr, t, 374, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 5:  # A bruma que ainda não tem forma   [L09] · ~48,1 a 55,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B6_maos_bruma.png', u, (0.4, 0.5), (0.4, 0.5), 1.1, 1.5)
        glints(fr, t, 375, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # Euá, a que não tem um só jeito   [L10, L11] · ~55,4 a 67,9 s (estimado
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B7_eua_frente.png', u, (0.4, 0.5), (0.4, 0.47), 1.15, 1.25)
        glints(fr, t, 376, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # A névoa sobe e o horizonte se abre   [L12] · ~69,7 a 76,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep37/anime80/arte/cenarios/B8_eua_horizonte_abre.png', u, (0.45, 0.65), (0.5, 0.35), 1.4, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

# Ep. 13: Origens: Oxaguiã, o inventor do pilão  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep13')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OXAGUIÃ, O', 66, 'w'), ('INVENTOR', 66, 'w'), ('DO PILÃO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 8', 50, 'g'), ('XANGÔ,', 66, 'w'), ('O REI DE OYÓ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O primeiro pilão   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B1_pilao_vapor.png', u, (0.35, 0.5), (0.65, 0.5), 1.2, 1.35)
        glints(fr, t, 130, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # Do velho ao jovem   [L03] · ~14,3 a 20,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep09/anime80/arte/cenarios/B1_vazio_dourado.png', u, (0.5, 0.5), (0.5, 0.46), 1.0, 1.15)
        cel(fr, fr, celimg(ROOT + 'episodios/ep01/anime80/arte/cenarios/C_obatala.png'), lerp(380, 560, u), 1700 - abs(math.sin(step12(t) * 3)) * 8, 1100)  # REVISAR posição
        glints(fr, t, 131, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 2:  # O jovem rei de Ejigbô   [L04, L05] · ~21,1 a 32,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B2_oxaguia_ejigbo.png', u, (0.5, 0.65), (0.5, 0.42), 1.1, 1.3)
        glints(fr, t, 132, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # O inhame duro   [L06] · ~33,2 a 38,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B3_inhame_maos.png', u, (0.36, 0.42), (0.4, 0.38), 1.25, 1.35)
        glints(fr, t, 133, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Escavar a cova   [L07] · ~39,2 a 45,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B4_escava_tronco.png', u, (0.4, 0.55), (0.52, 0.5), 1.1, 1.4)
        glints(fr, t, 134, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 5:  # Socar o inhame   [L08] · ~46,0 a 51,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B5_soca_inhame.png', u, (0.35, 0.5), (0.6, 0.48), 1.15, 1.3)
        glints(fr, t, 135, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A massa macia   [L09] · ~52,0 a 57,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B6_massa_pilao.png', u, (0.5, 0.5), (0.48, 0.5), 1.0, 1.5)
        glints(fr, t, 136, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # Cada casa com o seu   [L10, L11] · ~57,6 a 69,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B7_povo_pilao.png', u, (0.5, 0.75), (0.5, 0.4), 1.4, 1.0)
        glints(fr, t, 137, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 8:  # O jovem e o horizonte   [L12] · ~71,0 a 74,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep13/anime80/arte/cenarios/B8_oxaguia_horizonte.png', u, (0.5, 0.45), (0.5, 0.5), 1.4, 1.0)
        particles(fr, t, 138, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

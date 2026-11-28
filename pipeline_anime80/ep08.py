# Ep. 8: A Criação, Parte 5: Exu, o mensageiro  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep08')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 5', 50, 'g'), ('EXU,', 66, 'w'), ('O MENSAGEIRO', 66, 'w')]
END = [('NA PARTE 6', 50, 'g'), ('OGUM E O FERRO', 66, 'w'), ('QUE ABRE CAMINHOS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # Do céu até a terra   [L01, L02] · ~0,0 a 13,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B1_caminho_longo.png', u, (0.5, 0.22), (0.5, 0.78), 1.05, 1.25)
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # A terra já tem gente   [L03] · ~14,8 a 22,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B2_aiye_aldeias.png', u, (0.4, 0.55), (0.55, 0.5), 1.15, 1.25)
        particles(fr, t, 81, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 2:  # Exu aparece   [L04, L05] · ~22,6 a 34,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B3_exu_poeira.png', u, (0.5, 0.42), (0.5, 0.38), 1.0, 1.3)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 82, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # Exu corre entre dois mundos   [L06] · ~34,6 a 40,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B4_corrente_luz.png', u, (0.3, 0.45), (0.7, 0.55), 1.2, 1.2)
        cel(fr, fr, celimg(ROOT + 'episodios/ep08/anime80/arte/cenarios/C_exu.png'), lerp(380, 560, u), 1700 - abs(math.sin(step12(t) * 3)) * 8, 1100)  # REVISAR posição
        particles(fr, t, 83, 24, (0, 0, W, H), rise=30, size=(2, 5))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O guardião da encruzilhada   [L07, L08] · ~41,0 a 51,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B5_encruzilhada.png', u, (0.45, 0.5), (0.58, 0.48), 1.1, 1.3)
        cel(fr, fr, celimg(ROOT + 'episodios/ep08/anime80/arte/cenarios/C_exu.png'), lerp(380, 560, u), 1700 - abs(math.sin(step12(t) * 3)) * 8, 1100)  # REVISAR posição
        particles(fr, t, 84, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # O ogó e as cores   [L09, L10] · ~51,7 a 63,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B6_ogo_close.png', u, (0.38, 0.76), (0.4, 0.55), 1.25, 1.25)
        glints(fr, t, 85, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # A mata cresce   [L11] · ~64,2 a 69,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B7_mata_fecha.png', u, (0.5, 0.5), (0.5, 0.5), 1.6, 1.0)
        particles(fr, t, 86, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # Quem abrirá passagem?   [L12] · ~71,3 a 75,2 s (estimado), depois cart
        fr = pan(ROOT + 'episodios/ep08/anime80/arte/cenarios/B8_exu_muro.png', u, (0.5, 0.5), (0.48, 0.4), 1.0, 1.25)
        particles(fr, t, 87, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

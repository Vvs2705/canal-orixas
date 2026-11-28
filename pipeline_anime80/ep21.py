# Ep. 21: Origens: Oxalufã na prisão de Xangô, Parte 1  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep21')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS · PARTE 1', 50, 'g'), ('OXALUFÃ NA', 66, 'w'), ('PRISÃO', 66, 'w'), ('DE XANGÔ', 66, 'w')]
END = [('NA PARTE 2', 50, 'g'), ('OXALUFÃ NA PRISÃO', 66, 'w'), ('DE XANGÔ', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O velho de branco na cela   [L01, L02] · ~0,0 a 12,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B1_cela_luz.png', u, (0.45, 0.31), (0.42, 0.46), 1.6, 1.15)
        glints(fr, t, 210, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 1:  # Partida   [L03, L04] · ~13,8 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B2_oxalufa_partida.png', u, (0.3, 0.5), (0.6, 0.5), 1.25, 1.05)
        glints(fr, t, 211, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # A estrada e a ajuda   [L05, L06] · ~27,6 a 36,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B3_estrada_ajuda.png', u, (0.3, 0.55), (0.55, 0.5), 1.05, 1.3)
        glints(fr, t, 212, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # A mancha de dendê   [L07] · ~37,0 a 42,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B4_mancha_dende.png', u, (0.35, 0.62), (0.38, 0.4), 1.0, 1.35)
        particles(fr, t, 213, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # O cavalo do rei   [L08, L09] · ~43,0 a 55,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B5_cavalo_guardas.png', u, (0.3, 0.55), (0.32, 0.5), 1.25, 1.15)
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O portão de Oyó   [L10] · ~55,4 a 60,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B6_portao_oyo.png', u, (0.45, 0.55), (0.5, 0.5), 1.4, 1.0)
        glints(fr, t, 215, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # A espera   [L11] · ~60,6 a 65,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B7_cela_sentado.png', u, (0.42, 0.6), (0.42, 0.45), 1.0, 1.3)
        glints(fr, t, 216, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 7:  # A cidade que ainda não sabe   [L12] · ~67,1 a 73,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep21/anime80/arte/cenarios/B8_cela_janela_oyo.png', u, (0.42, 0.6), (0.5, 0.3), 1.0, 1.45)
        particles(fr, t, 217, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

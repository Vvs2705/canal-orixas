# Ep. 28: A Criação, Parte 15: Oxum e a reunião dos orixás  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep28')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 15', 50, 'g'), ('OXUM E A REUNIÃO', 66, 'w'), ('DOS ORIXÁS', 66, 'w')]
END = [('NA PARTE 16', 50, 'g'), ('OXUMARÉ,', 66, 'w'), ('O ARCO-ÍRIS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A roda com um lugar vazio   [L01, L02] · ~0,0 a 12,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B1_clareira_roda.png', u, (0.3, 0.5), (0.6, 0.52), 1.15, 1.3)
        glints(fr, t, 280, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # Só uma mulher entre eles   [L03, L04] · ~14,3 a 24,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B2_orixas_chegam.png', u, (0.6, 0.5), (0.3, 0.52), 1.2, 1.4)
        glints(fr, t, 281, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[1] + 0.6, 2.0)
    elif i == 2:  # A roda se fecha e ela se afasta   [L05, L06] · ~25,0 a 35,8 s (estimad
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B3_roda_fecha.png', u, (0.3, 0.55), (0.4, 0.55), 1.3, 1.15)
        glints(fr, t, 282, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Sem água, nada dá certo   [L07, L08] · ~36,1 a 48,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B4_leito_seco.png', u, (0.4, 0.85), (0.55, 0.5), 1.4, 1.05)
        glints(fr, t, 283, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # A luz que está acima de tudo   [L09, L10] · ~48,5 a 58,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B5_orum_luz.png', u, (0.45, 0.6), (0.5, 0.38), 1.0, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 284, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Oxum entra na roda   [L11, L12] · ~58,4 a 68,3 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B6_oxum_entra.png', u, (0.4, 0.85), (0.45, 0.5), 1.4, 1.05)
        glints(fr, t, 285, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 6:  # O caminho de volta ao céu   [L13] · ~70,0 a 76,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep28/anime80/arte/cenarios/B7_rio_cheio_ceu.png', u, (0.5, 0.78), (0.5, 0.25), 1.2, 1.0)
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
        particles(fr, t, 286, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

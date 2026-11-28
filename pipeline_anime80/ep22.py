# Ep. 22: A Criação, Parte 12: Obá Kossô, o rei que não morreu  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep22')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('PARTE 12', 50, 'g'), ('OBÁ KOSSÔ,', 66, 'w'), ('O REI QUE', 66, 'w'), ('NÃO MORREU', 66, 'w')]
END = [('NA PARTE 13', 50, 'g'), ('IEMANJÁ,', 66, 'w'), ('A MÃE', 66, 'w'), ('DAS ÁGUAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # O palácio ao entardecer   [L01, L02] · ~0,0 a 13,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B1_palacio_entardecer.png', u, (0.45, 0.58), (0.45, 0.5), 1.4, 1.0)
        particles(fr, t, 220, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # O trono vazio   [L03, L04] · ~14,7 a 25,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B2_trono_vazio.png', u, (0.35, 0.62), (0.35, 0.55), 1.1, 1.25)
        glints(fr, t, 221, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # A mata e o chamado   [L05, L06] · ~25,4 a 36,6 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B3_mata_chamando.png', u, (0.4, 0.7), (0.5, 0.45), 1.0, 1.4)
        particles(fr, t, 222, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 3:  # O clarão   [L07] · ~37,0 a 42,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B4_clarao_copa.png', u, (0.5, 0.75), (0.45, 0.3), 1.0, 1.4)
        particles(fr, t, 223, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 4:  # A despedida do povo   [L08] · ~42,5 a 47,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B5_povo_cabeca_baixa.png', u, (0.38, 0.55), (0.38, 0.45), 1.05, 1.3)
        particles(fr, t, 224, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 5:  # Ele não morreu   [L09, L10] · ~48,1 a 58,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B6_amigo_olha_ceu.png', u, (0.42, 0.52), (0.5, 0.1), 1.2, 1.0)
        particles(fr, t, 225, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 6:  # Obá Kossô   [L11] · ~59,2 a 64,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B7_trovao_sobre_oyo.png', u, (0.45, 0.78), (0.5, 0.18), 1.0, 1.4)
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
        particles(fr, t, 226, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # O rei virou orixá   [L12] · ~65,8 a 74,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep22/anime80/arte/cenarios/B8_orum_terra_seca.png', u, (0.5, 0.22), (0.45, 0.65), 1.0, 1.4)
        particles(fr, t, 227, 18, (0, 0, W, H), rise=25, size=(2, 4))
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

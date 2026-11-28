# Ep. 48: A Criação, Parte 25: Os filhos de Oduduwa e os reinos iorubás  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep48')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12', 'L13']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L13']['fim'] + 0.4

TITLE = [('PARTE 25', 50, 'g'), ('OS FILHOS DE', 66, 'w'), ('ODUDUWA', 66, 'w'), ('E OS REINOS', 66, 'w'), ('IORUBÁS', 66, 'w')]
END = [('NA PARTE 26', 50, 'g'), ('A ESCOLHA', 66, 'w'), ('DAS CABEÇAS', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # De uma cidade, coroas para o mundo   [L01, L02] · ~0,0 a 13,0 s (estim
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B1_ife_coroas_luz.png', u, (0.5, 0.25), (0.5, 0.7), 1.0, 1.3)
        sweep(fr, t, CUTS[0] + 0.6, 2.0)
    elif i == 1:  # O rei envelhece em Ifé   [L03, L04] · ~14,7 a 27,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B2_oduduwa_idoso_filhos.png', u, (0.35, 0.38), (0.55, 0.38), 1.15, 1.2)
        glints(fr, t, 481, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 2:  # O mundo é grande demais   [L05] · ~28,0 a 33,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B3_portao_partida.png', u, (0.2, 0.6), (0.75, 0.6), 1.2, 1.2)
        sweep(fr, t, CUTS[2] + 0.6, 2.0)
    elif i == 3:  # A coroa de contas   [L06] · ~33,6 a 39,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B4_coroa_contas_close.png', u, (0.45, 0.45), (0.45, 0.42), 1.05, 1.2)
        glints(fr, t, 483, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 4:  # Para o oeste: Ketu   [L07] · ~40,0 a 44,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B5_mapa_relevo.png', u, (0.5, 0.5), (0.22, 0.5), 1.0, 1.4)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # Para o sul: Benin   [L08] · ~45,2 a 50,4 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B5_mapa_relevo.png', u, (0.22, 0.5), (0.4, 0.75), 1.4, 1.4)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Para o norte, e mais cidades   [L09, L10] · ~50,7 a 61,1 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B7_mapa_recua.png', u, (0.5, 0.35), (0.5, 0.55), 1.4, 1.0)
        glow_at(fr, W * 0.5, H * 0.42, 420, (255, 238, 190), 0.25 + 0.1 * math.sin(t * 2))
        sweep(fr, t, CUTS[6] + 0.6, 2.0)
    elif i == 7:  # O berço: Ifé   [L11, L12, L13] · ~62,8 a 80,0 s (estimado)
        fr = pan(ROOT + 'episodios/ep48/anime80/arte/cenarios/B8_ife_ponto_dourado.png', u, (0.5, 0.7), (0.5, 0.28), 1.3, 1.0)
        sweep(fr, t, CUTS[7] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

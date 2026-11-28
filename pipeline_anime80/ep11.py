# Ep. 11: Origens: Ogum, o ferreiro guerreiro  (gerado de decupagem_anime80.md por gen_ep.py; revisar)
import os, json, math, random
from animelib import *

ROOT = os.environ.get('ROOT', '/tmp/art/')
OUT = os.environ.get('OUT', '/tmp/ep11')
TEMPOS = json.load(open(os.environ.get('TEMPOS', OUT + '/tempos.json')))
F = TEMPOS['falas'] if 'falas' in TEMPOS else TEMPOS
TOTAL = float(TEMPOS.get('duracao_total', max(v['fim'] for v in F.values()) + 7.5))
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12']]
CUTS = cuts_from(TEMPOS, GROUPS) + [TOTAL]
FLASH = {}
CARTELA = F['L12']['fim'] + 0.4

TITLE = [('ORIGENS', 50, 'g'), ('OGUM, O', 66, 'w'), ('FERREIRO', 66, 'w'), ('GUERREIRO', 66, 'w')]
END = [('A SAGA DA CRIAÇÃO CONTINUA NA PARTE 7', 50, 'g'), ('O DIA EM QUE', 66, 'w'), ('O CÉU SE AFASTOU', 66, 'w'), ('DA TERRA', 66, 'w'), ('SIGA O CANAL', 44, 'g')]

def render(t):
    i, u = shot_of(CUTS, t)
    if i == 0:  # A forja que não apaga   [L01, L02] · ~0,0 a 13,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B1_forja_acesa.png', u, (0.5, 0.5), (0.42, 0.52), 1.0, 1.6)
        particles(fr, t, 110, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 1:  # Irê ao amanhecer   [L03] · ~15,6 a 20,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B2_ire_amanhecer.png', u, (0.5, 0.25), (0.35, 0.68), 1.0, 1.5)
        particles(fr, t, 111, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 2:  # O ferreiro e o martelo   [L04] · ~21,1 a 27,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B3_ogum_martelando.png', u, (0.48, 0.36), (0.5, 0.33), 1.45, 1.55)
        glints(fr, t, 112, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
    elif i == 3:  # Facão, enxada e lança prontos   [L05] · ~27,6 a 33,2 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B4_ferros_prontos.png', u, (0.3, 0.55), (0.62, 0.5), 1.1, 1.3)
        glints(fr, t, 113, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[3] + 0.6, 2.0)
    elif i == 4:  # O guerreiro de Irê   [L06] · ~33,6 a 37,9 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B5_ogum_ada.png', u, (0.5, 0.56), (0.5, 0.4), 1.12, 1.12)
        glints(fr, t, 114, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[4] + 0.6, 2.0)
    elif i == 5:  # O senhor do ferro, em azul-escuro   [L07, L08] · ~38,3 a 50,8 s (estim
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B6_ogum_forja_azul.png', u, (0.42, 0.5), (0.58, 0.48), 1.05, 1.3)
        glints(fr, t, 115, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        sweep(fr, t, CUTS[5] + 0.6, 2.0)
    elif i == 6:  # Mais silêncio que coroa   [L09] · ~51,2 a 56,8 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B7_rosto_coroa.png', u, (0.45, 0.45), (0.42, 0.38), 1.0, 1.35)
        particles(fr, t, 116, 18, (0, 0, W, H), rise=25, size=(2, 4))
    elif i == 7:  # O caminho para a mata   [L10, L11] · ~57,2 a 67,5 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B8_ogum_caminha.png', u, (0.5, 0.55), (0.5, 0.45), 1.0, 1.4)
        glints(fr, t, 117, 10, (W * 0.15, H * 0.25, W * 0.85, H * 0.7))
        god_rays(fr, t, W * 0.5, H * 0.14, 0.7)
    elif i == 8:  # A trilha ao fim do dia   [L12] · ~69,3 a 72,7 s (estimado)
        fr = pan(ROOT + 'episodios/ep11/anime80/arte/cenarios/B9_trilha_fim_dia.png', u, (0.5, 0.7), (0.5, 0.3), 1.3, 1.0)
        sweep(fr, t, CUTS[8] + 0.6, 2.0)
    title(fr, t, TITLE)
    endcard(fr, t, CARTELA, TOTAL, END)
    return fr

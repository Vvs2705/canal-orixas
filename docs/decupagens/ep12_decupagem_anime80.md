# Decupagem anime80 · Ep. 12, A Criação, Parte 7: O dia em que o céu se afastou da terra

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep12/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L03 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". O Orum é sempre uma massa de nuvens douradas e luz, nunca um lugar sombrio; quando "a luz esfria" (P5) ela vira lilás e azul-claro, sem escuridão.

## 1. Ficha do episódio
- Série: A Criação, Parte 7 (fecho do arco "O começo do mundo"). Título: "O dia em que o céu se afastou da terra". Duração estimada: ~78,8 s de fala + 7 s de cartela = ~86,2 s (alvo 1:10 a 1:30). 166 palavras.
- 8 planos (L01 a L03 formam um plano só, como no roteiro).
- Continuidade: segue o Ep. 10 (Parte 6, que fecha com o Orum "enorme e muito perto da terra", `ep10/.../B9_trilha_horizonte.png`): aqui o céu perto demais é o tema. O fim aponta para o Ep. 14 (Parte 8, Xangô em Oyó): a cidade de muros claros do P8 é a mesma Oyó, e a B7_estrada_oyo.png serve de referência de cenário para o Ep. 14. O Ep. 11 (Origens) é par paralelo, sem ligação visual direta.

```python
GROUPS = [['L01', 'L02', 'L03'], ['L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Humana de barro, mulher (P4; mãos e figurantes nos P2, P3, P5) | `episodios/ep06/anime80/arte/cenarios/C_mulher_barro.png` | CRIAR FOLHA (Ep. 6; ficha em `PERSONAGENS_ANIME80.md` 4.3). Mulher de ~30 anos, pele marrom-média, cabelo curto crespo rente, pano de algodão cru #D8C7A3 sob os braços e pano curto no ombro, sem adorno |
| Humano de barro, homem (P3, P5, figurantes) | `episodios/ep06/anime80/arte/cenarios/C_homem_barro.png` | CRIAR FOLHA (Ep. 6; 4.2): pano cru na cintura, peito nu, cabelo curto preto |
| Olodumarê (P6) | reuso de `ep01/anime80/arte/cenarios/B3_luz.png` | só luz (esfera dourada e raios), sem corpo, rosto, mãos ou voz desenhada |
| Orum e Aiyê | cenário | nuvens douradas macias e terra ocre e verde |

Se as folhas do Ep. 6 ainda não existirem, as pessoas ficam em silhueta e em mãos sem rosto (já é o que o roteiro pede nos P2 a P5); nada exige rosto.

## 3. Lista de imagens
Novas (7), em `episodios/ep12/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_orum_perto.png | P1 |
| B2_mao_toca_ceu.png | P2 |
| B3_colhendo_ceu.png | P3 |
| B4_mulher_barro.png | P4 |
| B5_pedacos_chao.png | P5 |
| B6_ceu_sobe.png | P7 |
| B7_estrada_oyo.png | P8 |
Reaproveitada: P6 = `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B3_luz.png` (a esfera de luz, já usada como Olodumarê no Ep. 5 e no Ep. 9). Referência de estilo opcional: `ep10/.../B9_trilha_horizonte.png` para o Orum perto.

## 4. Cartelas
- Abertura: "PARTE 7" (dourado, 50) + "O DIA EM QUE" / "O CÉU SE AFASTOU" / "DA TERRA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Aiyê" e "Orum" em L02, "Olodumarê" em L09, "Oyó" em L12.
- Final: "NA PARTE 8" / "XANGÔ, O REI DE OYÓ" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, Céu ao alcance da mão   [L01, L02, L03] · ~0,0 a 19,8 s (estimado)
Intenção: sentir um mundo apertado: o Orum quase encostado na terra.
Narração: L01 "Houve um tempo em que o céu ficava ao alcance da mão." L02 "Embaixo ficava a terra, o Aiyê, e o Orum pairava tão perto que quase a tocava." L03 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_orum_perto.png
Prompt da imagem: Vista lateral muito larga e vertical. Embaixo, uma faixa de terra (Aiyê) em ocre e verde-musgo com capim, poucas árvores baixas e casinhas redondas de barro minúsculas, com fios de fumaça. Logo acima, o Orum: uma massa de nuvens douradas e macias que desce tão perto que quase toca as copas das árvores, deixando só uma fresta fina de céu azul-claro entre ele e a terra; raios de luz dourada. Pessoas minúsculas em silhueta, em pé na terra, olhando para cima e esticando os braços. Nenhuma figura no céu (Olodumarê não aparece). Terra centro-esquerda (y 1000 a 1400), nuvens em cima; canto inferior direito: capim calmo. [ESTILO]. Sem personagens nomeados.
Câmera (código): aproximação lateral lenta: (0,35, 0,5, zoom 1,0) → (0,55, 0,52, zoom 1,5), ease in-out, 19,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; glow dourado das nuvens; raios (rays_layer); partículas de poeira dourada descendo bem devagar; legendas douradas em L02.
Som: vento suave e brilho leve (ambiente do Orum dos eps. 1 a 5); sino quando o título entra; aldeia ao longe.
Continuidade: o mesmo Orum dourado dos Ep. 1 a 5 e o céu perto demais do fim do Ep. 10.
Corte: fusão curta para o P2 (virada de cenário após a pausa longa de L03).
Regras: Olodumarê só luz (ainda nem aparece); visual luminoso. Ok.

### P02, A mão que toca o céu   [L04] · ~21,6 a 26,4 s (estimado)
Intenção: o gesto simples e encantado: tocar o céu como quem toca algodão.
Narração: L04 "Numa das versões, bastava esticar o braço para tocar o céu."
Imagem: NOVA B2_mao_toca_ceu.png
Prompt da imagem: Close vertical: uma mão marrom-escura, sem adornos (pessoa comum do povo), vinda de baixo à esquerda, de braço esticado, toca com a ponta dos dedos a borda de uma nuvem dourada e macia que cede como massa de pão ou algodão, com um brilho dourado no ponto do toque. Fundo: céu dourado e rosa-claro com raios suaves. A mão e o toque ficam no centro-esquerda (y 500 a 900). Canto inferior direito: nuvem calma. [ESTILO]. Sem rosto, sem outras figuras.
Câmera (código): sobe devagar sobre o braço até os dedos: (0,4, 0,7, zoom 1,1) → (0,5, 0,4, zoom 1,4), ease in-out, 4,8 s.
Cel: nenhum.
Luz e efeitos: glow dourado no toque que cresce; glints nas bordas da nuvem; partículas douradas.
Som: toque suave e macio, sino cristalino curto, vento.
Continuidade: a mão do P2 é de uma pessoa do povo (C_homem_barro): o mesmo povo dos P3 a P5.
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P03, Pedaços de céu para comer   [L05, L06] · ~26,7 a 38,8 s (estimado)
Intenção: abundância e gosto bom: cada um pega só o que precisa.
Narração: L05 "Dizem que ele tinha gosto bom, e as pessoas tiravam pedaços para comer." L06 "No começo, cada um pegava só o que precisava, e o céu continuava inteiro."
Imagem: NOVA B3_colhendo_ceu.png
Prompt da imagem: Plano médio e caloroso: duas ou três pessoas do povo (um homem e uma mulher de algodão cru #D8C7A3), da cintura para cima, de perfil no centro-esquerda, esticando o braço para o céu baixo e puxando cada uma um pedacinho de nuvem dourada e macia, levando à boca com ar de alegria simples (gesto cotidiano, como comer um pão). Cada um pega só um pedaço pequeno. Ao fundo o céu continua inteiro, liso e luminoso. Rostos no terço de cima (y 400 a 800). Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: homem → C_homem_barro.png; mulher → C_mulher_barro.png.
Câmera (código): acompanha as mãos em L05: (0,3, 0,45, zoom 1,2) → (0,6, 0,4, zoom 1,3); em L06 recua e revela o céu inteiro: → (0,5, 0,5, zoom 1,0); ease in-out, 12,1 s no total.
Cel: nenhum.
Luz e efeitos: partículas de açúcar dourado nos pedaços; glints; glow quente.
Som: risadas baixas sem voz articulada, mastigar macio, sino leve em L05; calma em L06.
Continuidade: as pessoas do P2 em grupo; o céu inteiro aqui é o que o P5 vai rasgar.
Corte: seco.
Regras: comer é cotidiano, nunca oferenda nem rito; luminoso. Ok.

### P04, A mulher e a mancha de barro   [L07] · ~39,2 a 45,7 s (estimado)
Intenção: o primeiro descuido: um gesto pequeno que deixa marca.
Narração: L07 "Até que uma mulher, com as mãos sujas de barro, limpou os dedos no céu."
Imagem: NOVA B4_mulher_barro.png
Prompt da imagem: Plano médio de uma mulher do povo em contraluz dourado, no centro-esquerda, braço erguido, limpando os dedos sujos de barro no céu: uma mancha marrom-terra fica numa nuvem dourada (a mancha bem visível, mas marrom, nunca preta). Contorno de luz dourada em volta dos cabelos e panos, rosto em penumbra suave mas ainda legível e sereno, sem malícia. Pano de algodão cru sob os braços e pano curto no ombro, cabelo curto rente. Rosto entre y 400 e 800. Canto inferior direito: capim e céu calmos. [ESTILO]. Referências ligadas: mulher → C_mulher_barro.png.
Câmera (código): empurra para a mancha: (0,45, 0,55, zoom 1,1) → (0,5, 0,42, zoom 1,4), ease in-out, 6,5 s.
Cel: nenhum.
Luz e efeitos: contra-luz (glow dourado atrás); a mancha marrom surge em fade; poeira dourada; leve esfriamento no final do plano.
Som: fricção suave de dedos na nuvem, um "hm" de nota desafinada leve (não assustadora).
Continuidade: a mulher do P4 é a mesma pessoa do P3 (mesmo pano cru); a mancha aparece de novo no P5.
Corte: seco.
Regras: sem culpa nem castigo desenhados; luminoso. Ok.

### P05, O resto no chão   [L08] · ~46,0 a 51,7 s (estimado)
Intenção: o excesso: pegar demais e desperdiçar, sem raiva, só tristeza leve.
Narração: L08 "Depois dela, outros pegaram mais do que podiam comer e desperdiçaram o resto."
Imagem: NOVA B5_pedacos_chao.png
Prompt da imagem: Chão de terra e capim coberto de pedaços amassados de nuvem dourada, caídos e espalhados, alguns pisados, outros largados pela metade; ao fundo, três pessoas do povo de costas, jogando mais restos no chão. A luz esfria: o dourado dá lugar a lilás e azul-claro, mas o quadro continua claro, sem escuridão. O céu no alto continua, com uma mancha marrom. Restos no centro-esquerda, pessoas no terço superior (y 500 a 900). Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: pessoas → C_homem_barro.png e C_mulher_barro.png, de costas.
Câmera (código): sobe de leve (tilt): (0,5, 0,68, zoom 1,1) → (0,5, 0,46, zoom 1,25), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: filtro azul-lilás gradual (a luz esfria) sobre a imagem em código; partículas douradas indo embora; sem tremida.
Som: baque macio dos pedaços caindo, um som de mais e mais, vento mais fresco.
Continuidade: o céu com a mancha do P4; mesma terra do P1.
Corte: seco.
Regras: sem violência; luz fria, mas nunca escura. Ok.

### P06, Olodumarê viu tudo   [L09] · ~52,0 a 56,4 s (estimado)
Intenção: a presença que não se vê: só luz, só atenção.
Narração: L09 "Olodumarê, que é luz e não tem rosto, viu tudo."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B3_luz.png` (esfera de luz com raios sobre nuvens douradas)
Câmera (código): de baixo para cima, olhando a esfera: (0,5, 0,78, zoom 1,0) → (0,5, 0,3, zoom 1,4), ease in-out, 4,3 s.
Cel: nenhum.
Luz e efeitos: pulsação do glow da esfera (código, ~1 Hz); raios finos descendo (rays_layer); partículas douradas; sem rosto, sem forma.
Som: nota longa e quente, sino baixo ao pulsar; silêncio breve antes do P7.
Continuidade: mesma esfera de luz do Ep. 1, 5 e 9; o céu do P5 volta a ficar dourado.
Corte: seco.
Regras: Olodumarê só luz, sem rosto, corpo, mãos ou voz. Ok.

### P07, O céu sobe   [L10, L11] · ~56,7 a 70,1 s (estimado)
Intenção: o grande momento: o céu sobe até onde nenhuma mão alcança; a terra aprende cuidado.
Narração: L10 "Então ele ergueu o céu, bem alto, até onde nenhuma mão alcança." L11 "Desde esse dia, o céu é distante, e a terra aprendeu a ter cuidado com o que recebe."
Imagem: NOVA B6_ceu_sobe.png
Prompt da imagem: Imagem vertical muito alta, para travelling. No alto, o Orum inteiro (massa de nuvens douradas com luz e raios) subindo e se afastando, grande e distante. No meio, uma faixa longa de céu azul-claro aberta entre ele e a terra. Embaixo, à esquerda, a terra (Aiyê) já pequena, em ocre e verde, com figuras minúsculas de pessoas olhando para cima, braços baixos. Poeira dourada subindo em faixas. Terra centro-esquerda, canto inferior direito: capim calmo. [ESTILO]. Sem personagens nomeados, Olodumarê só luz (nenhuma figura).
Câmera (código): travelling vertical subindo com o céu: (0,5, 0,78, zoom 1,2) → (0,5, 0,28, zoom 1,0), ease in-out, 13,4 s; depois estabiliza em L11.
Cel: nenhum.
Luz e efeitos: poeira dourada subindo (partículas, velocidade maior no começo); glow dourado do Orum; raios; sweep de luz de baixo para cima; flash branco curto ao fim de L10.
Som: vento ascendente, nota que sobe e fica suspensa, um sino distante ao parar; depois quase silêncio em L11.
Continuidade: o Orum do P1, agora lá em cima; a terra do P1, pequena.
Corte: seco.
Regras: Olodumarê só luz; luminoso. Ok.

### P08, A estrada para Oyó   [L12] · ~71,9 a 78,8 s (estimado)
Intenção: o mundo fica de pé sozinho; a promessa de reis e a cidade que virá.
Narração: L12 "Com o céu longe, a terra precisaria de reis para governá-la. Um deles viria de Oyó."
Imagem: NOVA B7_estrada_oyo.png
Prompt da imagem: Aiyê ao amanhecer, plano aberto vertical: campo verde-dourado, uma estrada de terra clara sinuosa vindo do canto inferior esquerdo e subindo ao centro, até uma cidade de muros claros e telhados de palha sobre um planalto suave, com um palácio de telhado alto e fios de fumaça (Oyó). Pessoas minúsculas na estrada. O céu agora está alto e distante: azul com nuvens douradas bem acima. Cidade no centro-esquerda (y 600 a 900); canto inferior direito: capim calmo. [ESTILO]. Sem personagens em close.
Câmera (código): recua em fecho: (0,45, 0,5, zoom 1,5) → (0,5, 0,5, zoom 1,0), ease in-out, 7,0 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow dourado do amanhecer sobre os muros; partículas de pólen; legenda dourada "Oyó" em L12; fade suave para dourado na cartela.
Som: pássaros de manhã, vento leve; nota de esperança suspensa; silêncio na cartela.
Continuidade: fecha a Parte 7; ponte para o Ep. 14 (Oyó). A cidade deste plano é a referência de cenário do Ep. 14.
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

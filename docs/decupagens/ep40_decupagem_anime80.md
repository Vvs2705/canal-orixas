# Decupagem anime80 · Ep. 40, A Criação, Parte 21: O vento que revelou Omolu

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep40/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas: depois de L02 e antes de L12, como nos outros episódios, já que o roteiro não marca pausa própria); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de revelação e de luz: o "o que havia por baixo" é luz, nunca rosto, nunca corpo, nunca marca. Omolu fica sempre coberto de palha (o rosto sob a palha é a iconografia dele); quando o vento levanta a palha, o que aparece embaixo é só claridade dourada, quente como o sol da manhã, que enche o salão. Nenhuma ferida, nenhuma pele doente, nenhum tom de doença como castigo ou nojo: o sentido é "Omolu é luz, e a luz cura". Oyá sopra com calma (sem fúria, sem golpe); alfanje só em repouso, ponta para baixo, e eruexim só como adereço. "Sombra" e "escuro" do roteiro (L08, "onde todos esperavam sombra") vira luz pérola e dourada; a "visitante fria" do fim (L12) é só uma brisa fria, de luz azul-pérola suave, que entra pela porta, sem figura, sem rosto e sem nada que lembre morte (a morte só aparece como tema na Parte 22).

## 1. Ficha do episódio
- Série: A Criação, Parte 21 (arco "A palha e o vento"). Título: "O vento que revelou Omolu". Duração estimada: ~72,7 s de fala + 7 s de cartela = ~79,7 s (alvo 1:10 a 1:30), estimada. 152 palavras, 12 falas.
- 8 planos, os mesmos do roteiro (P1 a P8), um por grupo de falas. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: A Criação contínua, Parte 21, depois da Parte 20 (Ep. 38, Omolu e a palha na festa: o mesmo salão dourado, a mesma palha e o mesmo Omolu) e do Origens do Ep. 39 (Omolu, o filho que Iemanjá criou). O vento é o de Oyá do Ep. 36 (a mesma forma de soprar). Abre a Parte 22 (Ibejis) com o gancho da brisa fria.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Omolu com palha (P1, P2 ao fundo, P4 ao fundo, P5, P6, P7) | `episodios/ep36/anime80/arte/cenarios/C_omolu.png` | CRIAR FOLHA no Ep. 36 (ficha 4.22 do `PERSONAGENS_ANIME80.md`; primeiro uso, vulto no P9): filá e azê de palha da costa clara `#C9A66B` do alto da cabeça aos pés (franja caindo até o chão), rosto totalmente oculto, braços de pele marrom-escura lisa à mostra, faixa vermelha `#A3242A`, pulseiras de contas pretas, vermelhas e brancas, xaxará na mão direita em repouso, descalço, ombros caídos, cabeça baixa. Nunca rosto, nunca marcas, nunca ferida |
| Oyá (P3, P4, P7 pequena) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA no Ep. 16 (ficha 4.10): mulher de ~32 anos, alta, forte, pele marrom-escura, SEM chifres, ojá coral `#C8442F` sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom `#6B3A2A`, capa marrom ao vento, braçadeiras de cobre, contas coral e marrons, alfanje na mão direita (ponta para baixo, em repouso), eruexim na esquerda junto ao ombro. Aqui sempre calma e firme |
| Orixás da festa em silhueta (P1, P2, P3, P7, P8) | refs de cor: `C_obatala.png` (Obatalá, branco, ficha 3.1), `ep19/.../C_oxum.png` (amarelo-ouro), `ep10/.../C_ogum.png` (azul-escuro), `ep24/.../C_iemanja.png` (azul-claro), `ep14/.../C_xango.png` (vermelho e branco, sem marcas), `ep34/.../C_ossaim.png` (verde-mata) | só COR e contorno, pequenos, sem armas à vista; no P2 e P7 rostos pequenos e curiosos ou maravilhados, sem close |
Sem Ogum em primeiro plano, sem Nanã, sem Iemanjá em cena (só a cor), sem Olodumarê (a luz de Omolu é só luz, não é Olodumarê), sem rito, sem Ifá.

## 3. Lista de imagens
Novas (8), em `episodios/ep40/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_salao_omolu_canto.png | P01 |
| B2_orixas_olham_curiosos.png | P02 |
| B3_oya_entra_salao.png | P03 |
| B4_oya_sopra_costas.png | P04 |
| B5_palha_se_levanta.png | P05 |
| B6_luz_sob_a_palha.png | P06 |
| B7_orixas_banhados_luz.png | P07 |
| B8_brisa_fria_porta.png | P08 |
Reaproveitadas: nenhuma imagem pronta serve (o salão do Ep. 38 está cheio e em outro momento; aqui o salão é o mesmo, mas visto em outros ângulos e cenas). Referência de cenário ligada: `ep38/.../B1_salao_orum_chegam.png` e `ep38/.../B8_omolu_entra_festa.png` (o mesmo salão, as mesmas colunas e a mesma porta) em todos os planos; `B1_salao_omolu_canto.png` nos P2 a P8. Folhas a gerar antes das cenas: `C_omolu.png` (Ep. 36), `C_oya.png` (Ep. 16).

## 4. Cartelas
- Abertura: "PARTE 21" (dourado, 50) + "O VENTO QUE" / "REVELOU" / "OMOLU" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Omolu" em L01; "Oyá" em L05.
- Final: "NA PARTE 22" / "OS IBEJIS E A MORTE" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (ver nota 3 sobre a palavra "morte" na cartela).

---

### P01, Omolu num canto, quieto   [L01, L02] · ~0,0 a 14,3 s (estimado)
Intenção: Abrir na festa dourada, mas com o olhar no canto: Omolu quieto, de cabeça baixa, coberto de palha, entre os que riem.
Narração: L01 "Na festa dos orixás, Omolu ficou num canto, coberto de palha, quieto e de cabeça baixa." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_salao_omolu_canto.png
Prompt da imagem: Grande salão de colunas altas e arcos claros, em luz dourada e rosa quente, plano geral vertical, câmera parada: no centro e ao fundo, o salão cheio de pequenas silhuetas coloridas de orixás conversando e rindo (branco, amarelo-ouro, azul-escuro, azul-claro, vermelho e branco, coral e marrom, verde-mata), folhas brilhantes em guirlandas entre as colunas, lamparinas de luz dourada flutuando; no primeiro plano à esquerda, perto de uma coluna, num canto do salão, parado e quieto, Omolu de corpo inteiro e de frente em três quartos, coberto da cabeça aos pés por palha da costa clara cor de palha `#C9A66B` em franjas até o chão, o rosto oculto pela palha e a cabeça baixa, os ombros levemente caídos, só os braços lisos de pele marrom-escura e os pés descalços à mostra, o xaxará em repouso na mão direita; a luz dourada do salão faz a palha brilhar; pétalas e poeira dourada. Omolu entre y 480 e 1250, cabeça entre y 480 e 750 (centro-esquerda, x 150 a 500); festa entre y 650 e 1050. Canto inferior direito: lajes do chão e luz calmas. [ESTILO]. Referências ligadas: Omolu → C_omolu.png; cenário ← `ep38/.../B1_salao_orum_chegam.png`. Sem rosto de Omolu, sem pele marcada, sem rito, sem escuro.
Câmera (código): quase parada, só respiração lenta: (0,4, 0,55, zoom 1,05) → (0,4, 0,52, zoom 1,12), ease in-out, 14,3 s; sem tremida.
Cel: opcional, Omolu (recorte, `C_omolu.png`) com respiração lenta de 1 px a 12 fps e franjas em seno mínimo.
Luz e efeitos: título de abertura nos primeiros 4 s; legenda dourada "Omolu" em L01; lamparinas piscando; folhas e pétalas caindo; sweep dourado nas colunas; poeira dourada; silhuetas com balanço leve de riso.
Som: a festa ao fundo, calorosa mas um pouco abafada: vozes, risos, música suave (flauta e cordas, sem batuque); um sino quando o título entra; uma nota grave de ternura perto dele.
Continuidade: o salão e a palha do Ep. 38 (P7 e P8); Omolu já não está na porta, está no canto; leva ao P2.
Corte: seco (a pausa longa vem antes de L03).
Regras: Omolu digno, rosto sob a palha, sem marcas à mostra, sem tom de doença; festa sem rito; luminoso. Ok.

### P02, O que há por baixo?   [L03, L04] · ~16,0 a 25,1 s (estimado)
Intenção: A curiosidade: ninguém viu o rosto dele; os orixás olham, e a pergunta fica no ar.
Narração: L03 "Numa das versões, ninguém tinha visto o rosto dele." L04 "Os orixás olhavam e se perguntavam o que havia por baixo."
Imagem: NOVA B2_orixas_olham_curiosos.png
Prompt da imagem: O mesmo salão dourado visto de uma altura ligeiramente menor, plano geral médio vertical: no centro do quadro, mais ao fundo, numa fila solta de meia-roda, uns oito orixás de corpo inteiro e pequenos, todos de pé e com o rosto voltado para a direita, para o canto onde Omolu está quieto e minúsculo, coberto de palha; cada um em sua cor (branco de Obatalá com o opaxorô em repouso, amarelo-ouro, azul-escuro, azul-claro, vermelho e branco, verde-mata), em posturas curiosas e respeitosas, uma mão ao queixo, a cabeça levemente inclinada, alguns cochichando, expressões de interrogação gentil (sem desprezo, sem medo, sem nojo), os rostos pequenos e sem close; ao fundo à direita, bem pequeno, Omolu de palha parado perto da coluna, de cabeça baixa; folhas brilhantes em guirlandas, lamparinas, poeira dourada. Orixás entre y 650 e 1100, rostos pequenos entre y 650 e 800; Omolu entre y 750 e 1100 à direita, fora da janela de Libras (pés até y 1150). Canto inferior direito: lajes e luz calmas. [ESTILO]. Referências ligadas: cores ← C_obatala.png, C_oxum.png, C_ogum.png, C_iemanja.png, C_xango.png, C_ossaim.png; Omolu → C_omolu.png (pequeno, ao fundo); cenário ← B1_salao_omolu_canto.png. Sem rosto de Omolu, sem desprezo, sem armas, sem rito.
Câmera (código): plano aberto que passa devagar pelos orixás, da esquerda para a direita, sem close: (0,25, 0,55, zoom 1,1) → (0,7, 0,55, zoom 1,2), ease in-out, 9,1 s; sem tremida.
Cel: opcional, quatro ou cinco silhuetas de orixás (recortes) com balanço leve de cabeça (2 px a 12 fps), inclinando-se para Omolu.
Luz e efeitos: sweep dourado seguindo o olhar deles; lamparinas e glints; folhas caindo; poeira dourada; um brilho muito suave sobre a palha de Omolu a cada pergunta (L04).
Som: a festa abaixa de volume, cochichos curiosos e respeitosos, um silêncio de espera; música em suspensão, uma nota de pergunta.
Continuidade: o salão do P1; os olhares dos orixás levam à entrada de Oyá no P3; Omolu à direita é o do P1.
Corte: seco.
Regras: curiosidade gentil, nunca nojo ou desprezo; sem rosto; sem rito. Ok.

### P03, Oyá entra no salão   [L05] · ~25,4 a 29,8 s (estimado)
Intenção: A chegada do vento: Oyá, a senhora dos ventos, caminha pelo salão com calma e decisão.
Narração: L05 "Então Oyá, a senhora dos ventos, caminhou até o salão."
Imagem: NOVA B3_oya_entra_salao.png
Prompt da imagem: Plano médio-geral vertical, no limiar da grande porta de arco do salão dourado, ao fim de tarde: no centro-esquerda, vista de frente em três quartos e entrando no salão, Oyá de corpo inteiro, mulher alta e forte de pele marrom-escura, SEM chifres, ojá coral `#C8442F` sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia ampla em camadas coral e marrom, capa marrom levantada por uma brisa que vem com ela, braçadeiras de cobre, contas coral e marrons, descalça, o alfanje na mão direita com a ponta para baixo e o eruexim na esquerda junto ao ombro, os dois em repouso, passo largo e queixo erguido, expressão calma e decidida, olhando para o fundo do salão onde está Omolu; a porta atrás dela deixa entrar a luz dourada e uma corrente de vento visível em linhas finas de luz coral e dourada; do lado de dentro, as silhuetas coloridas dos orixás se voltando para ela; folhas e pétalas levantadas pelo vento. Oyá entre y 450 e 1200, rosto entre y 450 e 750. Canto inferior direito: lajes do chão calmas. [ESTILO]. Referências ligadas: Oyá → C_oya.png; cenário ← `ep38/.../B1_salao_orum_chegam.png`. Sem fúria, sem arma em ação, sem rito, sem escuro.
Câmera (código): segue Oyá de frente, recuando devagar: (0,4, 0,5, zoom 1,2) → (0,45, 0,52, zoom 1,05), ease in-out, 4,4 s; balanço de passo (2 px).
Cel: opcional, Oyá (recorte, `C_oya.png`) andando para o centro a 12 fps, com capa e saia em seno.
Luz e efeitos: legenda dourada "Oyá" em L05; linhas finas de vento coral e dourado em partículas; folhas e pétalas voando; capa em seno; sweep dourado; glints no cobre.
Som: vento fino que entra pela porta, passos firmes e o tilintar leve do cobre; a festa se aquieta; música do tema do vento (a do Ep. 36), acolhedora.
Continuidade: a Oyá do Ep. 36; a porta é a do Ep. 38; leva ao P4 (ela de costas, diante de Omolu).
Corte: seco.
Regras: Oyá calma, armas em repouso; sem rito; luminoso. Ok.

### P04, Oyá respira fundo e sopra   [L06] · ~30,1 a 37,5 s (estimado)
Intenção: O sopro: devagar no início, mais forte depois, até a brisa virar vento. A câmera fica atrás dela, e a palha de Omolu começa a tremer ao fundo.
Narração: L06 "Ela respirou fundo e soprou, devagar no início e depois mais forte, até a brisa virar vento."
Imagem: NOVA B4_oya_sopra_costas.png
Prompt da imagem: Câmera por trás de Oyá, ao nível do ombro, dentro do salão dourado, plano médio-geral vertical: em primeiro plano à esquerda, Oyá de costas e três quartos, mulher alta e forte, ojá coral sob a coroa de cobre com chorão coral fino e translúcido (olhos legíveis) esvoaçando, capa marrom levantada, ombros abertos e queixo erguido, a cabeça um pouco virada para a direita, o peito cheio de ar; das costas dela sai uma corrente larga de vento em linhas curvas de luz coral e dourada que atravessa o salão em direção ao canto onde Omolu está parado de palha; ao fundo, no centro-direita, Omolu de corpo inteiro e pequeno, coberto de palha, com as franjas começando a tremer e a se mover; em volta, as silhuetas coloridas dos orixás com as roupas e o cabelo ao vento, olhando; folhas, pétalas e poeira dourada voando; a luz dourada do salão, a mesma de antes. Oyá entre y 450 e 1200, cabeça entre y 450 e 750; Omolu entre y 700 e 1100 à direita, pés até y 1150. Canto inferior direito: lajes do chão calmas. [ESTILO]. Referências ligadas: Oyá → C_oya.png (de costas); Omolu → C_omolu.png (pequeno); cenário ← `ep38/.../B8_omolu_entra_festa.png`. Sem arma em ação, sem fúria, sem rito, sem escuro.
Câmera (código): fica atrás de Oyá, empurrando devagar na direção de Omolu, com vento crescendo: (0,3, 0,55, zoom 1,1) → (0,5, 0,55, zoom 1,3), ease in-out, 7,4 s; tremida leve de vento (1 a 3 px) só na segunda metade.
Cel: opcional, Oyá (recorte, `C_oya.png`, de costas) com capa e ojá em seno que cresce; as franjas de palha de Omolu em seno que cresce, em recorte separado.
Luz e efeitos: linhas de vento em partículas, devagar e depois fortes; folhas e pétalas voando; capa, ojá e palha em seno crescente; poeira dourada em espiral; sweep dourado.
Som: inspiração longa e grave (respiração musical), um sopro que cresce e vira vento de verdade, folhas e franjas se agitando; música sobe em tensão suave e acolhedora.
Continuidade: a Oyá do P3, de costas; a palha de Omolu que treme leva ao P5.
Corte: seco.
Regras: sopro calmo, sem fúria, armas em repouso; sem rito; luminoso. Ok.

### P05, A palha se levanta, fio a fio   [L07] · ~37,8 a 43,1 s (estimado)
Intenção: O momento mágico: cada fio de palha se solta, se ergue e flutua, em câmera lenta, e por baixo começa a aparecer claridade.
Narração: L07 "A palha começou a tremer e a se levantar, fio a fio."
Imagem: NOVA B5_palha_se_levanta.png
Prompt da imagem: Plano médio vertical, câmera na altura do peito, no salão dourado: no centro-esquerda, Omolu de corpo inteiro e de frente em três quartos, imóvel e firme, de braços junto ao corpo, o xaxará em repouso na mão direita, os fios de palha da costa clara cor de palha dourada se soltando e se erguendo do corpo e da cabeça, um a um, em curvas longas e leves, flutuando para a esquerda e para o alto levados pelo vento, a franja do capuz de palha começando a se abrir só um pouco e, por baixo, no lugar do rosto e do corpo, apenas uma claridade dourada e branca suave, sem forma, sem traços, sem pele, sem rosto, como luz do sol da manhã escapando; ao redor, os fios de palha brilham em dourado claro, as folhas e as pétalas giram; ao fundo, desfocadas, as silhuetas coloridas dos orixás, parados. Omolu entre y 400 e 1200, cabeça entre y 420 e 700. Canto inferior direito: lajes do chão e vento calmos. [ESTILO]. Referências ligadas: Omolu → C_omolu.png (só silhueta e palha); cenário ← B1_salao_omolu_canto.png. Sem rosto, sem corpo à mostra, sem marcas, sem ferida, sem rito, sem escuro.
Câmera (código): câmera lenta, aproxima muito devagar: (0,4, 0,5, zoom 1,1) → (0,4, 0,47, zoom 1,35), ease in-out, 5,3 s; sem tremida.
Cel: opcional, fios de palha (recortes) subindo e girando em câmera lenta a 12 fps; a claridade por baixo cresce de 10% a 50% de alpha.
Luz e efeitos: partículas de fios de palha claros subindo em espiral lenta; glints dourados; glow dourado e branco que cresce dentro da palha; poeira; sweep dourado.
Som: vento forte mas macio, o farfalhar longo da palha se soltando, fio a fio; um tilintar fino de luz; música sobe em maravilha.
Continuidade: a palha do P4 treme e agora se levanta; o glow cresce até o P6.
Corte: seco (fusão curta de luz dourada para o P6).
Regras: só palha e luz; nenhum corpo à mostra, nenhuma pele marcada, rosto nunca; sem rito; luminoso. Ok.

### P06, A luz que nasce por baixo da palha   [L08, L09] · ~43,4 a 54,2 s (estimado)
Intenção: A revelação: onde todos esperavam sombra, nasce uma luz quente como o sol da manhã, que enche o salão inteiro.
Narração: L08 "Por baixo dela, onde todos esperavam sombra, apareceu um brilho." L09 "Era uma luz quente, como o sol da manhã, e encheu o salão inteiro."
Imagem: NOVA B6_luz_sob_a_palha.png
Prompt da imagem: Plano médio-geral vertical, no centro do salão dourado, frontal: no centro-esquerda, a figura de Omolu feita só de luz dentro da palha: um grande feixe de luz dourada e branca, quente como o sol da manhã, no formato do corpo dele e saindo por baixo e por cima da palha da costa clara, que se abre em franjas como pétalas ao redor, ao vento, o capuz de palha erguido e aberto como uma coroa de fios; nenhuma pele, nenhum rosto, nenhum traço, só claridade; da luz saem raios longos e suaves que atravessam o salão inteiro, iluminando as colunas, as guirlandas de folhas e as silhuetas coloridas dos orixás, que erguem o rosto para a luz, pequenos, em maravilha; flares de sol dourado, partículas de luz, folhas e pétalas brilhando; tudo em dourado quente e branco, nenhum canto escuro. Figura de luz entre y 400 e 1200, centro em y 700. Canto inferior direito: lajes e raios calmos. [ESTILO]. Referências ligadas: Omolu → C_omolu.png (só a palha e o contorno); cenário ← B1_salao_omolu_canto.png. Sem rosto, sem corpo à mostra, sem marcas, sem sombra, sem Olodumarê desenhado como corpo (só luz), sem rito.
Câmera (código): aproxima devagar da luz: (0,4, 0,55, zoom 1,0) → (0,42, 0,5, zoom 1,4), ease in-out, 10,8 s; sem tremida.
Cel: opcional, a palha em recortes se abrindo e balançando a 12 fps ao redor de um glow central.
Luz e efeitos: rays_layer forte saindo do glow dourado e branco; glow que pulsa devagar e cresce; flares e partículas de luz; as silhuetas dos orixás ganham contorno dourado; flash branco-dourado curto ao início de L09.
Som: o vento acalma de repente, um silêncio cheio; um acorde de órgão suave e quente que cresce, um tilintar de sinos, o canto de pássaros de manhã como "sol nascendo"; música em maravilha.
Continuidade: o glow do P5 vira o centro do plano; a luz que enche o salão leva ao P7.
Corte: seco (ou fusão de luz branco-dourada).
Regras: a luz é de Omolu, não de Olodumarê; só luz, sem rosto e sem corpo; luminoso. Ok.

### P07, Todos imóveis, banhados de luz   [L10, L11] · ~54,6 a 64,0 s (estimado)
Intenção: O reconhecimento: ninguém fala, só claridade; todos entendem que Omolu é luz, e que a luz cura.
Narração: L10 "Ninguém falou. Nenhuma marca se via, nenhum rosto, só claridade." L11 "Naquele instante, todos entenderam: Omolu era luz, e a luz cura."
Imagem: NOVA B7_orixas_banhados_luz.png
Prompt da imagem: Plano geral vertical do salão dourado inteiro, visto do fundo, banhado de luz dourada e branca: no centro-esquerda, bem pequeno e brilhando, Omolu de palha aberta em franjas de luz, a claridade dourada saindo dele em raios longos; à volta, em meia-roda e imóveis, uns oito orixás de corpo inteiro, pequenos, com o rosto erguido, os olhos abertos em maravilha, as mãos soltas ao lado do corpo, os contornos de cada um iluminados em dourado, cada um em sua cor (branco de Obatalá com o opaxorô, amarelo-ouro, azul-escuro, azul-claro, vermelho e branco, verde-mata, coral e marrom de Oyá com o ojá e a coroa de cobre), todos em paz e respeito, sem armas à vista; Oyá um pouco à frente, a capa ainda levantada pelo vento que se acalma; folhas e pétalas suspensas no ar, como paradas; o salão inteiro em dourado e branco. Orixás entre y 650 e 1100, rostos pequenos entre y 650 e 800; Omolu entre y 600 e 1050. Canto inferior direito: lajes do chão e luz calmas. [ESTILO]. Referências ligadas: Omolu → C_omolu.png; Oyá → C_oya.png; Obatalá → C_obatala.png; cenário ← B1_salao_omolu_canto.png. Sem rosto de Omolu, sem marcas, sem desprezo, sem rito, sem oferenda, sem escuro.
Câmera (código): parada, só respiração lenta: (0,45, 0,55, zoom 1,0) → (0,45, 0,5, zoom 1,2), ease in-out, 9,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: folhas e pétalas "congeladas" e depois descendo muito devagar; raios de luz pulsando de leve; glints; poeira dourada em câmera lenta; as silhuetas ganham um contorno de luz branca em L11.
Som: silêncio quase total, só o vento morrendo; um sino de vidro baixo e limpo; um acorde quente e longo que se abre em L11.
Continuidade: o mesmo salão do P6, agora em plano geral; os orixás são os do P2, agora com outro olhar; leva ao P8.
Corte: seco (a pausa longa vem antes de L12).
Regras: luz e silêncio, sem rito; ninguém de joelhos, ninguém em prece; luminoso. Ok.

### P08, A brisa fria entra pela porta   [L12] · ~65,8 a 72,7 s (estimado)
Intenção: O gancho: o salão em silêncio, e uma brisa fria e clara entra pela porta, anunciando que a história vai continuar com outro desafio.
Narração: L12 "Mas uma visitante fria já rondava o mundo, e logo ia bater à porta de alguém."
Imagem: NOVA B8_brisa_fria_porta.png
Prompt da imagem: Plano médio-geral vertical do salão dourado em silêncio, visto de dentro, em direção à grande porta de arco ao fundo: no centro, a porta aberta, e pela soleira entra uma brisa fria e clara como um fio de névoa azul-pérola e prata que se espalha pelas lajes em ondas baixas e finas, sem forma de figura, sem rosto e sem sombra; as lamparinas de luz dourada tremem de leve e algumas guirlandas de folhas balançam; no salão, em primeiro plano à esquerda, alguns orixás em silhueta pequena, parados e olhando para a porta com atenção e uma pitada de preocupação, sem medo e sem pânico (branco de Obatalá com o opaxorô, amarelo-ouro, azul-claro, vermelho e branco), e ao fundo à esquerda, bem pequeno, Omolu de palha fechada, de pé e calmo, o último brilho de luz dourada terminando de baixar por baixo da palha; fora da porta, o céu do fim de tarde em azul-pérola e rosa claro; a luz do salão ainda dourada, só um sopro de azul-pérola na entrada. Porta entre y 450 e 1250; brisa entre y 900 e 1250 (do centro para a esquerda); orixás entre y 750 e 1100. Canto inferior direito: lajes do chão calmas. [ESTILO]. Referências ligadas: cenário ← `ep38/.../B8_omolu_entra_festa.png`; Omolu → C_omolu.png (pequeno); cores ← C_obatala.png. Sem figura de visitante, sem esqueleto, sem capa preta, sem rosto, sem morte, sem rito, sem escuro.
Câmera (código): empurra devagar para a porta, até quase parar: (0,45, 0,55, zoom 1,0) → (0,5, 0,55, zoom 1,25), ease in-out, 6,9 s; depois fade para a cartela.
Cel: nenhum.
Luz e efeitos: a brisa azul-pérola em cartões com alpha deslizando pelas lajes; lamparinas tremulando; guirlandas em seno; poeira dourada ainda suspensa; fade suave do dourado para branco-pérola na cartela.
Som: o silêncio do salão, um vento fino e frio entrando, um som longínquo de uma batida suave na madeira (uma batida só, sem susto); uma nota longa e misteriosa; silêncio na cartela.
Continuidade: o salão do P7; o frio da brisa abre o clima da Parte 22; fecha com a cartela.
Corte: fade para a cartela final.
Regras: a "visitante fria" é só brisa e cor, sem figura, sem rosto, sem morte; luminoso, só um sopro de pérola; sem rito. Ok.

## 5. Notas para o Vinicius
1. Revelação: o que "aparece por baixo" é só luz (L08 e L09). Não há pele, rosto ou corpo à mostra. A luz não é Olodumarê e não tem forma de mão, rosto ou corpo; é a luz própria de Omolu.
2. "Sombra" (L08) e a "visitante fria" (L12): sombra vira "onde todos esperavam sombra" só na narração; nas imagens o salão é sempre dourado. A visitante é uma brisa de cor azul-pérola, sem figura, sem rosto e sem nada de morte.
3. Cartela final: o roteiro traz "OS IBEJIS E A MORTE". A regra do canal é não mostrar morte; a cartela é título da próxima parte, então mantive o texto do roteiro. Sugiro avaliar "OS IBEJIS E A VISITA FRIA" ou só "OS IBEJIS", se o Vinicius preferir evitar a palavra na tela.
4. A pausa longa de 1,4 s antes de L12 não está marcada no roteiro; usei a regra dos outros episódios. Ajustar com o `tempos.json`.

# Decupagem anime80 · Ep. 29, Origens: Logunedé, o filho do rio e da mata

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep29/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de família e de dois mundos, sem violência e sem rito: o rio é dourado e azul-claro, a mata é verde-turquesa e cheia de luz; o "nascimento" de Logunedé é só uma criança aparecendo de mãos dadas entre os pais, em luz dourada e turquesa (nada de gestação, parto ou cena de casal); Oxóssi, o caçador, mostra o ofá só em repouso (apoiado no chão ou nas costas, corda frouxa, sem flecha encaixada) e "seguir rastros" é olhar pegadas no chão, sem caça, sem animal ferido e sem sangue; Logunedé nunca tem o gênero acentuado nem vira piada; ninguém reza, ninguém oferece, ninguém faz banho de rito.

## 1. Ficha do episódio
- Série: Origens: Logunedé. Título: "Logunedé, o filho do rio e da mata". Duração estimada: ~78,7 s de fala + 7 s de cartela = ~85,7 s (alvo 1:10 a 1:30). 165 palavras, 13 falas.
- 7 planos; o P7 junta L12 e L13 (como o Ep. 25): a pausa longa de 1,4 s cai entre elas e a imagem final fica parada, com a câmera subindo ao céu na L13, o que também cumpre o gancho "a água procurava um caminho até o céu" do roteiro.
- Continuidade: Origens ímpar, depois do Ep. 27 (Origens: Oxum) e do Ep. 28 (Parte 15, Oxum e a reunião dos orixás); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Logunedé de costas no ponto onde o rio toca a mata, olhando o céu). Oxum é a mesma dos Ep. 19, 26, 27 e 28 (`C_oxum.png`); Oxóssi é novo. Pareia com o Ep. 30 (Parte 16, Oxumaré): o P7 termina com a pergunta da água sem caminho até o céu, que o Ep. 30 responde. A cartela final fala da Parte 16.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12', 'L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxum (P2, P3, P6) | `episodios/ep19/anime80/arte/cenarios/C_oxum.png` | CRIAR FOLHA no Ep. 19 (ficha 4.13): mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia amarelo-ouro `#E8B422`, top creme `#FFF1B8`, contas amarelas e douradas, pulseiras de latão nos dois punhos, descalça; abebé na mão DIREITA, à altura do peito. Aqui sem o pote de mel. Nunca manto azul |
| Oxóssi (P2, P3, P4 ao longe, P5) | `episodios/ep29/anime80/arte/cenarios/C_oxossi.png` | CRIAR FOLHA (ficha 4.18 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seção 19 e `REFERENCIAS_VISUAIS.md` "Oxóssi"): homem esguio, alto e ágil, músculos de corredor, de uns 30 anos, pele marrom-escura, cabelo curto, olhar atento e calmo; saiote e calça curta em azul-turquesa `#1E9AA0` e verde `#2F6B3A`, faixa de couro marrom `#7A5230` na cintura, franjas de palha da costa nos braços e na cintura, colar de contas azul-turquesa, capanga de couro a tiracolo, chapéu baixo de couro marrom com faixa de contas azul-turquesa (rosto visível, sem chorão), descalço; o turquesa domina e o verde nunca vira cor principal; ofá (arco de madeira escura com reforços de metal) na mão ESQUERDA, só em repouso (apoiado no chão ou nas costas, corda frouxa, sem flecha encaixada, a flecha guardada na capanga); eruquerê (cabo curto de couro com contas turquesa e rabo de crina clara) na mão DIREITA, em repouso, ou preso na faixa quando a mão está ocupada. Nunca São Sebastião, nunca animal ferido, nunca pintura facial (não confirmada), nunca violência |
| Logunedé jovem (P4, P5, P6, P7) | `episodios/ep29/anime80/arte/cenarios/C_logunede.png` | CRIAR FOLHA (ficha 4.19 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seção 20 e `REFERENCIAS_VISUAIS.md` "Logunedé"): jovem de traços suaves e porte ágil e elegante, pele marrom-escura com brilho dourado leve, cabelo curto, olhar curioso e gentil; sem acentuar o gênero e sem caricatura; chapéu leve de couro claro com faixa dourada, túnica curta em duas faixas verticais, uma azul-turquesa `#3BB3A8` e outra amarelo-ouro `#E8B422`, pulseiras douradas com pequenas franjas, colar de contas azul-turquesa e amarelas, descalço; faixa dourada na cintura; ofá pequeno (arco curto) na mão ESQUERDA e abebé pequeno dourado na mão DIREITA, à altura do peito (na folha e sempre que as mãos estão livres); no P6 o peixe de rio dourado e turquesa vai na mão direita e o arco e o abebé ficam na margem, ao lado de Oxum. Sem vermelho nem marrom, sem fantasia de fada, sem sexualização |
| Logunedé criança (P3) | `episodios/ep29/anime80/arte/cenarios/C_logunede_crianca.png` | CRIAR FOLHA (variação de `C_logunede.png`, de uns 6 anos, mesma túnica em duas faixas, mesmos tons turquesa e dourado, sem chapéu, sem atributos): gerar depois da folha do jovem, com a mesma ligada como referência de rosto e roupa |
Os animais do P5 (uma corça pequena e distante) são cenário, sem folha. Sem Ogum, Obatalá ou povo em cena. Olodumarê não aparece.

## 3. Lista de imagens
Novas (7), em `episodios/ep29/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_rio_encontra_mata.png | P1 |
| B2_pais_divididos.png | P2 |
| B3_beira_agua_trio.png | P3 |
| B4_caminho_rio_mata.png | P4 |
| B5_rastros_mata.png | P5 |
| B6_logunede_nada.png | P6 |
| B7_logunede_horizonte.png | P7 |
Reaproveitadas: nenhuma imagem pronta serve (Oxóssi, Logunedé e o encontro do rio com a mata são novos). Referências de cenário ligadas: `ep24/.../B6_rios_vida.png` e `ep27/.../B1_rio_amanhecer.png` (rio azul-claro e dourado entre margens de capim) em P1, P3, P6 e P7; `ep26/.../B2_ogum_troncos.png` e `ep24/.../B8_ogum_mata.png` (mata densa de luz dourada) em P2, P4 e P5. O P7 repete o lugar do P1 (mesmo ponto onde o rio toca a mata, agora ao entardecer): ligar `B1_rio_encontra_mata.png` como referência. Folhas a gerar antes das cenas: `C_oxum.png` (Ep. 19), `C_oxossi.png`, `C_logunede.png` e `C_logunede_crianca.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "LOGUNEDÉ, O FILHO" / "DO RIO" / "E DA MATA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxóssi" em L03, "Oxum" em L04, "Logunedé" em L05.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 16" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Um pé no rio e outro na mata   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: abrir com o lugar onde os dois mundos se tocam, antes de apresentar quem nasceu ali.
Narração: L01 "Uma criança nasceu com um pé no rio e o outro na mata." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_rio_encontra_mata.png
Prompt da imagem: Vista aérea baixa e inclinada, ao amanhecer dourado, do ponto onde um rio largo de água dourada e azul-clara, com reflexos de ouro, encontra uma mata alta e verde-turquesa: a margem é uma linha nítida e curva que corta a imagem na diagonal, do primeiro plano à esquerda até o fundo à direita, com a água dourada e brilhante de um lado e a mata densa, de copas verde-turquesa e verde-folha com feixes de luz e neblina clara, do outro; na linha da margem, uma faixa de capim claro e pedras lisas onde a luz dourada do rio e a luz verde-turquesa da mata se misturam em turquesa e ouro; um passarinho azul e um peixe dourado saltando, um de cada lado; céu rosa, dourado e azul pálido. Sem pessoas. Margem entre y 450 e 1400. Canto inferior direito: água e capim calmos. [ESTILO]. Sem personagens. Sem escuridão. Referências de cenário ligadas: ep27/.../B1_rio_amanhecer.png (o rio) e ep24/.../B8_ogum_mata.png (a mata de luz).
Câmera (código): avança em voo baixo pela linha da margem: (0,3, 0,78, zoom 1,05) → (0,62, 0,4, zoom 1,4), ease in-out, 13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; brilho de ouro correndo pelo rio e névoa verde-turquesa subindo da mata (partículas de duas cores se cruzando na linha da margem); glints; capim e copas em seno leve; sweep de luz do amanhecer.
Som: rio de um lado e mata do outro (água, pássaros, insetos); na linha da margem, os dois sons se encontram; sino quando o título entra; nota de mistério, doce.
Continuidade: o mesmo lugar do P7 (ao entardecer); a margem entre o rio e a mata é a linha que o P3 mostra de perto e o P4 estica.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem pessoas; luminoso. Ok.

### P02, O pai e a mãe   [L03, L04] · ~14,7 a 24,2 s (estimado)
Intenção: apresentar os dois mundos pelas pessoas: ele, da mata; ela, do rio.
Narração: L03 "Numa das versões, o pai era Oxóssi, o caçador que vive na mata." L04 "A mãe era Oxum, a senhora do rio."
Imagem: NOVA B2_pais_divididos.png
Prompt da imagem: Composição vertical dividida ao meio por uma linha de luz, plano médio-geral. À ESQUERDA (x entre 60 e 500), numa mata de árvores altas em luz verde-turquesa e dourada com feixes de sol, Oxóssi de pé, de corpo inteiro e de três quartos, calmo e atento, olhando para a direita (para ela); homem esguio, alto e ágil, pele marrom-escura, cabelo curto, saiote e calça curta azul-turquesa #1E9AA0 e verde #2F6B3A, faixa de couro marrom na cintura, franjas de palha nos braços e na cintura, colar de contas turquesa, capanga de couro no ombro, chapéu baixo de couro com faixa de contas turquesa, descalço; o ofá (arco de madeira escura) na mão esquerda, apoiado no chão ao lado do corpo, corda frouxa, sem flecha encaixada; o eruquerê de rabo de crina clara na mão direita, em repouso junto à coxa. À DIREITA (x entre 540 e 1000), numa margem de rio dourado ao sol, capim alto e pedras na frente cobrindo a saia da cintura para baixo, Oxum de pé, da cintura para cima, em três quartos olhando para a esquerda (para ele), o sorriso suave e o olhar quente; mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), top creme #FFF1B8, contas amarelas e douradas, pulseiras de latão, o abebé na mão direita à altura do peito, a saia amarelo-ouro #E8B422 escondida pelo capim e pela água. Entre os dois, no centro, a linha de luz dourada e turquesa onde a mata encontra o rio. Rostos entre y 450 e 800; Oxum acima de y 1100. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; Oxum → C_oxum.png. Sem violência, sem arma erguida, sem flecha encaixada, sem manto azul.
Câmera (código): passa de um para o outro: em L03 em Oxóssi (0,25, 0,5, zoom 1,4); em L04 desliza para Oxum: → (0,75, 0,5, zoom 1,4), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Oxóssi" em L03 e "Oxum" em L04; do lado dele, partículas verde-turquesa (folhas e poeira de luz) subindo; do lado dela, partículas douradas (ouro e gotas); a linha de luz do meio pulsa devagar em duas cores; glints nas pulseiras; franjas de palha e saia em seno leve.
Som: do lado dele, passarinhos e folhas; do lado dela, água corrente e um tilintar fino de pulseiras; na passagem da câmera, os dois sons se cruzam; música com dois timbres (um grave e verde, um brilhante e dourado) que se encontram.
Continuidade: os dois são os pais do P3; Oxum é a mesma do Ep. 27 e do Ep. 28; a linha de luz no meio é a margem do P1.
Corte: seco.
Regras: ofá em repouso; sem caça mostrada; luminoso. Ok.

### P03, Os dois e a criança   [L05, L06] · ~24,5 a 35,8 s (estimado)
Intenção: o momento-chave do enredo: a criança aparece entre o pai e a mãe, com as duas cores.
Narração: L05 "Os dois se encontraram na beira da água, e dali nasceu Logunedé." L06 "Das duas famílias, herdou o dourado da mãe e o azul-turquesa do pai."
Imagem: NOVA B3_beira_agua_trio.png
Prompt da imagem: A beira de um rio dourado ao meio-dia, onde a margem de capim e pedras claras encontra a mata verde-turquesa, plano médio vertical de luz clara: de pé lado a lado, bem juntos e voltados para a câmera em três quartos, à esquerda Oxóssi (esguio e alto, saiote turquesa e verde, faixa de couro, franjas de palha, colar turquesa, capanga, chapéu baixo de couro com contas turquesa, o ofá encostado no chão atrás dele, corda frouxa, sem flecha, o eruquerê preso na faixa da cintura) e à direita Oxum (jovem e esbelta, coroa de latão dourado com chorão dourado fino e translúcido até o queixo, top creme, contas douradas, pulseiras de latão, o abebé na mão direita à altura do peito), os dois sorrindo com ternura para baixo; entre eles, no centro, uma criança de uns 6 anos, de traços suaves, pele marrom-escura com brilho dourado, cabelo curto, olhos curiosos, túnica curta em duas faixas verticais, uma azul-turquesa #3BB3A8 e outra amarelo-ouro #E8B422, colar de contas turquesa e amarelas, descalça, de pé com a mão esquerda segurando a mão direita de Oxóssi e a mão direita segurando a mão esquerda de Oxum, olhando para cima, para os dois; em volta da criança, um brilho suave que é dourado do lado de Oxum e turquesa do lado de Oxóssi. Capim alto e reflexos de água na frente, cobrindo do joelho para baixo. Rostos entre y 450 e 780. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; Oxum → C_oxum.png; criança → C_logunede_crianca.png. Sem violência, sem arma erguida, sem cena de casal, sem rito, sem gênero acentuado na criança.
Câmera (código): circula devagar (pan lateral em arco com zoom): em L05 (0,35, 0,5, zoom 1,2) → (0,65, 0,5, zoom 1,25); em L06 empurra para a criança: → (0,5, 0,46, zoom 1,5), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o brilho em volta da criança crescendo a partir de L05 e se separando em duas cores em L06 (partículas douradas para o lado de Oxum e turquesa para o lado de Oxóssi, voltando a se juntar no peito da criança); glints nas contas; capim e panos em seno leve; sweep de luz do meio-dia.
Som: água e mata em equilíbrio; um som de sino cristalino e doce quando a criança aparece; os dois timbres do P2 se juntando num acorde; riso baixo de criança.
Continuidade: Oxóssi e Oxum do P2, agora lado a lado; a criança é a mesma do P4 e P5, em versão pequena; a roupa em duas faixas liga com o P6 e o P7.
Corte: seco.
Regras: sem cena de nascimento explícita; sem rito; luminoso. Ok.

### P04, A distância entre o rio e a mata   [L07, L08] · ~36,1 a 46,9 s (estimado)
Intenção: mostrar que os dois mundos ficam longe e que o filho atravessa essa distância a pé para ir ao pai.
Narração: L07 "Mas o rio e a mata ficam longe um do outro." L08 "Então, numa parte do tempo, o filho morava com o pai, na mata."
Imagem: NOVA B4_caminho_rio_mata.png
Prompt da imagem: Vista panorâmica vertical em diagonal, de cima e de lado, da tarde dourada: no canto inferior esquerdo, o rio de águas douradas e azul-claras brilhando, e dele sai uma trilha de terra clara que serpenteia em curvas longas e abertas por campos de capim claro, colinas baixas e uma árvore solitária, subindo em diagonal até o canto superior direito, onde começa uma mata alta e verde-turquesa de copas luminosas; na trilha, pequeno e no meio do caminho, Logunedé jovem de costas e em três quartos, andando em direção à mata, de túnica curta em duas faixas turquesa #3BB3A8 e amarelo-ouro #E8B422, chapéu de couro claro com faixa dourada, colar turquesa e amarelo, descalço, o arco curto na mão esquerda e o abebé pequeno dourado na direita, o passo leve e firme; na beira da mata, bem pequeno e acolhedor, Oxóssi de pé junto às árvores, esperando, de saiote turquesa e verde e chapéu baixo de couro, o ofá apoiado no chão ao lado, na mão esquerda, e o eruquerê na direita. Trilha entre y 450 e 1400; Logunedé entre y 800 e 950. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Logunedé → C_logunede.png (de costas, pequeno); Oxóssi → C_oxossi.png (pequeno). Sem violência, sem escuridão, sem arma erguida.
Câmera (código): travelling do rio até a mata, mostrando a distância: em L07 (0,25, 0,8, zoom 1,2) → (0,45, 0,6, zoom 1,2); em L08 acompanha o jovem e chega à mata: → (0,7, 0,32, zoom 1,4), ease in-out, 10,8 s; sem tremida.
Cel: opcional, Logunedé (cel de costas, pequeno) andando devagar pela trilha a 12 fps, entre y 780 e 900.
Luz e efeitos: sweep de luz dourada acompanhando a câmera; poeira dourada nos pés do jovem; capim em seno leve; a faixa verde-turquesa da mata ficando mais forte e a dourada do rio mais fraca conforme a câmera vai; um pássaro azul cruzando o céu.
Som: o som do rio ao longe diminuindo e o da mata crescendo (vento nas copas, pássaros, folhas); passos leves e longos do jovem; música de caminhada, calma e aberta.
Continuidade: o jovem é o mesmo do P5 e do P6; a trilha sai do rio do P1 e chega à mata onde está Oxóssi; liga com os rastros do P5.
Corte: seco.
Regras: sem violência; ofá em repouso; luminoso. Ok.

### P05, Andar em silêncio e seguir rastros   [L09] · ~47,2 a 52,9 s (estimado)
Intenção: mostrar a aprendizagem do pai: calma, atenção e respeito pela mata.
Narração: L09 "Ali aprendia a andar em silêncio e a seguir o rastro dos animais."
Imagem: NOVA B5_rastros_mata.png
Prompt da imagem: Interior de uma mata alta e verde-turquesa em luz dourada filtrada por folhas, câmera baixa e de lado, plano médio-geral vertical: no centro-esquerda, Oxóssi agachado de lado, apontando com dois dedos para pegadas de um animal pequeno na terra úmida e clara do caminho (marcas em fila, nítidas), de saiote turquesa e verde, faixa de couro, franjas de palha, capanga de couro no ombro, chapéu baixo de couro com contas turquesa, o ofá pendurado nas costas, corda frouxa, o eruquerê preso na faixa da cintura; ao lado dele, também agachado e com o dedo da outra mão encostado nos lábios (pedindo silêncio), Logunedé jovem de túnica em duas faixas turquesa e dourada e chapéu de couro com faixa dourada, o arco curto pendurado no ombro e o abebé pequeno preso na faixa, curioso, de olhos atentos às pegadas; mais ao fundo, em meio às árvores e em luz, uma corça pequena e distante, calma, bebendo de uma poça, sem saber deles (sem caça, sem mira). Rostos entre y 520 e 820. Canto inferior direito: folhas e terra calmas. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; Logunedé → C_logunede.png; cenário ← ep26/.../B2_ogum_troncos.png e ep24/.../B8_ogum_mata.png. Sem violência, sem flecha encaixada, sem arco armado, sem animal ferido, sem sangue, sem escuridão.
Câmera (código): rasteira e lenta, sobre as pegadas e depois para os dois: (0,35, 0,75, zoom 1,4) → (0,5, 0,5, zoom 1,1), ease in-out, 5,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: feixes de sol na mata (rays_layer); poeira e partículas verde-douradas subindo; as pegadas brilham de leve, uma a uma, em sequência (glint de 0,3 s por marca); folhas em seno bem leve; a corça respira (movimento mínimo).
Som: silêncio quase total da mata, passos que não fazem barulho, folhas, um graveto distante, o bater de uma asa; música suave e atenta, em pizzicato.
Continuidade: o jovem do P4 já na mata, com o pai; a corça mostra a mata viva e protegida (sem caça); leva à volta ao rio do P6.
Corte: seco.
Regras: rastro e pegada, nunca caça; ofá em repouso nas costas; luminoso. Ok.

### P06, O rio, o peixe e a luz do sol na água   [L10, L11] · ~53,2 a 64,5 s (estimado)
Intenção: o outro lado da vida: o filho no rio com a mãe, brincando, nadando, brilhando.
Narração: L10 "Na outra parte do tempo, voltava ao rio, junto da mãe." L11 "Ali aprendia a nadar, a pescar e a brilhar como o sol na água."
Imagem: NOVA B6_logunede_nada.png
Prompt da imagem: Um rio largo e calmo de água dourada e azul-clara ao meio-dia, câmera baixa, na altura da superfície, plano médio vertical, muitos reflexos de ouro na água: no centro-direita, Logunedé jovem nadando de frente, o corpo na água até os ombros, a cabeça e os ombros fora da água, o sorriso aberto e alegre, o chapéu de couro com faixa dourada, a túnica turquesa e dourada molhada de luz, a mão direita erguendo um peixe de rio de escamas douradas e turquesa pelo rabo (o arco curto e o abebé pequeno pousados na pedra da margem, ao lado de Oxum), a água respingando em gotas que brilham como pérolas e ouro; à esquerda, na margem de pedra lisa e capim, Oxum de pé com a água só nos tornozelos, em três quartos, sorrindo com orgulho e carinho, a mão esquerda aberta e estendida em direção ao filho, o abebé na mão direita à altura do peito, coroa de latão dourado com chorão dourado fino e translúcido até o queixo, saia amarelo-ouro, top creme, contas e pulseiras de latão; o sol alto atrás faz raios e brilhos dourados sobre a água, e a pele de Logunedé reluz como o sol na água. Rostos entre y 500 e 850; Logunedé entre x 480 e 880 e y 600 e 1100. Canto inferior direito: água calma. [ESTILO]. Referências ligadas: Logunedé → C_logunede.png; Oxum → C_oxum.png; rio ← ep27/.../B1_rio_amanhecer.png. Sem banho de rito, sem flores, sem oferenda, sem violência, sem gênero acentuado.
Câmera (código): rente à superfície, deslizando devagar de Oxum para Logunedé: em L10 (0,3, 0,55, zoom 1,2); em L11 → (0,65, 0,52, zoom 1,35), ease in-out, 11,2 s; leve balanço de 2 px (a onda).
Cel: opcional, o peixe saltando em um arco curto (cel pequeno, a 12 fps) e gotas em arco.
Luz e efeitos: glints de sol na água (muito fortes, em onda), glow dourado em volta de Logunedé que cresce em L11 ("brilhar como o sol na água"), raios de sol e partículas de gotas douradas, sweep de luz branco-dourado, ondulação do reflexo; saia e franjas em seno leve.
Som: água clara e risos, respingos, um salto de peixe, o tilintar de pulseiras; música alegre e brilhante, com sinos.
Continuidade: o jovem do P4 e do P5, agora no rio; Oxum e o rio dos P2 e do P3; a túnica e as cores são as mesmas.
Corte: seco.
Regras: sem rito; sem banho de culto; sem pesca cruel (o peixe é só exibido, vivo e brilhante); luminoso. Ok.

### P07, Entre dois mundos   [L12, L13] · ~64,8 a 78,7 s (estimado)
Intenção: a assinatura de Origens: o herói sozinho, de costas, olhando o horizonte, e o gancho: a água ainda busca o caminho do céu.
Narração: L12 "Por isso dizem que Logunedé pertence ao rio e à mata, sem escolher só um." L13 "Enquanto isso, a água da terra ainda procurava um caminho até o céu."
Imagem: NOVA B7_logunede_horizonte.png
Prompt da imagem: O mesmo ponto do encontro do rio com a mata, agora ao entardecer dourado e rosa, plano geral vertical: no centro-esquerda, Logunedé jovem de costas e em três quartos, de pé exatamente na linha da margem, parado, os ombros relaxados e os braços soltos ao lado do corpo, a cabeça erguida, olhando o horizonte e o céu à frente; o corpo é iluminado de dois lados: a metade esquerda em luz dourada quente do rio e a metade direita em luz verde-turquesa fresca da mata; túnica curta em duas faixas turquesa e dourada, chapéu de couro claro com faixa dourada, colar turquesa e amarelo, descalço, o arco curto baixo na mão esquerda e o abebé pequeno dourado na direita, junto ao corpo; à esquerda dele, o rio dourado e rosa refletindo o pôr do sol; à direita, a mata verde-turquesa em contraluz; no horizonte, um grande céu aberto de rosa, dourado e azul-claro, com nuvens cheias de luz pérola subindo em colunas e uma faixa branco-dourada bem aberta ao longe. Figura entre y 650 e 1250 e x abaixo de 620; horizonte em y 650; céu entre y 150 e 650. Canto inferior direito: água, margem e capim calmos. [ESTILO]. Referências ligadas: Logunedé → C_logunede.png (de costas); cenário ← B1_rio_encontra_mata.png (o mesmo ponto). Sem pose de prece, sem rito, sem escuridão, sem tempestade.
Câmera (código): em L12 empurra devagar para a figura: (0,42, 0,65, zoom 1,2) → (0,42, 0,6, zoom 1,4); em L13 sobe do rio e da mata para o céu e abre: → (0,5, 0,28, zoom 1,0), ease in-out, 13,9 s; depois cartela.
Cel: nenhum.
Luz e efeitos: metade dourada e metade turquesa pulsando de leve no corpo (glow em duas cores); partículas douradas do rio subindo para o céu e verdes da mata subindo também (as duas subindo juntas em L13); nuvens em paralaxe lenta; panos e capim em seno leve; fade suave para dourado na cartela.
Som: rio de um lado e mata do outro, os dois sons em equilíbrio, uma nota longa de paz; em L13, um arpejo que sobe e uma pergunta musical suspensa; silêncio na cartela.
Continuidade: o mesmo lugar do P1, agora ao entardecer, com o filho; o céu cheio de nuvens do fim liga com a Parte 16 (Ep. 30, Oxumaré), que responde à pergunta da água.
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem atributos nas mãos; luminoso. Ok.

## 5. Notas para o Vinicius
1. Logunedé aparece em duas idades (criança no P3, jovem nos P4 a P7) e a ficha de `PERSONAGENS.md` pede "jovem adulto"; como Oxum é desenhada com uns 24 anos, um "jovem adulto" ao lado dela pode parecer irmão e não filho. Sugestão (a decidir): desenhar Logunedé jovem como adolescente de uns 15 anos. Os prompts já dizem só "jovem".
2. O gênero de Logunedé não é acentuado (decisão da ficha): túnica curta em duas faixas e traços suaves, sem fantasia de fada e sem pronome na imagem; a narração usa "o filho" (L08).
3. Oxóssi também aparece como Erinlé em algumas versões (roteiro); o nome Erinlé não entra na imagem nem na legenda. Não incluí o chapéu de couro na folha dele porque a ficha de `PERSONAGENS.md` não o lista; Logunedé usa chapéu porque `REFERENCIAS_VISUAIS.md` o cita.
4. O P7 usa a pergunta da água como gancho, e o céu aberto da imagem (nuvens cheias de luz) prepara a Parte 16: a câmera só sobe, sem mostrar arco-íris.

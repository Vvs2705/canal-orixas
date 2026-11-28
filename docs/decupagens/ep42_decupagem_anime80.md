# Decupagem anime80 · Ep. 42, A Criação, Parte 22: Os Ibejis e a Morte

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep42/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio sensível pelo tema: a Morte (Iku) aparece só como uma presença alta e fina de névoa pérola-azulada translúcida e luminosa, sem rosto, sem caveira, sem capuz, sem foice, sem susto; nenhuma morte, doente ou corpo é mostrado. A "sombra fria" e a "noite inteira" do roteiro viram luz pérola e azul-gelo claro no entardecer e, depois, luz dourada na madrugada, sempre com a aldeia visível e acolhedora. "Enfrentar" (L05) é postura, não confronto: os gêmeos ficam de pé, firmes e sorrindo, com o tambor; ninguém ataca ninguém. O tambor é de brincar (pequeno, em ampulheta), sem rito, sem atabaque de culto. Olodumarê não aparece.

## 1. Ficha do episódio
- Série: A Criação, Parte 22. Título: "Os Ibejis e a Morte". Duração estimada: ~74,7 s de fala + 7 s de cartela = ~81,7 s (alvo 1:10 a 1:30), estimada. 163 palavras, 12 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: pareia com o Ep. 43 (Origens: Ibeji, os gêmeos sagrados), que vem logo depois e reaproveita as folhas dos gêmeos e o tambor. Vem depois do Ep. 41 (Origens: Iroko) e do Ep. 40 (Parte 21, O vento que revelou Omolu: salão dourado, palha, Oyá). Mesma série "A Criação" (título "PARTE 22"). O P8 deixa o gancho para a Parte 23 (Ep. 44): a imagem dos dois campos e do caminho é a mesma que o Ep. 44 reaproveita (P2).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ibeji, gêmeo de azul (Taiwo) | `episodios/ep42/anime80/arte/cenarios/C_ibeji_taiwo.png` | CRIAR FOLHA (ficha 4.27 do `PERSONAGENS_ANIME80.md`; descrição abaixo) |
| Ibeji, gêmeo de rosa (Kehinde) | `episodios/ep42/anime80/arte/cenarios/C_ibeji_kehinde.png` | CRIAR FOLHA (ficha 4.27): mesma criança da anterior, só o pano e o corte de cabelo mudam (descrição abaixo) |
| Tambor de brincar | `episodios/ep42/anime80/arte/cenarios/P_tambor.png` | CRIAR FOLHA (ficha 4.30; objeto, fundo cinza liso): tambor de mão pequeno em ampulheta, madeira clara polida, pele esticada creme, cordas laterais de fibra; sem enfeites, sem fitas, sem búzios |
| Iku (a Morte, presença de névoa) | `episodios/ep42/anime80/arte/cenarios/C_iku.png` | CRIAR FOLHA (ficha 4.28 do `PERSONAGENS_ANIME80.md`): presença alta e fina SEM figura humana, contorno alongado de bruma SEM rosto, SEM capuz, de névoa translúcida pérola-azulada `#DDE6F0` com brilho gelo `#8AA0B8`, que se desfaz em fiapos de luz nas pontas e na barra; fundo cinza liso; calma, nunca ameaçadora; sem caveira, esqueleto, foice, olhos |
| Aldeões, de longe (P1, P2, P7, P8) | `ep06/.../C_homem_barro.png`, `C_mulher_barro.png` (ou `ep14/.../C_povo_oyo_homem.png`) | referência existente prevista; só silhuetas pequenas, panos cru, ocre e índigo |
| Os dois amigos (P8, miniatura nos campos) | `ep14/.../C_povo_oyo_homem.png` | referência prevista; dois homens pequenos, um de pano ocre, outro de índigo |
**Folha dos gêmeos** (ficha 4.27 do `PERSONAGENS_ANIME80.md`; base em `PERSONAGENS.md` ficha 28 e `REFERENCIAS_VISUAIS.md` Ibejis): duas crianças de uns 8 anos, mesmo rosto (redondo, olhos vivos e brilhantes, sorriso aberto), pele marrom-escura quente, cabelo em tranças curtas rentes; calção curto e pano de ombro, um AZUL `#4F86C6` (Taiwo, o primeiro a chegar) e o outro ROSA `#EDA6BF` (Kehinde); fios finos de contas pequenas multicoloridas (vermelhas, pretas, brancas, amarelas e verdes) no pescoço e na cintura, pulseira de contas da cor de cada um (sem búzios); descalços; em Taiwo uma risca lateral no cabelo, em Kehinde sem risca, para se distinguirem. Sem aura, sem roupa europeia, sem bandeja de doces (não são Cosme e Damião). Folhas geradas uma de cada vez, com a mesma criança, de frente, fundo cinza liso `#808080`.

## 3. Lista de imagens
Novas (8), em `episodios/ep42/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_aldeia_entardecer.png | P01 |
| B2_nevoa_telhados.png | P02 |
| B3_gemeos_diante_nevoa.png | P03 |
| B4_tambores_maos.png | P04 |
| B5_nevoa_escuta.png | P05 |
| B6_gemeos_alternam.png | P06 |
| B7_amanhecer_luz.png | P07 |
| B8_dois_campos_gancho.png | P08 |
Reaproveitadas: nenhuma. Folhas a gerar antes das cenas: `C_ibeji_taiwo.png`, `C_ibeji_kehinde.png`, `P_tambor.png`, `C_iku.png`.

## 4. Cartelas
- Abertura: "PARTE 22" (dourado, 50) + "OS IBEJIS" / "E A MORTE" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Iku" em L03; "Ibejis" em L05.
- Final (do roteiro): "NA PARTE 23" / "EXU E O CHAPÉU DE DUAS CORES" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, A aldeia que ri   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: Abrir com uma aldeia viva e alegre, para o tema pesar pouco: o público conhece o lugar que será visitado.
Narração: L01 "Houve um tempo em que a Morte vinha buscar gente antes da hora." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_aldeia_entardecer.png
Prompt da imagem: Aldeia iorubá ao fim da tarde em luz dourada e rosa, plano geral vertical visto do alto: casas redondas de barro com telhado de palha, ruas de terra, um baobá pequeno e uma árvore grande no centro, fumaça fina de cozinha, roupas coloridas secando, pequenas silhuetas de gente andando e conversando, crianças correndo; céu dourado, rosa e lilás com nuvens suaves; luz quente nas janelas; no horizonte, no alto, uma faixa de névoa pérola ainda distante. Casas entre y 600 e 1300. Canto inferior direito: campo e rua calmos. [ESTILO]. Referências ligadas: aldeões ← C_homem_barro.png, C_mulher_barro.png (só miniaturas). Sem morte, sem corpo, sem doente, sem rito.
Câmera (código): desce devagar sobre as casas: (0,5, 0,35, zoom 1,0) → (0,45, 0,6, zoom 1,3), ease in-out, 13 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; fumaça em partículas; poeira dourada; glints nos telhados; faixa de névoa pérola ao fundo avançando 30 px.
Som: fim de tarde em aldeia: vozes e risadas ao longe, galinhas, vento; música suave de mistério, com um fio frio muito baixo no fim.
Continuidade: abre o episódio (a Parte 21 acabou no salão); a aldeia volta no P2 e no P7; leva ao P2 (a névoa chega).
Corte: seco.
Regras: nenhuma morte mostrada; luminoso. Ok.

### P02, A névoa fria sobre os telhados   [L03, L04] · ~13,3 a 25,8 s (estimado)
Intenção: Iku chega como uma névoa serena; o riso da aldeia vai ficando baixinho, sem susto.
Narração: L03 "Numa das versões, ela se chama Iku e chegava como uma sombra fria sobre as casas." L04 "Por onde a sombra passava, o riso da aldeia ia se calando."
Imagem: NOVA B2_nevoa_telhados.png
Prompt da imagem: A mesma aldeia vista de longe e um pouco de baixo, plano vertical, no fim da tarde: uma grande massa de névoa pérola-azulada translúcida e luminosa, em forma de uma presença alta e fina de bruma, sem rosto e sem corpo humano, estende-se de cima e cobre devagar os telhados de palha, que ficam pálidos e prateados; a luz dourada do poente ainda brilha nas bordas das casas e nas pontas da névoa; as pessoas em miniatura param nas portas e conversam baixinho, de cabeça levantada; um brilho de gelo fino cintila nos telhados, sem escuridão. A silhueta de névoa no centro-esquerda, y 350 a 900; telhados y 850 a 1250. Canto inferior direito: rua e campo calmos. [ESTILO]. Referências ligadas: Iku → C_iku.png; cenário ← B1_aldeia_entardecer.png. Sem rosto, sem caveira, sem capuz, sem susto, sem escuro.
Câmera (código): recua devagar: (0,45, 0,55, zoom 1,35) → (0,5, 0,5, zoom 1,05), ease in-out, 12,5 s; sem tremida.
Cel: opcional, a silhueta de névoa (recorte `C_iku.png`, com transparência) deslizando 100 px devagar.
Luz e efeitos: legenda dourada "Iku" em L03; névoa em camadas em parallax; cristais de gelo pequenos piscando em glints; poeira dourada nas bordas; o brilho das janelas cai 30 % em código para "calar" a aldeia.
Som: vento frio fino e musical; as risadas ao longe diminuem até quase sumir; nota longa e grave.
Continuidade: a aldeia do P1; a névoa vem do alto; leva ao P3 (a resposta pequena e luminosa).
Corte: seco.
Regras: Iku sem rosto, sem caveira, sem susto; nenhuma morte mostrada; luminoso. Ok.

### P03, Dois irmãos pequenos de pé   [L05, L06] · ~26,2 a 35,7 s (estimado)
Intenção: A coragem alegre: dois gêmeos iguais, de pé, firmes e sorrindo diante da névoa.
Narração: L05 "Então dois irmãos pequenos, os Ibejis, resolveram enfrentar a visitante." L06 "Eram gêmeos, tão iguais que ninguém sabia dizer quem era quem."
Imagem: NOVA B3_gemeos_diante_nevoa.png
Prompt da imagem: Câmera baixa, vista de frente, no pátio de terra da aldeia ao fim da tarde, plano vertical: no centro-esquerda, os gêmeos Ibeji lado a lado, duas crianças de uns 8 anos exatamente iguais, pele marrom-escura, tranças curtas, olhos grandes e vivos, sorriso aberto e confiante, um com calção e pano de ombro azul `#4F86C6` e o outro rosa `#EDA6BF`, fios finos de contas multicoloridas, descalços, cada um com um tambor pequeno em ampulheta preso sob o braço, os peitos erguidos, de pé e firmes; ao fundo, em cima, a silhueta alta de névoa pérola-azulada sem rosto, inclinada e curiosa, sobre os telhados; luz dourada de poente nas crianças, brilho de recorte nos cabelos. Gêmeos entre y 500 e 1300; rostos entre y 520 e 760. Canto inferior direito: terra do pátio calma. [ESTILO]. Referências ligadas: Taiwo → C_ibeji_taiwo.png; Kehinde → C_ibeji_kehinde.png; tambor → P_tambor.png; Iku → C_iku.png. Sem armas, sem punhos fechados, sem confronto, sem aura, sem roupa europeia.
Câmera (código): baixa, sobe de leve da dupla para a névoa: (0,4, 0,7, zoom 1,1) → (0,45, 0,5, zoom 1,3), ease in-out, 9,5 s; sem tremida.
Cel: opcional, os dois gêmeos (recortes) respirando e se balançando levemente a 12 fps, um olhando para o outro e sorrindo.
Luz e efeitos: legenda dourada "Ibejis" em L05; recorte dourado; poeira dourada; glints nas contas; a névoa pisca em gelo ao fundo.
Som: o vento frio some; um pulso leve de tambor ao longe começando; música que sobe, corajosa e travessa.
Continuidade: a aldeia e a névoa do P2; os gêmeos mantêm azul e rosa em todo o episódio; leva ao P4 (o tambor).
Corte: seco.
Regras: sem confronto físico, sem arma; sem rito; luminoso. Ok.

### P04, As mãos pequenas no tambor   [L07] · ~36,0 a 41,2 s (estimado)
Intenção: Alegria e ritmo: as mãos pequenas batem o tambor, e a música começa.
Narração: L07 "Cada um pegou um tambor e começou a tocar um ritmo alegre."
Imagem: NOVA B4_tambores_maos.png
Prompt da imagem: Close, vista de cima e de lado, plano vertical: dois tambores pequenos em ampulheta, de madeira clara com pele creme, e quatro mãos pequenas de criança, de pele marrom-escura, batendo as peles, duas com pulseira fina de contas azuis e duas com pulseira rosa; círculos de luz dourada, translúcidos, saindo das peles como som visível, e pequenas notas douradas subindo; ao fundo, desfocados, os dois rostos sorridindo concentrados (um de azul, um de rosa) e o pátio em luz dourada de poente. Mãos e tambores entre y 650 e 1100 (à esquerda); rostos desfocados entre y 400 e 700. Canto inferior direito: terra do pátio desfocada e calma. [ESTILO]. Referências ligadas: gêmeos → C_ibeji_taiwo.png e C_ibeji_kehinde.png; tambor → P_tambor.png. Sem rito, sem atabaque de culto, sem pele de animal à mostra, sem violência.
Câmera (código): empurra sobre as mãos: (0,35, 0,6, zoom 1,2) → (0,4, 0,55, zoom 1,5), ease in-out, 5,2 s; tremida leve de batida (2 px) no ritmo.
Cel: nenhum.
Luz e efeitos: círculos de luz dourada em código saindo de cada batida em ondas; notas douradas subindo; o brilho das mãos pulsa no ritmo; poeira dourada.
Som: o tambor alegre entra em dois toques alternados, claros e festivos; palmas de longe; música animada.
Continuidade: as mãos e os tambores do P3; leva ao P5 (a névoa para para ouvir).
Corte: seco.
Regras: tambor de brincar, sem rito; sem violência; luminoso. Ok.

### P05, A névoa se inclina para ouvir   [L08] · ~41,6 a 46,8 s (estimado)
Intenção: O encantamento: Iku para, inclina a cabeça lisa e escuta, comovida pelo som.
Narração: L08 "A sombra parou para ouvir. Nunca tinha escutado um som tão bonito."
Imagem: NOVA B5_nevoa_escuta.png
Prompt da imagem: Plano médio-alto, vertical, no pátio de terra ao poente: a silhueta alta e fina de névoa pérola-azulada, sem rosto, curvando-se do alto, o alto da bruma inclinado para os gêmeos como quem escuta com atenção, fiapos de névoa se abrindo em curiosidade; embaixo, no centro-esquerda, pequenos, os dois gêmeos tocando felizes, um de azul e outro de rosa, com círculos de luz dourada entre eles e a névoa; o gelo nos pés da névoa derrete em gotas de luz dourada; a luz do poente enche a cena de dourado e pérola. Névoa entre y 350 e 800; gêmeos entre y 850 e 1150. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: Iku → C_iku.png; gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png. Sem rosto, sem caveira, sem susto.
Câmera (código): lenta, em volta da névoa para os gêmeos: (0,35, 0,4, zoom 1,25) → (0,5, 0,6, zoom 1,2), ease in-out, 5,2 s; sem tremida.
Cel: opcional, a névoa (recorte `C_iku.png`) inclinando a cabeça devagar.
Luz e efeitos: círculos de luz dourada que alcançam a névoa e a iluminam por dentro; gelo derretendo em partículas douradas; poeira.
Som: o tambor continua; o vento frio vira um sopro suave que acompanha; música com um fio delicado de encanto.
Continuidade: gêmeos do P4; a névoa do P2; leva ao P6.
Corte: seco.
Regras: Iku sem rosto e sem ameaça; luminoso. Ok.

### P06, Um toca, o outro descansa   [L09, L10] · ~47,1 a 59,2 s (estimado)
Intenção: A esperteza: um gêmeo toca, o outro descansa, e depois trocam, para o tambor não parar, e a névoa fica a noite toda ouvindo.
Narração: L09 "Um gêmeo tocava enquanto o outro descansava, e o tambor nunca parava." L10 "Ela seguiu o ritmo a noite inteira e esqueceu de levar quem quer que fosse."
Imagem: NOVA B6_gemeos_alternam.png
Prompt da imagem: Pátio da aldeia em luz pérola e dourada de fim de tarde que vai virando madrugada clara (céu lilás-dourado com estrelinhas leves), plano vertical: à esquerda, o gêmeo de azul sentado de pernas cruzadas tocando o tambor com alegria e olhos brilhantes; à direita, o gêmeo de rosa deitado de bruços e relaxado sobre uma esteira, queixo apoiado nas mãos, sorrindo e balançando o pé, o tambor ao lado dele; acima deles, a silhueta de névoa pérola-azulada sem rosto, pairando baixa ou balançando devagar no ritmo, ouvindo; círculos de luz dourada pelo ar. Gêmeos entre y 750 e 1250 (o tocador em x 150 a 450, o descansando em x 450 a 800); névoa entre y 350 e 750. Canto inferior direito: esteira e terra calmas. [ESTILO]. Referências ligadas: gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png; tambor → P_tambor.png; Iku → C_iku.png. Sem noite escura (céu de crepúsculo claro), sem sono assustador, sem rito.
Câmera (código): corte alternado em código por pan: começa no tocador (0,3, 0,65, zoom 1,3), passa ao que descansa (0,65, 0,7, zoom 1,3) aos 6 s e volta ao primeiro; ease in-out, 12,1 s; sem tremida.
Cel: opcional, o tocador batendo e o outro balançando o pé, recortes a 12 fps; troca no meio (o do rosa senta e toca, o do azul se deita) feita por fusão curta.
Luz e efeitos: círculos de luz dourada pulsando no ritmo; estrelinhas piscando no céu lilás; a névoa em balanço lento; poeira dourada.
Som: o tambor contínuo, sem parar, trocando de mão no meio (dois timbres); grilos suaves; música animada e carinhosa.
Continuidade: o pátio do P3 a P5; vai clareando para o amanhecer do P7.
Corte: seco, com luz crescente.
Regras: a "noite inteira" mostrada como crepúsculo claro, sem escuro; sem rito; luminoso. Ok.

### P07, O sol nasce e a névoa vira luz   [L11] · ~59,6 a 66,1 s (estimado)
Intenção: Alívio: ao amanhecer, a névoa se desfaz em luz dourada e a aldeia respira em paz.
Narração: L11 "Quando o sol nasceu, cansada, a sombra foi embora, e a aldeia respirou em paz."
Imagem: NOVA B7_amanhecer_luz.png
Prompt da imagem: Amanhecer dourado sobre a aldeia, plano vertical visto de baixo e do pátio: o sol nascendo grande no horizonte entre as casas de barro, o céu rosa, dourado e azul-claro; a silhueta alta de névoa pérola-azulada, já muito mais leve e translúcida, desfazendo-se em fiapos e pétalas de luz dourada que sobem ao céu, um fiapo de névoa erguido em despedida calma; embaixo, no centro-esquerda, os gêmeos sentados lado a lado no pátio, cansados e felizes, os tambores no colo, olhando o céu; pessoas da aldeia saindo das portas em miniatura, espreguiçando e sorrindo. Névoa entre y 300 e 800; gêmeos entre y 850 e 1200. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: Iku → C_iku.png; gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png; cenário ← B1_aldeia_entardecer.png. Sem susto, sem caveira, sem escuro.
Câmera (código): sobe devagar acompanhando a luz: (0,45, 0,7, zoom 1,1) → (0,5, 0,35, zoom 1,25), ease in-out, 6,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a névoa vira partículas douradas subindo e a cena clareia de pérola para dourado em código; sweep de luz do sol; raios; poeira; glints; flash suave no corte.
Som: o último toque de tambor ecoa e para; passarinhos da manhã começam; um acorde quente e longo.
Continuidade: gêmeos do P6; leva ao P8 (a aldeia desperta).
Corte: flash branco suave.
Regras: nenhuma morte, a névoa só vai embora e vira luz; luminoso. Ok.

### P08, Dois campos e um caminho   [L12] · ~66,5 a 74,7 s (estimado)
Intenção: O gancho para a Parte 23: a aldeia acorda, e dois campos vizinhos, com dois amigos, mostram que o assunto seguinte é a vista de cada um.
Narração: L12 "A esperteza também protege. Mas logo dois amigos vão descobrir que ninguém vê a mesma coisa do mesmo jeito."
Imagem: NOVA B8_dois_campos_gancho.png
Prompt da imagem: Manhã dourada, plano geral alto e vertical sobre dois campos vizinhos de plantação, um à esquerda e outro à direita, separados por um caminho de terra clara que sobe do primeiro plano até o horizonte, cerca baixa de pedra e varas; no campo da esquerda, em miniatura, um homem de pano ocre `#B88A4E` cuidando da roça; no da direita, outro homem de pano índigo `#3C5A6B`, cada um de costas para o outro; a aldeia pequena ao fundo, céu dourado e rosa com poucas nuvens, passarinhos. Caminho no centro, x 400 a 700, de y 1500 até y 700. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: amigos ← C_povo_oyo_homem.png (só miniaturas, pano trocado). Sem pessoas em primeiro plano, sem Exu ainda, sem rito.
Câmera (código): desliza para cima pelo caminho: (0,5, 0,7, zoom 1,05) → (0,5, 0,45, zoom 1,25), ease in-out, 8,2 s; depois cartela.
Cel: nenhum.
Luz e efeitos: vento nas plantas em seno; poeira dourada no caminho; passarinhos em partículas; fade suave para dourado na cartela.
Som: manhã de roça: passarinhos, vento, uma enxada ao longe; música leve que deixa um ponto de interrogação.
Continuidade: sem personagem do episódio; é a imagem que o Ep. 44 reaproveita (P2) e que abre a Parte 23.
Corte: fade para a cartela final.
Regras: nenhuma ameaça; luminoso. Ok.

## 5. Notas para o Vinicius
1. O roteiro chama Iku de "sombra fria", "visitante" e fala em "noite inteira". Mantive a narração e mostrei névoa pérola-azulada luminosa e crepúsculo claro, para o visual nunca ficar sombrio, seguindo a decisão do canal. Sugiro revisão cuidadosa por ser um tema sensível (Morte) para o público de crianças.
2. O título "OS IBEJIS / E A MORTE" e a legenda "Ibejis" vêm do roteiro; só as imagens suavizam.
3. A cor de cada gêmeo (Taiwo azul, Kehinde rosa) é uma escolha minha: a ficha só diz rosa e azul; confirmar com o dono.

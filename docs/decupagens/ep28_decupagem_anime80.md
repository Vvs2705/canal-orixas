# Decupagem anime80 · Ep. 28, A Criação, Parte 15: Oxum e a reunião dos orixás

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep28/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de exclusão e de reparação, sem violência e sem briga: a exclusão é só uma roda que se fecha de costas para Oxum e ela que se afasta calma ("não brigou"); a seca é terra ocre, rosa e dourada sob céu pálido de luz pérola, sem escuridão e sem tempestade; o "Orum dourado" e a "luz sem forma" são só luz (Olodumarê nunca tem corpo, rosto, mão ou voz desenhada, e o "responder" é um pulso de brilho e de raios); a chuva é chuva mansa dourada e pérola. Os orixás do episódio, exceto Oxum e Obatalá, são silhuetas coloridas, sem rosto e sem arma na mão (nenhum oxê, nenhum facão, nenhuma lança).

## 1. Ficha do episódio
- Série: A Criação, Parte 15. Título: "Oxum e a reunião dos orixás". Duração estimada: ~76,1 s de fala + 7 s de cartela = ~83,1 s (alvo 1:10 a 1:30). 159 palavras, 13 falas.
- 7 planos, como no roteiro.
- Continuidade: segue o Ep. 26 (Parte 14, Oxum e o mel que traz Ogum de volta, cuja cartela fala desta Parte) e o Ep. 27 (Origens: Oxum), cujo P7 já mostra a roda de silhuetas com um espaço vazio, vista do céu (este episódio retoma essa roda, agora na terra). A Oxum é a mesma dos Ep. 19, 26 e 27 (`C_oxum.png`). O Obatalá do P5 é o da ficha 3.1 (`C_obatala.png`, REFAZER FOLHA), e não o Oxalufã. Abre a Parte 16 (Ep. 30, Oxumaré): o P7 termina com a chuva voltando e um traço de cor se esboçando no céu (feito em código, não na imagem). Olodumarê é só luz.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxum (P2, P3, P6) | `episodios/ep19/anime80/arte/cenarios/C_oxum.png` | CRIAR FOLHA no Ep. 19 (ficha 4.13): mulher jovem de uns 24 anos, esbelta, pele marrom-escura quente com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia ampla amarelo-ouro `#E8B422`, top creme `#FFF1B8`, faixa amarela na cintura, contas amarelas e douradas, pulseiras finas de latão nos dois punhos, descalça; abebé na mão DIREITA, à altura do peito, como na ficha (nunca erguido acima da cabeça como em rito). Aqui sem o pote de mel. Nunca manto azul, nunca vilã nem coitada: ela fica calma e digna ("não brigou") |
| Obatalá (P5) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1, 25/11): ancião alto e ereto, barba curta branca, adê alto de contas brancas com pomba e chorão fino, espaçado e translúcido até o nariz (olhos legíveis), linhas finas de Ifé, bata, saia plissada e manto brancos `#F8F6EF`, 3 voltas de contas brancas, braceletes de prata, descalço, opaxorô de 3 níveis com sininhos e pomba na mão DIREITA, ponta no chão. Aqui parado, de frente para a luz, a mão esquerda solta ao lado do corpo (não aberta com a palma para cima, para não parecer rito). Nunca curvado (isso é o Oxalufã) |
| Orixás da reunião (P1, P2, P3, P4, P5 ao fundo, P6) | sem folha, sem modelo | SILHUETA: 5 figuras masculinas de cor chapada e contorno em contraluz dourado, sem rosto, sem traje detalhado e sem arma: branco `#F8F6EF` (Oxalá), azul-escuro `#1F3A68`, vermelho `#C1272D` e branco, turquesa `#1E9AA0`, verde e branco `#5A9A3C` (Ossaim) (cores da bíblia). Sempre as mesmas 5, na mesma ordem na roda. Nenhuma mulher entre elas, só a Oxum (como diz L04) |
Sem Ogum, Xangô, Iemanjá ou povo com rosto. Olodumarê não tem folha: só luz `#FFE6A3` e branca. Terra, sementes, riacho, brotos e chuva são cenário.

## 3. Lista de imagens
Novas (7), em `episodios/ep28/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_clareira_roda.png | P1 |
| B2_orixas_chegam.png | P2 |
| B3_roda_fecha.png | P3 |
| B4_leito_seco.png | P4 |
| B5_orum_luz.png | P5 |
| B6_oxum_entra.png | P6 |
| B7_rio_cheio_ceu.png | P7 |
Reaproveitadas: nenhuma imagem pronta serve (a roda, a seca e o Orum desta Parte são novos). Referências de cenário ligadas: `ep24/.../B1_terra_seca_alto.png` (a terra ocre, rosa e dourada) em P1, P2 e P4; `ep24/.../B6_rios_vida.png` (o rio azul-claro e prata) em P3 e P7; `ep22/.../B8_orum_terra_seca.png` (o céu do Orum visto de cima) em P5, só como referência de céu dourado; `ep27/.../B7_oxum_horizonte.png` (a roda de silhuetas vista do céu) no P1. Folhas a gerar antes das cenas: `C_oxum.png` (Ep. 19).

## 4. Cartelas
- Abertura: "PARTE 15" (dourado, 50) + "OXUM E A REUNIÃO" / "DOS ORIXÁS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxum" em L04, "Olodumarê" em L09.
- Final: "NA PARTE 16" / "OXUMARÉ, O ARCO-ÍRIS" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A roda com um lugar vazio   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: abrir com a imagem do enigma: uma roda de orixás decidindo, e um espaço vazio onde alguém devia estar.
Narração: L01 "Quando os orixás se reuniram para decidir, uma deles ficou de fora." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_clareira_roda.png
Prompt da imagem: Uma clareira recém-criada, de terra nova ocre, rosa e dourada com capim pequeno e verde brotando aqui e ali, vista de cima e um pouco inclinada ao amanhecer dourado, plano geral vertical: no centro-esquerda, cinco silhuetas de orixás sentadas em roda no chão, cada uma de uma cor chapada, sem rosto e sem detalhe, de contorno em contraluz dourado: branco, azul-escuro, vermelho e branco, turquesa e verde, de frente umas para as outras e conversando em gestos calmos, nenhuma segurando arma; na roda, entre duas delas, um espaço vazio e claro, bem visível, do tamanho de mais uma pessoa; à direita, um riacho de água azul-clara e prata correndo entre pedras claras; ao fundo, colinas baixas douradas, e um céu rosa e dourado, claro e limpo. Roda entre y 500 e 1000, x entre 180 e 650. Canto inferior direito: terra e riacho calmos. [ESTILO]. Sem pessoas com rosto, sem arma, sem escuridão. Referências ligadas: cenário ← ep24/.../B1_terra_seca_alto.png (terra ocre e dourada); roda ← ep27/.../B7_oxum_horizonte.png.
Câmera (código): desliza em arco devagar em volta da roda (pan lateral com leve zoom, simulando orbitar): (0,3, 0,5, zoom 1,15) → (0,6, 0,52, zoom 1,3), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; poeira dourada baixa; brilho fraco e lento no espaço vazio (glow que pulsa a cada 3 s); capim em seno leve; glints no riacho; sweep de luz da manhã.
Som: vozes baixas e abafadas de conversa, sem palavras; vento de clareira, o riacho; sino quando o título entra; nota de mistério, com um intervalo que fica no ar.
Continuidade: retoma, na terra, a roda vista do céu no Ep. 27 P7; as 5 silhuetas e a ordem delas valem para todo o episódio; o riacho à direita é o do P3.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem rosto, sem arma; luminoso. Ok.

### P02, Só uma mulher entre eles   [L03, L04] · ~14,3 a 24,6 s (estimado)
Intenção: mostrar a chegada: os orixás descem para organizar o mundo e, entre eles, só Oxum, um pouco atrás.
Narração: L03 "Numa das versões, os orixás desceram à terra para organizar o mundo." L04 "Entre eles, só uma mulher: Oxum, a senhora das águas doces."
Imagem: NOVA B2_orixas_chegam.png
Prompt da imagem: Uma trilha de terra nova ocre e rosa, em manhã clara e dourada, plano geral vertical visto de lado, saindo de um céu de nuvens douradas à esquerda e descendo para uma planície de capim novo e colinas baixas à direita: um grupo de cinco silhuetas de orixás andando juntas da esquerda para a direita, de cor chapada, sem rosto e sem detalhe, branco, azul-escuro, vermelho e branco, turquesa e verde, sem armas; um pouco atrás delas, no centro-esquerda e um pouco maior, Oxum caminha sozinha, de corpo inteiro em três quartos, passo leve, o olhar sereno e firme, a cabeça erguida; mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia amarelo-ouro #E8B422 ao vento, top creme #FFF1B8, contas e pulseiras de latão, descalça, o abebé na mão direita à altura do peito. Rosto de Oxum entre y 520 e 800; grupo entre y 600 e 1000, x acima de 450. Canto inferior direito: trilha calma. [ESTILO]. Referências ligadas: Oxum → C_oxum.png; cenário ← ep24/.../B1_terra_seca_alto.png. Sem violência, sem arma, sem escuridão.
Câmera (código): travelling lateral acompanhando os orixás e depois Oxum: em L03 sobre o grupo: (0,6, 0,5, zoom 1,2); em L04 desliza para trás, para Oxum: → (0,3, 0,52, zoom 1,4), ease in-out, 10,4 s; tremida leve de passo de 1 px.
Cel: opcional, Oxum (cel de corpo inteiro, de lado) andando devagar da esquerda para a direita a 12 fps, pé em y ≈ 1050, altura 480 px; e as 5 silhuetas como um cel único em fila, andando à frente.
Luz e efeitos: legenda dourada "Oxum" em L04; poeira dourada nos pés; panos em seno leve; glints nas pulseiras e nas contas; sweep de luz da manhã; um brilho de ouro que só ela deixa na terra por onde passa (rastro curto).
Som: passos de vários pares na terra nova (mais leves os dela), vento, um tilintar de pulseiras só quando a câmera chega nela; música de chegada, ampla e calma.
Continuidade: as 5 silhuetas vêm da clareira do P1; Oxum caminha atrás, o que prepara a exclusão do P3.
Corte: seco.
Regras: sem rito; sem arma; Oxum digna e serena; luminoso. Ok.

### P03, A roda se fecha e ela se afasta   [L05, L06] · ~25,0 a 35,8 s (estimado)
Intenção: o momento-chave do enredo: a roda se fecha de costas para ela, e Oxum se afasta sem briga, com a água indo atrás dela.
Narração: L05 "Os homens se reuniram para decidir tudo, mas não deixaram Oxum entrar." L06 "Oxum não brigou. Apenas se afastou, e a água foi com ela."
Imagem: NOVA B3_roda_fecha.png
Prompt da imagem: A mesma clareira de terra nova ocre e dourada ao meio da manhã, plano geral vertical visto de um pouco acima: à esquerda e no centro, a roda de cinco silhuetas coloridas (marfim, azul-escuro, vermelho e branco, turquesa, verde e branco), agora fechada, sentadas bem juntas, de costas para quem vê e para a borda, sem espaço vazio, sem rosto e sem arma; à direita da roda, na beira, Oxum de pé, de lado em três quartos, sozinha, de corpo inteiro, o rosto sereno e firme olhando a roda por um instante, sem raiva e sem lágrima; ela começa a se afastar para a direita por uma margem de capim ao lado de um riacho, a saia amarelo-ouro e o abebé à altura do peito; atrás dela, o riacho de água azul-clara e prata vira uma faixa de brilho que se ergue e a segue como uma fita de água luminosa no ar, deixando o leito do riacho mais baixo e raso. Roda entre y 450 e 950 e x abaixo de 550; Oxum entre y 450 e 1150 e x entre 450 e 800. Canto inferior direito: capim e riacho calmos. [ESTILO]. Referências ligadas: Oxum → C_oxum.png; cenário ← B1_clareira_roda.png e ep24/.../B6_rios_vida.png (o riacho). Sem violência, sem empurrão, sem gesto de raiva, sem arma.
Câmera (código): em L05 fica na roda fechada e se afasta devagar: (0,3, 0,55, zoom 1,3) → (0,4, 0,55, zoom 1,15); em L06 vai para Oxum e acompanha o afastamento, recuando junto: → (0,68, 0,5, zoom 1,0), ease in-out, 10,8 s; sem tremida.
Cel: opcional, Oxum (cel de corpo inteiro, de lado) andando devagar da esquerda para a direita a 12 fps, pé em y ≈ 1120.
Luz e efeitos: a fita de água que a segue como partículas azul-claras e prateadas em S, com glints (a "água foi com ela"); o riacho do fundo diminuindo (máscara de brilho recuando em 4 s); poeira dourada; panos em seno leve; glow dourado nas bordas dela.
Som: vozes abafadas da roda que continuam, sem palavras; o som do riacho se afastando atrás dela, passos leves, um tilintar baixo de pulseiras; música que cai para um tom triste e quente, sem drama.
Continuidade: as mesmas 5 silhuetas, agora fechadas; o riacho que corria à direita no P1; a água que sai com ela explica a seca do P4.
Corte: seco.
Regras: nenhuma briga, nenhum empurrão, nenhuma arma; exclusão só por postura (costas); luminoso. Ok.

### P04, Sem água, nada dá certo   [L07, L08] · ~36,1 a 48,2 s (estimado)
Intenção: mostrar o preço da exclusão: leito seco, sementes paradas, e os orixás calados.
Narração: L07 "Sem ela, nada dava certo. A chuva não vinha e os rios secavam." L08 "As sementes não brotavam, e a conversa dos orixás não levava a lugar nenhum."
Imagem: NOVA B4_leito_seco.png
Prompt da imagem: Um leito de rio seco e rachado em plano baixo, rente ao chão, ao meio-dia de luz pérola e dourada pálida, plano médio-geral vertical: em primeiro plano, a terra ocre e rosa do leito, com rachaduras finas e pedras claras e redondas, e alguns montinhos pequenos de terra com sementes claras (grãos pequenos e redondos) pousadas sem brotar, paradas e sem nenhum verde; o leito segue em curva até o fundo, onde a roda de cinco silhuetas coloridas (marfim, azul-escuro, vermelho e branco, turquesa, verde e branco) está sentada em silêncio, de cabeça baixa, sem rosto e sem arma, longe e pequena; o céu é claro, pérola e dourado pálido, sem nenhuma nuvem e sem escuridão. Rachaduras e sementes entre y 800 e 1350; roda entre y 550 e 800. Canto inferior direito: terra rachada calma. [ESTILO]. Sem personagens em close, sem esqueletos ou ossos, sem animais mortos, sem escuridão. Referência de cenário ligada: ep24/.../B1_terra_seca_alto.png.
Câmera (código): em L07 rente ao chão, empurrando sobre as rachaduras e as sementes: (0,4, 0,85, zoom 1,4); em L08 sobe devagar para a roda ao fundo: → (0,55, 0,5, zoom 1,05), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: ondas de calor muito leves no horizonte; poeira dourada soprando rente ao chão; glints nas sementes; um fio de brilho azul-claro tentando surgir no meio do leito e sumindo (a água que não vem); roda das silhuetas bem parada, só o contorno dourado pulsando devagar.
Som: vento seco e baixo, grãos de terra rolando, silêncio de roda (nenhuma conversa); nota longa, vazia e quente; nenhum som de água.
Continuidade: o leito é o riacho do P3, agora seco; a roda é a mesma, agora sem conversa; leva ao P5 (subida ao Orum).
Corte: seco.
Regras: sem morte de animais, sem ossos, sem escuridão; seca só como terra e sementes; luminoso. Ok.

### P05, A luz que está acima de tudo   [L09, L10] · ~48,5 a 58,0 s (estimado)
Intenção: os orixás buscam a resposta no alto: Olodumarê é só uma luz que pulsa, e a resposta é clara.
Narração: L09 "Cansados, subiram até Olodumarê, a luz que está acima de tudo." L10 "A luz respondeu que, sem Oxum, nada floresceria na terra."
Imagem: NOVA B5_orum_luz.png
Prompt da imagem: O Orum, um céu todo de ouro, com mar de nuvens douradas e pérola e escadas de nuvem subindo, em luz quente, plano geral vertical: no alto, no centro, uma grande esfera de luz dourada e branca (#FFE6A3 e #FFFFFF) sem forma, sem rosto e sem corpo, irradiando raios longos em leque e partículas de luz, enorme e suave; abaixo, em primeiro plano no centro-esquerda, Obatalá de pé e de costas em três quartos, o rosto erguido para a luz, o ancião alto e ereto, barba curta branca, adê de contas brancas com pomba e chorão fino e translúcido (olhos legíveis), bata, saia plissada e manto brancos #F8F6EF voando de leve, três voltas de contas brancas, braceletes de prata, descalço, o opaxorô de três níveis com sininhos e a pomba branca na mão direita, ponta apoiada nas nuvens, a mão esquerda solta ao lado do corpo; atrás dele, em fila e menores, as cinco silhuetas coloridas (marfim, azul-escuro, vermelho e branco, turquesa, verde e branco), sem rosto e sem arma, todas paradas, também olhando a luz. Luz entre y 250 e 750; Obatalá entre y 600 e 1300 e x abaixo de 600. Canto inferior direito: nuvens douradas calmas. [ESTILO]. Referências ligadas: Obatalá → C_obatala.png. Olodumarê só luz, nenhuma forma, nenhum rosto ou mão na luz, sem rito, sem prece, sem escuridão.
Câmera (código): aproxima devagar da luz sobre os ombros de Obatalá: (0,45, 0,6, zoom 1,0) → (0,5, 0,38, zoom 1,4), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Olodumarê" em L09; a esfera de luz pulsa (glow que cresce e volta, em dois pulsos fortes em L10, no ritmo da "resposta"); raios (rays_layer) que se alargam; sinos do opaxorô em glint; nuvens douradas em seno leve; partículas de luz subindo; manto e saia em seno leve.
Som: um zumbido grave, longo e quente da luz (sem voz e sem palavra); sinos do opaxorô; dois pulsos graves e suaves em L10; silêncio dos orixás; música solene e aberta.
Continuidade: Obatalá é o do Ep. 1, em seu papel de guia (roteiro); as 5 silhuetas são as mesmas, agora de pé e olhando para o alto; o Orum dourado é o das primeiras Partes; leva ao P6 (a descida e o chamado).
Corte: seco.
Regras: Olodumarê só luz; postura parada, olhando o céu, sem prece e sem rito; luminoso. Ok.

### P06, Oxum entra na roda   [L11, L12] · ~58,4 a 68,3 s (estimado)
Intenção: a reparação: a roda se abre, Oxum entra, a chuva volta e a terra brota.
Narração: L11 "Então os orixás reconheceram o erro e foram chamar Oxum." L12 "Quando ela entrou na reunião, a chuva voltou e as sementes brotaram."
Imagem: NOVA B6_oxum_entra.png
Prompt da imagem: A mesma clareira, agora ao fim de tarde dourado, em plano médio-geral vertical visto de baixo e de frente, com céu de nuvens pérola e douradas se fechando no alto e uma chuva mansa e fina de gotas de luz dourada e prata caindo; no centro-esquerda, a roda das cinco silhuetas coloridas (marfim, azul-escuro, vermelho e branco, turquesa, verde e branco) aberta e de pé, duas delas afastadas abrindo um vão, os braços soltos ao lado do corpo, sem arma e sem rosto; pelo vão entra Oxum de corpo inteiro, de frente, sereno e radiante, um sorriso calmo, a cabeça erguida e o abebé na mão direita à altura do peito; mulher jovem de uns 24 anos, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia amarelo-ouro #E8B422 e top creme #FFF1B8, contas e pulseiras de latão; em primeiro plano, no chão de terra molhada, de ocre mais profundo e brilhante de chuva, brotos verde-vivo de sementes subindo da terra, com folhinhas abrindo, e pequenas poças que brilham; ao fundo, o riacho de água azul-clara e prata voltando a correr no leito. Rosto de Oxum entre y 450 e 780; brotos entre y 1000 e 1400. Canto inferior direito: chão molhado calmo. [ESTILO]. Referências ligadas: Oxum → C_oxum.png. Sem violência, sem raio, sem tempestade, sem escuridão, sem oferenda.
Câmera (código): sobe da terra molhada e dos brotos até Oxum e a roda: em L11 (0,4, 0,85, zoom 1,4); em L12 → (0,45, 0,5, zoom 1,05), ease in-out, 9,9 s; sem tremida.
Cel: opcional, Oxum (cel de corpo inteiro, de frente) entrando devagar pelo vão da roda a 12 fps, pé em y ≈ 1080, altura ~620 px.
Luz e efeitos: chuva em código (linhas finas e partículas de luz dourada e prata, caindo em diagonal leve), começando em L12 e crescendo em 3 s; brotos crescendo por máscara de revelação de baixo para cima, em 4 s; poças brilhando (glints); glow dourado em volta de Oxum; saia e franja em seno leve.
Som: um passo e depois muitos, chamando (vozes sem palavras ao longe); a primeira gota, depois o som de chuva mansa crescendo; terra molhada; música que resolve e abre, quente e clara.
Continuidade: o mesmo leito e a mesma roda do P4, agora vivos; o riacho que correu atrás dela no P3 volta; leva ao rio cheio do P7.
Corte: seco (a pausa longa vem antes de L13).
Regras: sem briga e sem vingança: a reparação é só o gesto de abrir a roda; chuva mansa; luminoso. Ok.

### P07, O caminho de volta ao céu   [L13] · ~70,0 a 76,1 s (estimado)
Intenção: o gancho: com tudo molhado e vivo, falta ainda um caminho para a água subir de novo.
Narração: L13 "Mas a água da terra ainda precisava de um caminho de volta ao céu."
Imagem: NOVA B7_rio_cheio_ceu.png
Prompt da imagem: Um rio largo e cheio, de água azul-clara e prata, em curva entre margens verdes de capim, árvores novas e brotos, ao fim de tarde dourado, plano geral vertical visto de baixo e rente à água: o rio brilha de ponta a ponta, e acima dele sobe um grande céu de nuvens cheias, pérola e douradas, em colunas altas e suaves, carregadas de chuva, com raios de sol atravessando por entre elas e o céu azul-claro aparecendo em fendas; no horizonte, uma faixa de luz branco-dourada bem aberta. Sem pessoas. Rio entre y 900 e 1500; nuvens entre y 250 e 900. Canto inferior direito: água calma. [ESTILO]. Sem personagens. Sem escuridão, sem tempestade, sem raio, sem arco-íris na imagem (o traço de cor vem em código). Referência de cenário ligada: ep24/.../B6_rios_vida.png (o mesmo rio).
Câmera (código): sobe da água em direção ao céu: (0,5, 0,78, zoom 1,2) → (0,5, 0,25, zoom 1,0), ease in-out, 6,1 s; depois cartela.
Cel: nenhum.
Luz e efeitos: brilho de prata correndo pelo rio; nuvens em deslocamento lento (paralaxe de 2 camadas); no fim, um traço fino e translúcido de cor (faixa de luz com gradiente suave verde-amarelo-rosa, só em código, a poucos pixels de espessura) aparece num vão entre as nuvens, ainda tímido; glow branco-dourado no horizonte; fade suave para dourado na cartela.
Som: rio cheio e calmo, chuva fina que acaba, um arpejo que sobe como se subisse para o céu; uma nota de pergunta que fica; silêncio na cartela.
Continuidade: o mesmo rio que voltou no P6; o traço de cor liga com o arco-íris da Parte 16 (Ep. 30); a cartela abre o Ep. 30.
Corte: fade para a cartela final.
Regras: só natureza e luz; sem escuridão; luminoso. Ok.

## 5. Notas para o Vinicius
1. A exclusão (L05) é só uma roda de costas e a saída calma de Oxum; ninguém é impedido à força, ninguém ri e ninguém ergue arma. Se o P3 parecer pesado demais, abrir um pouco o ângulo da roda para que Oxum não pareça rejeitada com raiva.
2. O roteiro diz "os homens": por isso as 5 silhuetas são masculinas e Oxum é a única mulher. Isso deixa de fora, só neste episódio, orixás mulheres como Iemanjá e Oyá; a narração (L04) é que manda.
3. O Obatalá do P5 é o de `C_obatala.png` (REFAZER FOLHA, ficha 3.1) (o roteiro diz "modelo existente: opaxorô"), em pose parada olhando a luz; a mão esquerda não fica aberta com a palma para cima, para não lembrar gesto de prece.
4. O "traço de cor" no fim do P7 é feito só em código, e não na imagem, para o arco-íris completo ficar guardado para o Ep. 30 (Oxumaré).

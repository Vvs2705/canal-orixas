# Decupagem anime80 · Ep. 47, Origens: Oraniã, o príncipe fundador de Oyó

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep47/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas duas pausas longas do roteiro: depois da L02 e antes da última fala; marcados como estimados); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Viagem e fundação, sem batalha: a espada de Oraniã fica SEMPRE embainhada, na mão direita, junto ao corpo, ponta para baixo (nunca em duelo, nunca erguida). O "céu escuro com raio" do roteiro (P7) vira céu de fim de tarde pérola, rosa e dourado, com uma LUZ dourada distante sobre Oyó (o "raio" é luz dourada, sem rosto nem corpo de Xangô). Camaleão: animal pequeno e calmo, o mesmo do Ep. 46. Sem rito, sem oferenda. Oduduwa só em P2, sentado, rei sereno.

## 1. Ficha do episódio
- Série: Origens: Oraniã. Título: "Oraniã, o príncipe fundador de Oyó". Duração estimada: ~84,8 s de fala (incluídas as 2 pausas longas de 1,4 s) + 7 s de cartela = ~91,8 s (alvo 1:10 a 1:30), estimada. 179 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas depois da L02 (corte P1/P2) e antes da L13 (corte P7/P8).
- Continuidade: Origens ímpar, depois do Ep. 46 (Parte 24, O desafio de Olokun e o camaleão, que termina com a luz subindo para Ifé) e antes do Ep. 48 (Parte 25, os filhos de Oduduwa e os reinos iorubás, que mostra Oraniã seguindo para o norte e fundando Oyó). Reaproveita o camaleão do Ep. 46. Mesma assinatura da série (título "ORIGENS"; herói sozinho olhando o horizonte no fim: aqui, Oraniã de costas olhando a cidade). A cartela final fala da Parte 25.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04', 'L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oraniã (P2, P3, P5, P8; pequeno em P1) | `episodios/ep15/anime80/arte/cenarios/C_orania.png` | folha prevista no Ep. 15 (CRIAR FOLHA lá, ficha 4.8 de `PERSONAGENS_ANIME80.md`, revista em 25/11); reaproveitada aqui. Jovem de ~25 anos, cabeça raspada, adê pequeno de contas brancas e de cristal com UMA pombinha, sem chorão, capa de viagem branco-cru `#EFE6D8` sobre um ombro, faixa branca `#F8F6EF`, uma volta de contas brancas e de cristal, braçadeira de prata, espada curta embainhada na mão direita, ponta para baixo |
| Oduduwa (P2) | `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png` | REFAZER FOLHA (ficha 3.2 do `PERSONAGENS_ANIME80.md`, 25/11): adê alto e cônico de contas brancas com triângulos de cristal, 3 pombinhas e chorão fino, espaçado e translúcido até a altura do nariz (olhos legíveis), linhas verticais de Ifé, pano branco cruzado, pano de cintura branco `#F8F6EF`, 3 voltas de contas brancas e de cristal, braçadeiras e braceletes de prata, concha com terra nas duas mãos (a arte antiga terracota do Ep. 2 não vale mais) |
| Camaleão (P4, P5) | `episodios/ep46/anime80/arte/cenarios/C_camaleao.png` | folha criada no Ep. 46 (CRIAR FOLHA lá, ficha 4.31); verde-claro `#7DB86A`, perfil, cauda enrolada, olhos cônicos |
| Companheiros de Oraniã (P3, P5, P8 ao longe) | `episodios/ep14/anime80/arte/cenarios/C_povo_oyo_homem.png` (e `_mulher`) | folhas do Ep. 14 (CRIAR FOLHA lá); só como silhuetas e figuras pequenas, panos de algodão cru e ocre, trouxas nas costas, sem armas |
| Xangô (P7) | sem folha | só citado em palavra; no quadro só luz dourada; nunca rosto nem corpo |
Sem Olodumarê em corpo. Nada de armas empunhadas.

## 3. Lista de imagens
Novas (7), em `episodios/ep47/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_ife_amanhecer_muralha.png | P01 |
| B2_oduduwa_orania_palacio.png | P02 |
| B3_estrada_companheiros.png | P03 |
| B4_camaleao_terra.png | P04 |
| B5_campos_largos_porsol.png | P05 |
| B6_oyo_nasce_colina.png | P06 |
| B8_orania_costas_oyo.png | P08 |
Reaproveitadas (1): P07 = REUSO de `B6_oyo_nasce_colina.png` deste mesmo episódio (vista de colina, céu grande em cima: a câmera sobe para o céu). Folhas a gerar antes das cenas: as pendentes dos Ep. 14, 15 e 46 (`C_orania.png`, `C_povo_oyo_homem.png`, `C_camaleao.png`).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "ORANIÃ, O PRÍNCIPE" / "FUNDADOR DE OYÓ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oraniã" em L04, "Oyó" em L10, "Xangô" em L12 (Oduduwa e Ifé já constam).
- Final (do roteiro): "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 25" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Ifé ao amanhecer   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: Abrir com a cidade de onde tudo parte e a ideia de um príncipe: manhã de promessa, muralha terracota.
Narração: L01 "Um príncipe saiu de Ifé com uma ideia: fundar uma cidade só dele." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_ife_amanhecer_muralha.png
Prompt da imagem: Amanhecer dourado e rosa sobre a cidade de Ifé, plano geral vertical, câmera baixa diante da muralha: uma grande muralha curva de barro terracota `#B5643C` com um portão de arco, casas redondas de barro claro e telhado de palha dourada atrás dela, torres de barro baixas, palmeiras, fumaça fina de cozinhas subindo, praça cheia de luz; céu rosa, dourado e azul-claro com nuvens suaves; no portão, bem pequeno, um jovem viajante de capa branco-cru com uma trouxa, de costas, saindo (quase só silhueta, sem detalhe de rosto); estrada de terra clara saindo do portão para a esquerda; pássaros ao longe. Muralha entre y 600 e 1200; viajante pequeno em x 300 a 380, y 1000 a 1150. Canto inferior direito: campo e estrada calmos. [ESTILO]. Referências ligadas: viajante → `C_orania.png` (só a silhueta e a capa branco-cru); muralha ← ep15 `B2_orania_ife.png` (se existir). Sem batalha, sem armas à vista, sem preto.
Câmera (código): sobe devagar da estrada para a muralha e o céu: (0,5, 0,75, zoom 1,2) → (0,5, 0,35, zoom 1,0), ease in-out, ~13,0 s; sem tremida.
Cel: opcional: Oraniã (recorte, pequeno) andando de costas para fora do portão a 12 fps.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de sol baixo vindo da direita; poeira dourada; fumaça em partículas; pássaros em partículas; glints no barro.
Som: manhã de cidade: galos, passarinhos, tambor distante muito suave, vento; um sino grave com o título; música de mistério e esperança.
Continuidade: abre o episódio; a muralha e a estrada voltam no P8 (de longe); leva ao P2 (palácio) após a pausa longa.
Corte: fusão curta.
Regras: sem rito; luminoso. Ok.

### P02, O pai rei e o filho inquieto   [L03, L04, L05] · ~14,7 a 34,5 s (estimado)
Intenção: O desejo de Oraniã: o filho jovem de olhar inquieto diante do pai rei, querendo um reino só dele.
Narração: L03 "Na versão de Johnson, o rei Oduduwa governava Ifé, a cidade onde tudo começou." L04 "Ele tinha um filho jovem, de passo firme e olhar inquieto, chamado Oraniã." L05 "Oraniã queria mais do que esperar o trono do pai. Queria um reino para chamar de seu."
Imagem: NOVA B2_oduduwa_orania_palacio.png
Prompt da imagem: Plano médio vertical, no pátio coberto do palácio de Ifé, paredes de barro terracota com desenhos em relevo, colunas de madeira clara, luz dourada da manhã entrando por uma abertura redonda: no centro-esquerda, sentado num trono largo e baixo de barro e madeira, Oduduwa: homem adulto, forte e digno, pele marrom-escura, linhas verticais finas e brancas na bochecha e na têmpora, adê alto e cônico de contas brancas com triângulos e losangos de contas de cristal, três pombinhas brancas e chorão de contas brancas fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), torso nu com pano branco cruzado, pano de cintura longo branco `#F8F6EF`, três voltas de contas brancas e de cristal, braçadeiras e braceletes de prata, a concha espiral grande segura nas duas mãos, apoiada no colo, olhar firme; ao lado dele, de pé e um pouco à direita, Oraniã: jovem de ~25 anos, mais magro, cabeça raspada, adê pequeno de contas brancas com uma pombinha, sem chorão, capa de viagem branco-cru sobre um ombro, faixa branca, espada curta embainhada na mão direita, ponta para baixo, olhar inquieto voltado para fora, postura de quem quer partir. Rostos entre y 450 e 750. Canto inferior direito: chão de barro claro calmo. [ESTILO]. Referências ligadas: Oduduwa → `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png`; Oraniã → `episodios/ep15/anime80/arte/cenarios/C_orania.png`. Sem violência, sem espada à mostra, sem duelo, sem preto.
Câmera (código): aproxima devagar, do pai para o filho: (0,35, 0,6, zoom 1,1) → (0,60, 0,5, zoom 1,35), ease in-out, ~19,8 s; sem tremida.
Cel: opcional: Oduduwa e Oraniã (recortes) respirando; Oraniã com o peso passando de um pé a outro.
Luz e efeitos: raio de luz dourada da abertura redonda; poeira dourada flutuando; glints na prata e nas contas; legenda dourada "Oraniã" em L04.
Som: pátio calmo, vento, passos ao longe, uma nota grave de realeza; música de pensamento; um fio de flauta em L05.
Continuidade: Oduduwa da folha (adê, concha); Oraniã com adê pequeno e capa branco-cru (não confundir com o pai); leva ao P3.
Corte: seco.
Regras: Oduduwa rei sereno; sem rito; espada embainhada; luminoso. Ok.

### P03, A estrada para o norte   [L06, L07] · ~34,9 a 46,1 s (estimado)
Intenção: A partida e o aprendizado: Oraniã e os companheiros caminham para a câmera, cada trecho uma lição.
Narração: L06 "Então partiu de Ifé, com seus companheiros, e seguiu para o norte." L07 "Na estrada, encontrou outros povos e outras cidades, e aprendeu com cada caminho."
Imagem: NOVA B3_estrada_companheiros.png
Prompt da imagem: Plano vertical, câmera baixa de frente, numa longa estrada de terra clara que vem do horizonte em curva suave entre savana dourada, capim alto e árvores de copa larga, céu de fim de manhã azul-claro com nuvens douradas; vindo na direção da câmera, andando juntos: na frente, centro-esquerda, Oraniã (jovem de ~25 anos, cabeça raspada, adê pequeno de contas brancas com uma pombinha, sem chorão, capa de viagem branco-cru sobre um ombro, faixa branca, contas brancas, prata, espada embainhada na mão direita com a ponta para baixo, passo firme e calmo, olhar à frente), e atrás dele três companheiros pequenos em figuras simples de algodão cru e ocre, trouxas nas costas, em contraluz dourado, rostos sem detalhe; em volta, aldeias de casas redondas ao longe, um rebanho distante e um poço de pedra. Oraniã entre x 250 e 600, y 450 a 1250, rosto y 450 a 750. Canto inferior direito: poeira e capim calmos. [ESTILO]. Referências ligadas: Oraniã → `C_orania.png`; companheiros → `C_povo_oyo_homem.png` (silhuetas). Sem armas empunhadas, sem armadura, sem preto.
Câmera (código): empurra devagar em direção ao grupo e depois acompanha para a direita: (0,45, 0,65, zoom 1,1) → (0,55, 0,50, zoom 1,4), ease in-out, ~11,2 s; sem tremida.
Cel: opcional: Oraniã (recorte `C_orania.png`) andando no lugar a 12 fps, pé em (400, 1250), altura 760 px; companheiros em silhueta atrás.
Luz e efeitos: poeira dourada levantada dos passos; capim em seno; raios de sol; sweep de luz; pássaros em partículas.
Som: passos na terra, vento no capim, uma flauta curta e melodiosa, cigarras ao longe; música de caminhada e descoberta.
Continuidade: Oraniã do P2, agora de viagem; a estrada leva ao P4 (um camaleão à frente).
Corte: seco.
Regras: sem armas empunhadas; luminoso. Ok.

### P04, O camaleão guia   [L08] · ~46,5 a 52,5 s (estimado)
Intenção: Numa das versões, o guia é pequeno e sem pressa: o camaleão na terra, calmo, abrindo caminho.
Narração: L08 "Numa das versões, um camaleão andava à frente dele, devagar, sem nunca ter pressa."
Imagem: NOVA B4_camaleao_terra.png
Prompt da imagem: Close na estrada, câmera rente ao chão, de lado: um camaleão pequeno, verde-claro `#7DB86A`, de perfil, com uma pata levantada no meio do passo, cauda enrolada, olhos cônicos girando, caminhando devagar sobre terra clara e seca marcada por pegadas pequenas, tufos de capim dourado e pedrinhas brilhando; ao fundo, bem desfocado, a estrada e os pés e a barra da capa branco-cru de Oraniã e dos companheiros um pouco atrás (só pés e panos, sem rostos); luz de fim de manhã, poeira dourada. Camaleão entre x 150 e 600, y 850 a 1150. Canto inferior direito: terra e capim calmos. [ESTILO]. Referências ligadas: camaleão → `C_camaleao.png`. Sem animal assustador, sem olho vermelho, sem língua, sem preto.
Câmera (código): acompanha o passo de lado, para a direita: (0,30, 0,62, zoom 1,2) → (0,60, 0,60, zoom 1,3), ease in-out, ~6,1 s; sem tremida.
Cel: CEL `C_camaleao.png`, pé em (300, 1100) até (520, 1100), altura 300 px, balanço lento a 12 fps.
Luz e efeitos: poeira dourada nos passos; capim em seno; glints na terra.
Som: passos muito leves e lentos, vento, um inseto ao longe; música calma e curiosa.
Continuidade: o camaleão do Ep. 46; Oraniã e os companheiros atrás; leva ao P5 (o camaleão para).
Corte: seco.
Regras: luminoso. Ok.

### P05, O animal para   [L09] · ~52,9 a 59,4 s (estimado)
Intenção: A escolha da terra: o camaleão para e a câmera se abre para campos largos, ao pôr do sol.
Narração: L09 "Oraniã seguia o camaleão, até que o pequeno animal parou numa terra de campos largos."
Imagem: NOVA B5_campos_largos_porsol.png
Prompt da imagem: Plano aberto vertical de fim de tarde: campos largos e ondulados de capim dourado e verde até um horizonte baixo, rios finos brilhando, árvores de copa larga espalhadas, céu enorme em rosa, dourado e lilás com nuvens suaves e o sol baixo; em primeiro plano, esquerda, sobre uma pedra baixa, o camaleão pequeno e verde-claro, parado, de perfil, virado para os campos, olhos girando; ao longe, no meio do caminho, Oraniã (capa branco-cru, adê pequeno) e os companheiros pequenos, de pé, parados, olhando a paisagem; luz quente rasante. Camaleão entre x 100 e 420, y 950 a 1150; Oraniã pequeno em x 450 a 520, y 800 a 900. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: camaleão → `C_camaleao.png`; Oraniã (pequeno) → `C_orania.png`. Sem armas à vista, sem preto.
Câmera (código): abre devagar do animal para a paisagem: (0,25, 0,70, zoom 1,4) → (0,50, 0,45, zoom 1,0), ease in-out, ~6,5 s; sem tremida.
Cel: opcional: camaleão (recorte) parado, só os olhos girando.
Luz e efeitos: sweep de luz dourada do pôr do sol; poeira dourada; capim em seno; glints nos rios; pássaros em partículas.
Som: a paisagem abrindo: vento largo, um acorde que se abre, pássaros; música ampla e emocionada.
Continuidade: o camaleão do P4, agora parado; os campos do P5 viram a cidade no P6.
Corte: seco.
Regras: luminoso. Ok.

### P06, Oyó nasce   [L10, L11] · ~59,8 a 72,3 s (estimado)
Intenção: A fundação: casas de barro surgindo, uma cidade que vira um grande reino, vista de uma colina com o céu aberto.
Narração: L10 "Ali, Oraniã entendeu que o lugar estava escolhido, e fundou a cidade de Oyó." L11 "Com o tempo, Oyó cresceu e virou um dos maiores reinos do povo iorubá."
Imagem: NOVA B6_oyo_nasce_colina.png
Prompt da imagem: Vista elevada, de uma colina, ao fim da tarde, plano vertical com céu grande: na metade de baixo (y 800 a 1500), uma cidade nascendo em campos largos, casas redondas e retangulares de barro terracota com telhado de palha dourada, ruas de terra clara em círculos, uma grande praça central, árvores, pessoas minúsculas trabalhando e carregando, fumaça fina; Oraniã pequeno no primeiro plano esquerdo, de costas, na colina, de capa branco-cru e adê pequeno, apontando o chão com a mão esquerda e a espada embainhada na direita, ponta para baixo; na metade de cima (y 250 a 800), um céu enorme e luminoso em rosa, dourado, pérola e lilás, com nuvens grandes e altas e raios de sol atravessando; horizonte em y 800. Cidade entre x 100 e 900; Oraniã em x 150 a 300, y 600 a 950. Canto inferior direito: telhados e campo calmos. [ESTILO]. Referências ligadas: Oraniã → `C_orania.png` (de costas, pequeno). Sem violência, sem armas empunhadas, sem preto.
Câmera (código): lenta, uma espiral de câmera simulada (pan curvo), da colina para a cidade: (0,25, 0,70, zoom 1,1) → (0,65, 0,75, zoom 1,35), ease in-out, ~12,5 s; sem tremida.
Cel: opcional: pessoas e fumaça em partículas; Oraniã (recorte) parado olhando.
Luz e efeitos: fumaça subindo em partículas; poeira dourada; sweep de luz de fim de tarde; glints nas telhas; legenda dourada "Oyó" em L10.
Som: uma cidade nascendo: martelos de madeira, vozes distantes, tambor suave, vento; música crescendo, orgulhosa e calorosa.
Continuidade: os campos do P5 agora com casas; a imagem inteira é reusada no P7 (câmera sobe ao céu); leva ao P7.
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P07, A luz sobre Oyó   [L12] · ~72,6 a 79,6 s (estimado)
Intenção: O futuro: Xangô, o senhor do trovão, só como luz dourada distante no céu de fim de tarde.
Narração: L12 "Mais tarde, quem subiria ao trono de Oyó seria seu filho Xangô, o senhor do trovão."
Imagem: REUSO B6_oyo_nasce_colina.png (deste episódio)
Prompt da imagem: (reuso, não gerar de novo.) O céu enorme da metade de cima da imagem recebe, em código, uma luz dourada distante (um "raio" feito de luz dourada e branca, fino, ramificado, sem rosto, sem corpo), caindo suave sobre o horizonte de Oyó.
Câmera (código): sobe da cidade para o céu: (0,50, 0,70, zoom 1,3) → (0,50, 0,22, zoom 1,0), ease in-out, ~7,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: faixa de luz dourada em zigue-zague caindo do alto no horizonte, pulsando duas vezes, com flash dourado curto (nunca branco-azulado, nunca escuro); nuvens com recorte dourado; legenda dourada "Xangô" em L12; glow dourado sobre a cidade.
Som: um trovão grave e longo, longe, e o som alto e claro de uma pedra batendo no metal (energia, não ameaça); depois silêncio; música épica e calorosa.
Continuidade: a cidade do P6; leva ao P8 (após a pausa longa de 1,4 s, a luz some e o céu volta a pérola).
Corte: fusão longa na pausa.
Regras: Xangô só em palavra e luz, sem corpo nem rosto; sem céu escuro (é fim de tarde pérola e dourado); luminoso. Ok.

### P08, O fundador olha a cidade   [L13] · ~81,3 a 84,8 s (estimado)
Intenção: A assinatura de Origens: o herói sozinho, de costas, olhando o horizonte e a cidade que ele fundou.
Narração: L13 "A saga da criação continua na Parte 25."
Imagem: NOVA B8_orania_costas_oyo.png
Prompt da imagem: Plano geral vertical ao fim da tarde, numa colina baixa: no centro-esquerda, Oraniã de costas e em três quartos, jovem de ~25 anos, cabeça raspada, adê pequeno de contas brancas com uma pombinha, sem chorão, capa de viagem branco-cru `#EFE6D8` ao vento sobre um ombro, faixa branca, braçadeira de prata, a espada curta embainhada na mão direita, ponta para baixo, junto à perna, a postura ereta, olhando a cidade de Oyó lá embaixo e o horizonte; Oyó brilhando ao longe, casas de barro com telhados dourados e fumaça fina, e um camaleão pequeno e verde-claro sentado a seus pés, olhando também; céu rosa, dourado e lilás com nuvens suaves, uma pérola de luz no horizonte. Cabeça de Oraniã entre y 450 e 750, horizonte em y 800. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: Oraniã → `C_orania.png`; camaleão → `C_camaleao.png`; cenário ← B6_oyo_nasce_colina.png. Sem duelo, sem prece, sem rito, sem preto.
Câmera (código): sobe devagar pelo horizonte até o céu: (0,40, 0,65, zoom 1,4) → (0,50, 0,35, zoom 1,0), ease in-out, ~3,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: capa em seno; sweep dourado do entardecer; pérola do horizonte pulsando; pássaros em partículas; fade suave para dourado na cartela.
Som: vento nas vestes, cidade ao longe, uma nota grave e orgulhosa; silêncio na cartela.
Continuidade: Oraniã do P2, P3 e P6; o camaleão do P5 de volta; abre a Parte 25 (Ep. 48), em que Oraniã segue para o norte e funda Oyó, junto de outros príncipes.
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; espada embainhada; luminoso. Ok.

## 5. Notas para o Vinicius
1. O roteiro pede "céu escuro com um raio distante" no P7: virou fim de tarde pérola e dourado com uma luz dourada fina, para manter visual luminoso e sem imagem de Xangô.
2. Cores de Oraniã: sem referência pública de culto (ver ficha 4.8); ficha 4.8 revista em 25/11: segue a linhagem branca do Oduduwa novo (capa branco-cru, contas brancas, prata), nada de terracota.
3. P7 reaproveita a imagem do P6 (céu grande em cima); se a geração do P6 sair sem céu suficiente, gerar B7 nova (8ª imagem nova).
4. Pendência do roteiro: Johnson (página a conferir) e se o camaleão guia aparece na fonte (aqui marcado como "numa das versões").

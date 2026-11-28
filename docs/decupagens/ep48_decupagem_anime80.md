# Decupagem anime80 · Ep. 48, A Criação, Parte 25: Os filhos de Oduduwa e os reinos iorubás

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep48/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas duas pausas longas do roteiro: depois da L02 e antes da última fala; marcados como estimados); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de partida e de mapa, tudo em paz: ninguém luta, ninguém aparece armado (grupos com trouxas, sem armas). Oduduwa é o rei idoso e sereno (homem e rei, como na saga). Os "príncipes" são jovens com o corpo dos humanos de barro (algodão cru, pele marrom quente) mais a capa de viagem branco-cru e a coroa de contas brancas e de cristal (a herança do Oduduwa, branco, fichas 3.2 e 4.38; revisão de 25/11). O mapa é um relevo estilizado de savana, rios e mata, SEM texto, SEM nomes, SEM fronteiras modernas; as rotas e cidades "acendem" em código com luz dourada. Os reinos seguem o roteiro (Johnson, a conferir): Ketu a oeste, Benin ao sul, Oyó ao norte de Ifé, no mapa norte em cima. O "mundo lá fora" é só horizonte de luz.

## 1. Ficha do episódio
- Série: A Criação, Parte 25. Título: "Os filhos de Oduduwa e os reinos iorubás". Duração estimada: ~80,0 s de fala (incluídas as 2 pausas longas de 1,4 s) + 7 s de cartela = ~87,0 s (alvo 1:10 a 1:30), estimada. 168 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas depois da L02 (corte P1/P2) e antes da L13 (corte P7/P8). Os P5, P6 e P7 usam o MESMO mapa (B5), acendendo uma rota diferente em código.
- Continuidade: pareia com o Ep. 47 (Origens: Oraniã), que vem antes (Oraniã funda Oyó); mostra o quadro maior: os outros príncipes e a mesma Ifé. Mesma série "A Criação" (título "PARTE 25"). O P8 volta a Ifé e abre o gancho do destino para a Parte 26 (a escolha das cabeças): a câmera sobe e pausa no céu.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12', 'L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oduduwa idoso (P2) | `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png` + variante `episodios/ep48/anime80/arte/cenarios/C_oduduwa_idoso.png` | **CRIAR FOLHA** (ficha 4.32; variante de `C_oduduwa.png`, que é REFAZER FOLHA pela ficha 3.2; só se a geração com `C_oduduwa.png` ligado e "mais velho" não segurar o rosto): mesmo adê cônico de contas brancas com 3 pombinhas e chorão fino, espaçado e translúcido até o nariz (olhos legíveis), mesmas linhas de Ifé, mesmo pano branco cruzado e pano de cintura branco `#F8F6EF`, contas brancas e de cristal e prata, mas ANCIÃO: ~70 anos, mais magro, ombros ainda largos, rugas fundas, barba curta e cabelo curto branco-prateados aparecendo sob o adê, olhar sereno e cansado, sentado, concha em repouso no colo |
| Príncipes e princesas (P2, P3, P4) | `episodios/ep06/anime80/arte/cenarios/C_homem_barro.png` e `C_mulher_barro.png` | folhas do Ep. 6 (CRIAR FOLHA lá); aqui com capa de viagem branco-cru `#EFE6D8`, faixa branca `#F8F6EF` e coroa de contas brancas e de cristal (versão pequena do adê do pai, uma pombinha, sem chorão; ficha 4.38); sem armas |
| Oraniã (P2, P3 como um dos príncipes) | `episodios/ep15/anime80/arte/cenarios/C_orania.png` | folha prevista no Ep. 15; um dos jovens, o de adê pequeno e espada embainhada ponta para baixo (única arma, em repouso) |
| Crianças netas (P2) | sem folha | duas crianças de algodão cru, sentadas, versão pequena do corpo de barro |
| Coroa de contas (P4) | sem folha | objeto de cenário: adê pequeno cônico de contas brancas `#F8F6EF` com losangos e triângulos de cristal (ficha 4.38), franja curta branca, uma pombinha; sem véu, sem búzios |
| Mapa em relevo (P5 a P7) | sem folha | cenário (B5) |
Sem Olodumarê, sem Obatalá em quadro.

## 3. Lista de imagens
Novas (7), em `episodios/ep48/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_ife_coroas_luz.png | P01 |
| B2_oduduwa_idoso_filhos.png | P02 |
| B3_portao_partida.png | P03 |
| B4_coroa_contas_close.png | P04 |
| B5_mapa_relevo.png | P05 (também P06) |
| B8_ife_ponto_dourado.png | P08 |
| B7_mapa_recua.png | P07 (vista do mapa mais alta e aberta, com mais cidades apagadas para acender) |
Reaproveitadas (1): P06 = REUSO de `B5_mapa_relevo.png` deste mesmo episódio (a câmera vai para o sul). Se o dono quiser 2 imagens de mapa, gerar também uma B6 própria (8ª nova). Folhas a gerar antes das cenas: `C_oduduwa_idoso.png` (se preciso) e as pendentes dos Ep. 6 e 15.

## 4. Cartelas
- Abertura: "PARTE 25" (dourado, 50) + "OS FILHOS DE ODUDUWA" / "E OS REINOS IORUBÁS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ketu" em L07, "Benin" em L08 (Oduduwa, Ifé, Oraniã e Oyó já constam).
- Final (do roteiro): "NA PARTE 26" / "A ESCOLHA DAS CABEÇAS" / "SIGA O CANAL". Entra ~0,4 s depois de L13 (a L13 faz a pergunta do destino).

---

### P01, De uma cidade, coroas para o mundo   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: Abrir com a imagem do episódio: uma só cidade e fios de luz coroada saindo em todas as direções.
Narração: L01 "De uma única cidade, saíram coroas para todos os cantos do mundo iorubá." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_ife_coroas_luz.png
Prompt da imagem: Vista aérea inclinada de Ifé ao amanhecer, plano vertical: uma cidade circular de muralha de barro terracota, casas redondas de barro claro e telhado de palha dourada, uma praça central cheia de luz e um palácio de barro com telhado cônico, árvores e campos em volta; do centro da cidade saem, em todas as direções, finos fios de luz dourada que se espalham sobre a savana, rios e colinas, e cada fio termina numa pequena coroa cônica de contas feita de luz, flutuando no ar; céu rosa, dourado e azul-claro com nuvens suaves, raios de sol. Cidade entre y 700 e 1300, coroas distribuídas em volta. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: nenhuma (cenário); cidade ← ep47 `B1_ife_amanhecer_muralha.png`. Sem batalha, sem armas, sem texto, sem preto.
Câmera (código): desce devagar do céu para a cidade: (0,5, 0,25, zoom 1,0) → (0,5, 0,70, zoom 1,3), ease in-out, ~13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; fios dourados "crescendo" do centro para fora em código (sweep radial); coroas de luz pulsando; poeira dourada; pássaros em partículas.
Som: manhã de cidade, vento largo, sinos e um tambor suave; um sino grave com o título; música majestosa e de mistério.
Continuidade: abre o episódio; Ifé volta no P2 e no P8; leva ao P2 após a pausa longa.
Corte: fusão curta.
Regras: sem rito; luminoso. Ok.

### P02, O rei envelhece em Ifé   [L03, L04] · ~14,7 a 27,7 s (estimado)
Intenção: O tempo passando: Oduduwa idoso e sereno, cercado por filhos e netos; a família que cresce.
Narração: L03 "Na versão de Johnson, o rei Oduduwa envelheceu em Ifé, cercado por filhos e netos." L04 "A família crescia, e o mundo lá fora era grande demais para ficar parado."
Imagem: NOVA B2_oduduwa_idoso_filhos.png
Prompt da imagem: Plano médio vertical, no pátio coberto do palácio de Ifé, paredes de barro terracota com relevos, colunas de madeira clara, luz dourada do fim da manhã: no centro-esquerda, sentado num trono largo e baixo de barro e madeira, Oduduwa idoso, de uns 70 anos, mais magro mas de ombros largos, pele marrom-escura com rugas fundas e linhas verticais finas e brancas na bochecha, barba curta e cabelo curto brancos aparecendo sob o adê, adê alto e cônico de contas brancas com triângulos e losangos de contas de cristal, três pombinhas brancas e chorão de contas brancas fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), torso nu com pano branco cruzado, pano de cintura longo branco `#F8F6EF`, três voltas de contas brancas e de cristal, braçadeiras e braceletes de prata, a concha espiral em repouso no colo, nas duas mãos, olhar sereno e cansado; em volta dele, filhos e netos: de pé, à direita, três jovens (um homem de capa branco-cru e adê pequeno, uma mulher de algodão cru com faixa branca, um jovem de coroa de contas) e, sentadas no chão aos pés dele, duas crianças de algodão cru; todos de rosto sereno e atentos a ele. Oduduwa entre x 100 e 550, y 450 a 1350, rosto y 450 a 750; família em x 450 a 900, y 600 a 1250. Canto inferior direito: chão de barro claro calmo. [ESTILO]. Referências ligadas: Oduduwa → `C_oduduwa.png` (e `C_oduduwa_idoso.png` se existir); jovens → `C_homem_barro.png`, `C_mulher_barro.png`; Oraniã (o de adê pequeno) → `C_orania.png`. Sem armas, sem violência, sem rito, sem preto.
Câmera (código): lenta, do rei para os jovens: (0,30, 0,60, zoom 1,2) → (0,60, 0,55, zoom 1,3), ease in-out, ~13,0 s; sem tremida.
Cel: opcional: Oduduwa (recorte) respirando; crianças balançando os pés a 12 fps.
Luz e efeitos: raio de luz dourada da abertura redonda; poeira dourada; glints nas contas e na prata.
Som: pátio calmo, vozes baixas de crianças, vento, passos suaves; música terna e de passagem do tempo.
Continuidade: Oduduwa da folha, envelhecido; a família cresce e aponta para o P3 (os grupos partem).
Corte: seco.
Regras: rei sereno; sem violência; sem rito; luminoso. Ok.

### P03, O mundo é grande demais   [L05] · ~28,0 a 33,2 s (estimado)
Intenção: A decisão: o conselho em paz de quem sente o mundo lá fora chamando.
Narração: L05 "Então os descendentes de Oduduwa partiram de Ifé, cada um numa direção."
Imagem: NOVA B3_portao_partida.png
Prompt da imagem: Plano geral vertical, no grande portão de arco de Ifé (muralha de barro terracota, luz dourada do início da tarde), visto de lado e um pouco de cima: saindo do portão em fila, em direções diferentes por três estradas de terra clara que se abrem em leque pela savana, pequenos grupos de viajantes: em cada grupo, na frente, um jovem príncipe de capa branco-cru `#8E4A2F`, faixa branca e coroa pequena de contas brancas e de cristal, e atrás dele quatro ou cinco companheiros de algodão cru com trouxas nas costas e potes de viagem de palha; todos caminhando com calma, rostos pequenos e serenos; ao longe, à esquerda, a luz do horizonte; no portão, algumas pessoas de Ifé acenando de longe. Grupos em x 80 a 800, y 500 a 1200. Canto inferior direito: capim e terra calmos. [ESTILO]. Referências ligadas: príncipes → `C_homem_barro.png` (capa e coroa pequenas); Oraniã entre eles → `C_orania.png`; muralha ← B1_ife_coroas_luz.png. Sem armas, sem armadura, sem preto.
Câmera (código): lateral, acompanha os grupos para a direita: (0,20, 0,60, zoom 1,2) → (0,75, 0,60, zoom 1,2), ease in-out, ~5,2 s; sem tremida.
Cel: opcional: grupos de figuras pequenas (recortes) andando a 12 fps em três trilhas.
Luz e efeitos: poeira dourada levantada dos passos; capim em seno; sweep de luz; pássaros em partículas.
Som: passos de muitos pés na terra, vozes ao longe, vento, um tambor suave de caminhada; música de partida, amplo e esperançosa.
Continuidade: a muralha do P1 e os jovens do P2; as coroas do P4 saem destes príncipes; leva ao P4.
Corte: seco.
Regras: sem armas; luminoso. Ok.

### P04, A coroa de contas   [L06] · ~33,6 a 39,7 s (estimado)
Intenção: A marca da origem: cada príncipe leva uma coroa de contas, sinal de que vem do primeiro rei.
Narração: L06 "Cada príncipe levou uma coroa de contas, sinal de que vinha do primeiro rei."
Imagem: NOVA B4_coroa_contas_close.png
Prompt da imagem: Close em primeiro plano, vertical: uma pequena coroa cônica de contas, nas duas mãos de um jovem príncipe à altura do peito, as mãos parcialmente à frente, a coroa de contas brancas `#F8F6EF` com triângulos e losangos de contas de cristal e franja curta de contas brancas na borda, uma única pombinha branca de contas no topo, brilhando; o jovem de rosto sereno e orgulhoso, pele marrom quente, cabeça raspada, olhando a coroa, parado, em meio-corpo (rosto entre y 400 e 650), capa de viagem branco-cru no ombro; fundo desfocado do pátio de Ifé em luz dourada, poeira e glints. Mãos e coroa entre y 700 e 1100. Canto inferior direito: capa e fundo calmos. [ESTILO]. Referências ligadas: príncipe → `C_homem_barro.png` (rosto e corpo); coroa ← adê do `C_oduduwa.png` (versão pequena). Sem búzios, sem rito, sem colocação da coroa na cabeça, sem preto.
Câmera (código): empurra devagar para a coroa: (0,45, 0,55, zoom 1,1) → (0,45, 0,62, zoom 1,5), ease in-out, ~6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: glints correndo pelas contas, uma a uma; glow dourado em volta da coroa; poeira dourada.
Som: um tilintar suave de contas, uma nota clara; música simples e solene.
Continuidade: a coroa é a versão pequena do adê do Oduduwa do P2; leva ao P5 (o mapa).
Corte: fusão curta.
Regras: postura parada olhando a coroa (nada de coroação nem gesto de rito); luminoso. Ok.

### P05, Para o oeste: Ketu   [L07] · ~40,0 a 44,8 s (estimado)
Intenção: O primeiro caminho: uma faixa de luz segue para o oeste e acende o reino de Ketu.
Narração: L07 "Um seguiu para o oeste e fundou o reino de Ketu."
Imagem: NOVA B5_mapa_relevo.png
Prompt da imagem: Mapa em relevo, visto de cima e levemente inclinado, plano vertical, norte para cima: terreno estilizado de savana dourada, colinas suaves de barro e verde, mata mais escura e verde ao sul, rios finos e brilhantes em azul-turquesa e prata, tudo com textura de modelo em barro iluminado por luz dourada rasante; no centro, Ifé como uma pequena cidade muralhada com um ponto dourado grande brilhando; três rotas de fios de luz pálida e apagada saindo de Ifé: uma para a esquerda (oeste), terminando numa pequena cidade de miniatura apagada em x 130 a 300, y 800; uma para baixo (sul), terminando noutra em x 300 a 500, y 1200; uma para cima (norte), terminando noutra em x 450 a 650, y 450; mais cinco ou seis pequenas cidades de miniatura apagadas espalhadas; sem texto, sem nomes, sem fronteiras, sem linhas de país, sem bússola. Ifé em x 450 a 600, y 800 a 900. Canto inferior direito: terreno calmo. [ESTILO]. Referências ligadas: nenhuma (cenário). Sem armas, sem preto, sem mapa moderno.
Câmera (código): parte de Ifé e vai para o oeste: (0,50, 0,50, zoom 1,0) → (0,22, 0,50, zoom 1,4), ease in-out, ~4,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: faixa de luz dourada (`sweep`) correndo de Ifé para o oeste e `glow_at` no ponto de Ketu (x 215, y 800 da imagem) acendendo com pulso; legenda dourada "Ketu"; partículas douradas seguindo a faixa.
Som: um fio de luz (som subindo), um sino claro ao acender o ponto; música de descoberta, cordas leves.
Continuidade: o mapa nasce aqui e fica igual nos P6 e P7; leva ao P6.
Corte: seco.
Regras: mapa sem texto e sem fronteira moderna; luminoso. Ok.

### P06, Para o sul: Benin   [L08] · ~45,2 a 50,4 s (estimado)
Intenção: O segundo caminho: a mesma faixa desce e acende Benin.
Narração: L08 "Outro desceu para o sul, e ali nasceu o reino de Benin."
Imagem: REUSO B5_mapa_relevo.png (deste episódio)
Prompt da imagem: (reuso, não gerar de novo.) O ponto de Ketu fica aceso; um novo fio de luz desce de Ifé para o sul e acende a cidade em x 300 a 500, y 1200 da imagem.
Câmera (código): de Ketu volta por Ifé e desce: (0,22, 0,50, zoom 1,4) → (0,40, 0,75, zoom 1,4), ease in-out, ~5,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: faixa de luz dourada correndo para o sul, `glow_at` em Benin pulsando; o ponto de Ketu fica aceso com brilho suave; legenda dourada "Benin".
Som: o mesmo som do P5 um tom acima; sino claro ao acender; música continua.
Continuidade: mesmo mapa; Ketu aceso; leva ao P7.
Corte: seco.
Regras: ok.

### P07, Para o norte, e mais cidades   [L09, L10] · ~50,7 a 61,1 s (estimado)
Intenção: A fundação se espalha: Oyó ao norte e outras cidades, cada uma com o seu rei e a sua história.
Narração: L09 "Oraniã seguiu para o norte e fundou Oyó." L10 "Outros ergueram mais cidades, e cada cidade ganhou o seu rei e a sua história."
Imagem: NOVA B7_mapa_recua.png
Prompt da imagem: O mesmo mapa em relevo do P5, agora visto um pouco mais de cima e mais aberto, plano vertical, norte para cima: terreno estilizado de savana dourada, colinas de barro e verde, rios brilhantes, Ifé como ponto dourado no centro; as rotas e cidades de Ketu (oeste) e Benin (sul) já acesas em dourado; a rota para o norte ainda apagada, terminando na cidade de Oyó em x 450 a 650, y 450; e muitas pequenas cidades de miniatura apagadas espalhadas por todo o relevo, em todas as direções (pontos prontos para acender); sem texto, sem nomes, sem fronteiras, sem bússola. Ifé em x 450 a 600, y 800 a 900. Canto inferior direito: terreno calmo. [ESTILO]. Referências ligadas: cenário ← B5_mapa_relevo.png (mesmo mapa, mais alto). Sem armas, sem preto.
Câmera (código): vai para o norte e depois recua abrindo o mapa: (0,50, 0,35, zoom 1,4) → (0,50, 0,55, zoom 1,0), ease in-out, ~10,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: faixa de luz dourada para o norte e `glow_at` em Oyó; depois os pontos apagados acendem um a um em onda, de perto para longe (`glow_at` em 6 a 8 pontos, a cada ~0,6 s); partículas douradas.
Som: o fio de luz de novo, mais agudo; uma chuva de sininhos claros a cada ponto; música crescendo em esperança.
Continuidade: mesmo mapa dos P5 e P6, agora mais alto; leva ao P8 (após a pausa longa, volta a Ifé).
Corte: fusão longa na pausa.
Regras: mapa sem texto; luminoso. Ok.

### P08, O berço: Ifé   [L11, L12, L13] · ~62,8 a 80,0 s (estimado)
Intenção: O fecho: todos os reinos guardam a mesma lembrança, Ifé como berço, e a pergunta do destino que abre a Parte 26.
Narração: L11 "Todos eles guardaram a mesma lembrança: tudo começou em Ifé, pelas mãos de Oduduwa." L12 "Por isso, até hoje, Ifé é lembrada como o berço do povo iorubá." L13 "Mas ainda falta saber: como cada pessoa recebe o seu destino?"
Imagem: NOVA B8_ife_ponto_dourado.png
Prompt da imagem: Vista de longe, de uma colina baixa, ao fim da tarde, plano vertical com céu grande: Ifé na metade de baixo, uma cidade circular de muralha terracota e casas de barro com telhados dourados, com um grande ponto de luz dourada brilhando sobre o palácio central, como uma estrela pousada; do ponto saem fios de luz dourada finos que se espalham em todas as direções até o horizonte; o céu enorme em pérola, rosa, dourado e lilás com nuvens altas e luminosas; em primeiro plano, esquerda, o capim e o topo da colina vazios (sem personagem). Cidade em y 900 a 1300; ponto dourado em y 950; céu entre y 250 e 850. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: cenário ← B1_ife_coroas_luz.png e ep47 `B1_ife_amanhecer_muralha.png`. Sem batalha, sem armas, sem rito, sem preto.
Câmera (código): sobe devagar e pausa no céu: (0,50, 0,70, zoom 1,3) → (0,50, 0,28, zoom 1,0), ease in-out, ~17,2 s, segurando o céu nos últimos 1,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: o ponto dourado de Ifé pulsa devagar; fios de luz em sweep radial; nuvens com recorte dourado; pássaros em partículas; fade suave para dourado na cartela.
Som: vento largo e uma nota serena e longa; um acorde que se abre em pergunta no fim (L13); silêncio na cartela.
Continuidade: a Ifé do P1, agora serena; os pontos do mapa do P7 viram luzes do horizonte; abre a Parte 26 (a escolha das cabeças).
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Oduduwa idoso: se a geração com `C_oduduwa.png` ligado não mantiver o adê e o rosto, usar a folha-variante `C_oduduwa_idoso.png` (descrição acima; ficha 4.32 do `PERSONAGENS_ANIME80.md`: branco, adê com chorão fino).
2. Os reinos seguem o roteiro (Ketu oeste, Benin sul, Oyó norte; Johnson a conferir, inclusive se são filhos ou netos); o mapa é sem nomes para não travar nessa conferência.
3. P5, P6 e P7 usam o mesmo mapa B5 (mais a B7, vista mais alta): o movimento e o acender das cidades são feitos em código (`sweep`, `glow_at`), poupando imagens.
4. "Coroa de contas por príncipe" a conferir na fonte; no P4 ela só é mostrada nas mãos, sem coroação.

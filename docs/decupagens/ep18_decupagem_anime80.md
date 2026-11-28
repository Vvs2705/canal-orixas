# Decupagem anime80 · Ep. 18, A Criação, Parte 10: A rivalidade entre Ogum e Xangô

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep18/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. O roteiro agrupa L01 a L03 no P1 "forja"; aqui L03 ganha plano próprio (Oyá e Ogum juntos) e L12 e L13 viram dois planos (a pausa longa cai entre elas), então são 10 planos.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Tempestade sempre com topos de nuvem dourados e relâmpagos dourado-brancos, céu claro nos vãos, nunca noite fechada; o "céu escuro" do roteiro vira céu de trovão carregado mas luminoso.

## 1. Ficha do episódio
- Série: A Criação, Parte 10 (arco "Reis e guerras"). Título: "A rivalidade entre Ogum e Xangô". Duração estimada: ~79,2 s de fala + 7 s de cartela = ~86,2 s (alvo 1:10 a 1:30). 166 palavras, 13 falas.
- 10 planos (roteiro tem 8; o P1 forja se divide em P1 e P2, e o P8 final em P9 e P10).
- Continuidade: segue o Ep. 16 (Parte 9), que termina com Ogum na forja, de costas e parado (`ep16/.../B7_ogum_forja_costas.png`); este episódio abre na mesma forja (do Ep. 11). Xangô e Oyá vêm dos Ep. 14 e 16. O embate NÃO tem golpe: as armas só aparecem erguidas ao lado do corpo e depois baixam; faíscas e clarões são luz do céu entre os dois. Fecha com o gancho da Parte 11 (Ep. 20, o raio no palácio).

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ogum (P2, P3, P6, P7, P8) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): cabeça raspada, pele marrom-escura lisa sem marcas, azul-escuro #1F3A68, mariô dourado, contas azul-escuras, braceletes de ferro, àdá na mão direita. Olhar duro mas justo, nunca irado |
| Xangô (P4, P7, P8, P9) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7): sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, oxê na mão direita (só em repouso, apoiado no ombro ou ponta para baixo) |
| Oyá (P2, P5, P8, P9) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA no Ep. 16 (ficha 4.10): ojá coral e coroa de cobre com chorão coral fino, alfanje na direita e eruexim na esquerda, em repouso, sem chifres |
| Povo de Oyó (P5, ao longe) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): algodão cru, ocre, índigo; sem vermelho puro, sem azul-escuro |
| Obatalá (P3, ao fundo; só se reaproveitar o Ep. 10) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1: todo branco e prata, adê com chorão fino e translúcido) |

## 3. Lista de imagens
Novas (8), em `episodios/ep18/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_oya_ogum_forja.png | P2 |
| B2_xango_chega.png | P4 |
| B3_oya_estrada.png | P5 |
| B4_ogum_segue_rastro.png | P6 |
| B5_campo_frente_a_frente.png | P7 |
| B6_vento_entre_eles.png | P8 |
| B7_xango_oya_trono.png | P9 |
| B8_ceu_sobre_oyo.png | P10 |
Reaproveitadas: P1 = `/mnt/project-files/canal-orixas/episodios/ep11/anime80/arte/cenarios/B1_forja_acesa.png` (a forja do Ogum, sem personagem, com a brasa e a bigorna); P3 = `/mnt/project-files/canal-orixas/episodios/ep10/anime80/arte/cenarios/B7_ogum_avanca.png` (Ogum abrindo a trilha na mata; o Ep. 10 e o Ep. 11 geram primeiro). Se a B7 do Ep. 10 mostrar Obatalá e orixás atrás de Ogum, a legenda de L04 fica só em "ferro abria caminhos" (já é verdade na Parte 6).

## 4. Cartelas
- Abertura: "PARTE 10" (dourado, 50) + "A RIVALIDADE" / "ENTRE OGUM" / "E XANGÔ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ogum" e "Oyá" em L03, "Xangô" em L05, "Oyó" em L06, "facão" em L08, "oxê" em L08.
- Final: "NA PARTE 11" / "O RAIO QUE CAIU NO PALÁCIO" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Ferro contra raio   [L01, L02] · ~0,0 a 10,4 s (estimado)
Intenção: a pergunta que prende: duas forças que combinam e se opõem, mostradas pelo lugar do ferro com um céu de trovão na janela.
Narração: L01 "Ferro contra raio: quem venceria essa disputa?" L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep11/anime80/arte/cenarios/B1_forja_acesa.png` (forja de barro, brasa laranja, faíscas azul-claras, bigorna, foles). Se a forja já tiver Ogum no enquadramento, gerar uma versão sem personagem.
Câmera (código): avança até a brasa e vira para a janela: (0,5, 0,5, zoom 1,0) → (0,42, 0,52, zoom 1,5), ease in-out, 10,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; glow laranja pulsando na brasa; faíscas azul-claras subindo; no fim de L01, na abertura da parede à esquerda, um flash dourado-branco de relâmpago (o "raio"), uma vez; fumaça fina.
Som: crepitar de brasa, fole respirando, martelo ao longe; trovão distante e grave em L01; sino quando o título entra.
Continuidade: a forja do Ep. 11; o Ep. 16 terminou nela.
Corte: seco (virada de cenário após a pausa longa).
Regras: fogo só dentro da forja; sem personagem; luminoso. Ok.

### P02, A casa junto da forja   [L03] · ~12,1 a 17,3 s (estimado)
Intenção: a vida em comum: Oyá e Ogum, lado a lado, em paz.
Narração: L03 "Numa das versões, Oyá vivia com Ogum, o ferreiro, junto à forja."
Imagem: NOVA B1_oya_ogum_forja.png
Prompt da imagem: Interior da forja de barro de manhã, a mesma do plano anterior, luz dourada entrando pela abertura larga à esquerda. Em primeiro plano à direita da bigorna, Ogum de pé, em três quartos, sem martelar, ombros largos, cabeça raspada, pele marrom-escura lisa, torso nu, calça curta e faixa azul-escuro #1F3A68, mariô dourado, contas azuis, braceletes de ferro, o àdá pendurado na parede (em repouso), olhar sereno voltado para Oyá. Junto à janela larga, no centro-esquerda, Oyá de pé e de costas em três quartos, olhando para fora, para o céu de nuvens com topos dourados e um relâmpago dourado pequeno: ojá coral sob coroa de cobre com chorão coral fino e translúcido (olhos legíveis), saia coral e marrom, capa marrom e panos levemente levantados por um vento que entra pela janela, braçadeiras de cobre, eruexim na esquerda à altura do ombro, alfanje na direita, ponta para baixo. Fornalha com brasa laranja e faíscas azul-claras ao fundo. Cabeças entre y 400 e 800. Canto inferior direito: chão de terra batida calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Oyá → C_oya.png; cenário ← ep11/.../B1_forja_acesa.png.
Câmera (código): empurra lenta entre os dois: (0,5, 0,5, zoom 1,0) → (0,45, 0,45, zoom 1,2), ease in-out, 5,2 s.
Cel: nenhum.
Luz e efeitos: glow laranja da brasa; faíscas azuis; capa e ojá de Oyá ao vento a 12 fps; glints no ferro e no cobre; legendas douradas "Ogum" e "Oyá" em L03.
Som: crepitar de brasa, vento na janela, tilintar de ferro; música calma e quente.
Continuidade: forja do P1; Oyá olhando para o céu liga com o P4.
Corte: seco.
Regras: casal em paz; armas penduradas e em repouso; luminoso. Ok.

### P03, O ferro abre caminhos   [L04] · ~17,7 a 22,0 s (estimado)
Intenção: lembrar o prestígio de Ogum: o ferro serve ao caminho de todos.
Narração: L04 "Nas mãos dele, o ferro abria caminhos na mata fechada."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep10/anime80/arte/cenarios/B7_ogum_avanca.png` (Ogum abrindo a trilha na mata com os outros orixás atrás).
Câmera (código): recua à frente dele, como no Ep. 10: (0,5, 0,5, zoom 1,3) → (0,5, 0,5, zoom 1,0), ease out, 4,3 s.
Cel: nenhum.
Luz e efeitos: raios dourados entrando pela abertura da trilha; partículas de folhas caindo; glints no ferro do àdá; leve sweep azul-claro no ferro.
Som: passos em grupo, folhas, cortes rítmicos leves, tilintar de mariô.
Continuidade: o Ogum da Parte 6, agora lembrança; o azul-escuro dele volta no P6.
Corte: seco.
Regras: só mato foi cortado; luminoso. Ok.

### P04, Xangô chega   [L05] · ~22,4 a 26,7 s (estimado)
Intenção: o rival aparece com força de rei jovem, sem cara de vilão.
Narração: L05 "Um dia chegou Xangô, o rei jovem, senhor do trovão."
Imagem: NOVA B2_xango_chega.png
Prompt da imagem: Xangô caminhando de frente para o espectador por uma estrada de terra clara em campo aberto, visto de baixo para cima (contra-plongée), do joelho à cabeça, no centro-esquerda. Homem forte de ~35 anos, de aparência jovial, pele marrom-escura, sem marcas faciais, queixo erguido, olhar firme e calmo, passo medido de rei. Coroa alta de cobre com faixas de contas vermelhas #C1272D e brancas e pequenos oxês em relevo, sem véu; capa curta vermelha ao vento; pano vermelho e branco; faixa branca; contas e cobre; oxê (cobre) apoiado no ombro direito, em repouso. Atrás dele, a cidade de muros claros de Oyó pequena à esquerda e um céu enorme de nuvens de trovão com topos dourados e os primeiros relâmpagos dourado-brancos, luz do sol nos vãos, claro e vivo. Rosto entre y 400 e 800. Canto inferior direito: estrada e capim calmos. [ESTILO]. Referências ligadas: Xangô → C_xango.png; cenário ← ep12/.../B7_estrada_oyo.png (a mesma estrada e a mesma Oyó).
Câmera (código): de baixo, empurra para o rosto: (0,45, 0,65, zoom 1,05) → (0,45, 0,42, zoom 1,3), ease in-out, 4,3 s.
Cel: nenhum.
Luz e efeitos: capa e pano em seno a 12 fps; glints no cobre; um flash dourado-branco curto ao fundo; partículas de poeira; legenda dourada "Xangô".
Som: passo medido, tilintar de contas e cobre; trovão baixo; vento.
Continuidade: o mesmo Xangô do Ep. 14 e 16; a estrada e a Oyó do Ep. 12 e 14.
Corte: seco.
Regras: oxê em repouso; luminoso. Ok.

### P05, Oyá segue para Oyó   [L06] · ~27,1 a 32,3 s (estimado)
Intenção: a escolha dela: caminha com decisão, sem culpa.
Narração: L06 "Oyá deixou a forja e foi viver no palácio dele, em Oyó."
Imagem: NOVA B3_oya_estrada.png
Prompt da imagem: Oyá caminhando de perfil para a direita por uma estrada de terra clara, corpo inteiro, no centro-esquerda, passos largos, queixo erguido, olhar decidido e calmo, sem chifres. Ojá coral #C8442F sob coroa de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos legíveis), saia coral e marrom, capa marrom levantada pelo vento, braçadeiras de cobre, contas coral e marrons, descalça; eruexim erguido na esquerda, alfanje na direita, ponta para baixo. Ao fundo, adiante à direita e pequena no alto, a cidade de muros claros de Oyó com o palácio de telhado alto sob o céu de nuvens com topos dourados e um relâmpago dourado minúsculo; atrás dela, bem pequena, a fumaça fina da forja. Pessoas minúsculas do povo na estrada, algumas olhando. Luz dourada de fim de tarde. Rosto entre y 450 e 800. Canto inferior direito: capim ao vento calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png; cenário ← ep12/.../B7_estrada_oyo.png.
Câmera (código): acompanha lateralmente: (0,35, 0,5, zoom 1,15) → (0,6, 0,5, zoom 1,15), ease in-out, 5,2 s.
Cel: nenhum.
Luz e efeitos: capa, saia e ojá em seno a 12 fps; capim ondulando; glints no cobre; partículas de folhas e poeira dourada.
Som: passos no chão de terra, vento que cresce, trovão baixo ao longe.
Continuidade: mesma estrada do P4 (em sentido oposto ao de Xangô: ele vem de Oyó, ela vai); o ojá coral e coroa de cobre com chorão coral fino liga ao P8.
Corte: seco.
Regras: armas em repouso; luminoso. Ok.

### P06, Ogum segue o rastro   [L07] · ~32,6 a 38,3 s (estimado)
Intenção: o orgulho ferido que vira caminhada decidida: tensão, sem raiva descontrolada.
Narração: L07 "Ogum sentiu o orgulho ferido e seguiu o rastro de Oyá até lá."
Imagem: NOVA B4_ogum_segue_rastro.png
Prompt da imagem: Câmera baixa, atrás de Ogum, que atravessa a mata a passos largos, de costas e levemente de três quartos, no centro-esquerda, corpo inteiro. Cabeça raspada, ombros largos, calça curta e faixa azul-escuro #1F3A68, mariô dourado, contas azuis, braceletes de ferro; o àdá na direita, ponta para baixo, em repouso. No chão à frente, pegadas pequenas e capim amassado seguindo adiante, com um fio de pano coral preso num galho, mostrando o rastro de Oyá. Mata verde-dourada com raios de sol entrando pelas folhas, luz de fim de tarde; ao longe, no fim da trilha, uma abertura clara com a cidade de Oyó minúscula e um céu de trovão dourado. Postura firme, queixo baixo, olhar fixo no caminho (expressão contida, sem raiva). Cabeça entre y 450 e 800. Canto inferior direito: chão e folhas calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png. Sem violência.
Câmera (código): baixa, avança atrás dele: (0,45, 0,6, zoom 1,0) → (0,48, 0,48, zoom 1,3), ease in-out, 5,7 s; tremida leve de 3 px a cada passo.
Cel: nenhum.
Luz e efeitos: raios de luz entre as folhas (`rays_layer`); partículas de folhas; glint azul no ferro; fio coral mexendo no vento.
Som: passos largos e pesados, folhas, tilintar de mariô; trovão baixo ao longe.
Continuidade: Ogum igual ao do P3; a trilha liga ao campo do P7.
Corte: seco.
Regras: sem armas erguidas; luminoso, nunca sombrio. Ok.

### P07, Frente a frente   [L08, L09] · ~38,6 a 53,3 s (estimado)
Intenção: o ápice: duas forças em campo aberto, imponentes e sem golpe, com o céu faiscando entre elas.
Narração: L08 "Os dois se encontraram em campo aberto. Ogum ergueu o facão de ferro; Xangô, o machado de duas lâminas." L09 "Faíscas do ferro, clarões do raio. O chão tremia, mas nenhum dos dois caía."
Imagem: NOVA B5_campo_frente_a_frente.png
Prompt da imagem: Plano aberto de um campo de capim claro. À esquerda, Ogum de corpo inteiro, de perfil voltado para a direita, firme, com o facão de ferro (àdá) erguido na mão direita, na vertical, ao lado da cabeça, ponta para o alto, apontando o céu e não o outro; cabeça raspada, calça e faixa azul-escuro #1F3A68, mariô dourado, contas azuis, braceletes de ferro, olhar duro e justo. À direita, Xangô de corpo inteiro, de perfil voltado para a esquerda, firme, com o oxê (machado de duas lâminas em cobre) na mão direita, apoiado no ombro direito, em repouso, longe do outro; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha ao vento, pano vermelho e branco, contas e cobre, sem marcas faciais. Os dois frente a frente a uns 10 passos de distância; as armas NÃO se tocam e NÃO apontam para o corpo do outro. Entre eles e no céu acima, um céu enorme de nuvens com topos dourados, faíscas azul-douradas e relâmpagos dourado-brancos caindo ao longe, poeira dourada subindo do chão que treme. Luz clara, quase pôr do sol. Rostos entre y 450 e 800 (Ogum em x 120 a 450, Xangô em x 520 a 660, longe da janela de Libras). Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Xangô → C_xango.png. Sem golpe, sem sangue, sem expressão de fúria, sem lâminas cruzadas.
Câmera (código): em L08 plano aberto lento: (0,5, 0,5, zoom 1,0) → (0,3, 0,48, zoom 1,25) em Ogum, depois, na pausa entre as frases, desliza para Xangô → (0,7, 0,48, zoom 1,25); em L09 volta ao centro e treme: → (0,5, 0,5, zoom 1,1), ease in-out, 14,7 s; tremida de 8 px por 10 quadros a cada clarão (3 vezes).
Cel: nenhum.
Luz e efeitos: legendas douradas "facão" (Ogum, L08) e "oxê" (Xangô, L08); faíscas azuis e douradas em partículas entre os dois e no céu (nunca no corpo do outro); 3 flashes branco-dourados curtos (clarões do raio); poeira subindo do chão; sweep azul no ferro do facão e sweep cobre-vermelho no oxê; glints.
Som: ferro tilintando suave, trovão grave, chão tremendo (grave baixo); tensão sem violência; nenhum som de choque de lâminas.
Continuidade: Ogum igual ao P6; Xangô igual ao P4; o campo liga ao P8.
Corte: seco.
Regras: armas só erguidas ao lado de cada um, em repouso de guarda; sem golpe, sem sangue; luminoso. Ok.

### P08, O vento de Oyá entre eles   [L10, L11] · ~53,7 a 64,9 s (estimado)
Intenção: a paz vem de uma mulher: o vento desarma a disputa; Ogum recua com dignidade.
Narração: L10 "Então o vento de Oyá soprou entre eles, forte, e as armas desceram." L11 "Ogum entendeu que não venceria e recuou, em silêncio, para a mata."
Imagem: NOVA B6_vento_entre_eles.png
Prompt da imagem: Mesmo campo de capim claro. No centro-esquerda, Oyá de pé, de frente em três quartos, braços ligeiramente abertos, entre os dois homens, o eruexim erguido na esquerda e o alfanje na direita, ponta para baixo, em repouso; ojá coral e coroa de cobre com chorão coral fino, saia coral e marrom e capa marrom voando; queixo erguido, olhar calmo e firme, sem chifres. Um grande redemoinho de vento de luz branca e dourada, folhas e poeira gira em volta dela e se estende em duas faixas curvas entre Ogum e Xangô. À esquerda, ao longe e pequeno, Ogum de costas e três quartos, com o àdá baixado ao lado da perna, caminhando de volta para uma linha de mata verde-dourada; à direita, Xangô de frente em três quartos, o oxê baixado ao lado, em repouso, olhando Oyá com respeito (sem marcas faciais). Céu de nuvens com topos dourados, mais claro agora, com um raio de sol abrindo. Oyá com o rosto entre y 450 e 800; Xangô fora de x 678 a 930 e y 1164 a 1500. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png; Ogum → C_ogum.png; Xangô → C_xango.png.
Câmera (código): em L10 empurra para Oyá no vento: (0,4, 0,5, zoom 1,0) → (0,4, 0,45, zoom 1,3); em L11 desliza para a esquerda acompanhando Ogum que se afasta: → (0,15, 0,5, zoom 1,2), ease in-out, 11,2 s.
Cel: nenhum.
Luz e efeitos: espiral de partículas em torno de Oyá (rotação em código); faixas de vento cruzando o campo (sweep branco-dourado); capa e panos em seno a 12 fps; capim em ondas; raio de sol suave; glints.
Som: vento forte e assobiado, que baixa ao fim da frase; ferro baixando, passos de Ogum se afastando; silêncio.
Continuidade: Oyá igual à ficha; o campo é o do P7; Ogum entra na mata do P6.
Corte: seco.
Regras: sem golpe; armas baixas; luminoso. Ok.

### P09, O rei e o trono   [L12] · ~65,3 a 71,3 s (estimado)
Intenção: a vitória sem vencedor: o rei fica com sua cidade e o vento ao lado, e sente o poder crescer.
Narração: L12 "Xangô ficou com o trono, com Oyá e com um poder que ainda crescia."
Imagem: NOVA B7_xango_oya_trono.png
Prompt da imagem: Xangô em primeiro plano, de frente em três quartos, sentado no trono largo de madeira entalhada com detalhes de cobre, no salão do palácio de Oyó, no centro-esquerda; ao lado dele, de pé e um passo atrás, Oyá com o ojá coral e coroa de cobre com chorão coral fino e a capa marrom levemente levantada por um vento calmo, o eruexim erguido na esquerda e o alfanje ponta para baixo. Xangô com a coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta, pano vermelho e branco, oxê ao lado do trono em repouso, postura ereta e serena, sem marcas faciais. Pela abertura alta atrás deles vê-se o céu com nuvens de trovão dourado crescendo sobre a cidade; fios de luz branca e dourada correm pelas contas e pelo cobre. Luz dourada quente. Cabeças entre y 400 e 800. Canto inferior direito: esteira calma. [ESTILO]. Referências ligadas: Xangô → C_xango.png; Oyá → C_oya.png; cenário ← ep14/.../B3_xango_trono.png (mesmo trono).
Câmera (código): travelling lateral e empurra: (0,35, 0,5, zoom 1,1) → (0,55, 0,45, zoom 1,3), ease in-out, 6,0 s.
Cel: nenhum.
Luz e efeitos: feixe de luz dourada da abertura (`rays_layer`); fios de luz correndo pelo cobre (sweep); poeira dourada; glints; glow vermelho e coral nas bordas.
Som: silêncio solene, eco de salão, trovão crescendo baixo e longe; nota de majestade.
Continuidade: o trono do Ep. 14 P3; Oyá e Xangô lado a lado como no Ep. 16 P7.
Corte: seco (pausa longa; o P10 vem depois dela).
Regras: oxê em repouso; luminoso. Ok.

### P10, O céu vai cair   [L13] · ~73,1 a 79,2 s (estimado)
Intenção: o gancho: a força cresce e o céu se prepara; promessa para a Parte 11, sem mostrar o desastre.
Narração: L13 "E foi esse poder que, logo depois, fez o céu cair sobre o palácio."
Imagem: NOVA B8_ceu_sobre_oyo.png
Prompt da imagem: Vista alta e inclinada de Oyó ao fim da tarde: cidade de muros claros e telhados de palha, o palácio de telhado alto no centro-esquerda, sob um céu enorme de nuvens de trovão em camadas, roxo-azuladas com topos dourados e rosa, girando lentamente em espiral acima do palácio; uma coluna de luz dourada-branca se abre no centro das nuvens apontando para o palácio, ainda sem tocar; ruas e figuras minúsculas do povo olhando para cima. Luz clara nos vãos. O palácio no centro-esquerda (y 600 a 1000); canto inferior direito: telhados calmos. [ESTILO]. Sem personagens nomeados. Referência de cenário: ep14/.../B1_oyo_ceu.png.
Câmera (código): sobe pelas nuvens: (0,5, 0,7, zoom 1,0) → (0,45, 0,25, zoom 1,45), ease in, 6,1 s; depois cartela.
Cel: nenhum.
Luz e efeitos: espiral de nuvens (partículas lentas); pequenos relâmpagos dourados; glow dourado na coluna de luz; fade para dourado na cartela.
Som: trovão que cresce e para; vento; nota de suspense curta; silêncio na cartela.
Continuidade: liga ao Ep. 20 P1 (céu de fim de tarde sobre Oyó, nuvens que giram).
Corte: fade para a cartela final.
Regras: o raio só como luz acima do palácio, sem atingir; sem figuras em perigo visível; luminoso. Ok.

## 5. Notas para o Vinicius
- O roteiro pede facão e machado "erguidos" e "faíscas do ferro": cumprido com as armas erguidas na vertical ao lado de cada um, apontadas ao céu, sem se tocar; as faíscas e os clarões são luz do céu e do chão. Nenhum som de choque de lâminas.
- Ogum "recua em silêncio", sem derrota humilhante: sai de cabeça erguida e só de costas, para preparar o Ep. 26.

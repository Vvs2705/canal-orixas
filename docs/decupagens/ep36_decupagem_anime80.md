# Decupagem anime80 · Ep. 36, A Criação, Parte 19: O vento que espalhou as folhas

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep36/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de vento e de folhas em festa, sem conflito: Oyá sopra com calma (sem fúria, sem golpe); o alfanje fica só em repouso, ponta para baixo, e o eruexim só como adereço; a cabaça se abre no alto como um presente de luz (nenhuma folha arrancada, nenhum galho quebrado); Ossaim sorri, aceita, e mantém a dignidade inteira. "Sombra" do roteiro vira luz pérola; toda a mata e o salão são dourados e luminosos. O vulto de palha do fim é só um gancho (Omolu não é nomeado; o rosto nunca aparece; sem feridas, sem marcas à mostra).

## 1. Ficha do episódio
- Série: A Criação, Parte 19 (arco "A mata e as folhas", 3 de 3). Título: "O vento que espalhou as folhas". Duração estimada: ~74,5 s de fala + 7 s de cartela = ~81,5 s (alvo 1:10 a 1:30), estimada. 156 palavras, 12 falas.
- 9 planos. O roteiro tem 8; o P7 dele (L10 e L11, 14 s) vira dois aqui (P7: L10, Ossaim sorri; P8: L11, as folhas pousam entre os orixás), para dar uma imagem a cada ideia. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: A Criação contínua, Parte 19, logo depois do Ep. 35 (Origens, Ossaim) e da Parte 18 (Ep. 34), onde a cabaça ficou pendurada no alto e Ossaim negou as folhas. O vento do gancho da Parte 18 vira aqui o sopro de Oyá. A mata e a clareira são as do Ep. 34 e do Ep. 35. Fecha com o gancho da Parte 20 (Ep. 38): o vulto de palha, sem rosto.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oyá (P2 a P5, P6 ao longe) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA no Ep. 16 (ficha `PERSONAGENS_ANIME80.md` 4.10): mulher de ~32 anos, alta, forte, pele marrom-escura, SEM chifres, ojá coral `#C8442F` sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom `#6B3A2A`, capa marrom ao vento, braçadeiras de cobre, contas coral e marrons, alfanje na mão direita (ponta para baixo, em repouso) e eruexim na esquerda. Aqui sempre calma, sem fúria |
| Ossaim (P7, P8 ao fundo) | `episodios/ep34/anime80/arte/cenarios/C_ossaim.png` | CRIAR FOLHA no Ep. 34 (ficha 4.21 do `PERSONAGENS_ANIME80.md`): esguio, meia-idade, dreads presos com tira de folha, pano verde-mata `#5A9A3C` e branco `#F4F2EA`, contas verdes e brancas, haste de Ossaim (cajado alto de ferro escuro com pequeno pássaro de ferro no topo cercado de 7 pontas curtas e curvas) na mão DIREITA, cesto vazio na mão ESQUERDA, perna única só sugerida pelo pano e pelo cajado, dignidade total |
| Cabaça (P4, P5) | `episodios/ep34/anime80/arte/cenarios/P_cabaca.png` | CRIAR FOLHA no Ep. 34 (ficha 4.30; objeto: duas bolhas, creme-dourada `#D8C08A`, tampa de palha, alça de corda de fibra; sem fitas, búzios ou arranjo). Aqui aparece aberta no ar, sem corda arrebentada |
| Obatalá (P2, P6, P8, entre os orixás) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1 do `PERSONAGENS_ANIME80.md`, 25/11): todo branco, adê de contas brancas com chorão fino e translúcido (olhos legíveis), contas brancas, opaxorô com pomba na mão direita, em repouso; no P2 em silhueta branca à frente do grupo |
| Orixás em silhueta colorida (P2, P6, P8) | refs de cor: `ep19/.../C_oxum.png` (amarelo-ouro), `ep10/.../C_ogum.png` (azul-escuro), `ep24/.../C_iemanja.png` (azul-claro e branco), `ep14/.../C_xango.png` (vermelho e branco, sem marcas faciais) | só COR e contorno em contraluz dourado; sem rosto, sem armas à vista. No P6 e P8 alguns rostos pequenos e alegres, sem close |
| Omolu (P9, vulto de palha ao longe) | `episodios/ep36/anime80/arte/cenarios/C_omolu.png` | CRIAR FOLHA (neste Ep. 36, primeiro uso; ficha 4.22 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11): homem adulto de ombros levemente caídos, postura recolhida e digna; filá (capuz) e azê (franja) de palha da costa clara `#C9A66B` cobrindo cabeça, rosto e corpo até os pés; só os braços de pele marrom-escura lisa à mostra, sem marcas nem feridas; faixa vermelha `#A3242A` na cintura e pulseiras de contas pretas, vermelhas e brancas sob a palha; xaxará (feixe curvo de nervuras de palmeira com contas pretas, vermelhas e brancas, sem búzios) na mão direita, só como adereço, em repouso; descalço; rosto NUNCA visível (a palha é a iconografia dele). Nunca com cães, muletas, feridas, pus, tom de doença como castigo. Neste episódio só vulto pequeno e sem nome. Gerar a folha de frente, sobre fundo cinza liso |
| Pássaros e luz | sem folha | cenário e partículas |
Sem Exu, sem Olodumarê, sem rito, sem Ifá. As folhas são só tema de luz (verde, âmbar, lilás), nunca receita.

## 3. Lista de imagens
Novas (9), em `episodios/ep36/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_mata_vento_poeira.png | P01 |
| B2_orixas_clareira_oya_chega.png | P02 |
| B3_oya_respira.png | P03 |
| B4_cabaca_abre.png | P04 |
| B5_ceu_folhas_girando.png | P05 |
| B6_orixas_pegam_folhas.png | P06 |
| B7_ossaim_sorri.png | P07 |
| B8_folhas_pousam_orixas.png | P08 |
| B9_festa_longe_vulto_palha.png | P09 |
Reaproveitadas: nenhuma imagem pronta serve (o vento, a cabaça aberta e o céu de folhas são novos). Referências de cenário ligadas: `ep34/.../B1_mata_folhas_brilham.png` (a mesma mata) no P1; `ep34/.../B6_orixas_clareira.png` (a clareira) no P2, P6, P7 e P8; `ep34/.../B5_cabaca_alta.png` (a cabaça no alto) no P4. Folhas a gerar antes das cenas: `C_oya.png` (Ep. 16), `C_ossaim.png` e `P_cabaca.png` (Ep. 34), `C_omolu.png` (aqui).

## 4. Cartelas
- Abertura: "PARTE 19" (dourado, 50) + "O VENTO QUE" / "ESPALHOU" / "AS FOLHAS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oyá" em L04; "Ossaim" em L10.
- Final: "NA PARTE 20" / "OMOLU E A PALHA NA FESTA" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, A mata inteira balança   [L01, L02] · ~0,0 a 10,8 s (estimado)
Intenção: Abrir com o vento chegando: a mata que estava parada começa a se mexer, e o vento aparece como linhas de poeira dourada.
Narração: L01 "De repente, a mata inteira começou a balançar." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_mata_vento_poeira.png
Prompt da imagem: Plano geral vertical de uma mata alta e antiga em luz dourada e pérola de fim de manhã: as copas das grandes árvores todas inclinadas para o mesmo lado, como se uma mão grande passasse por cima delas; troncos retos subindo até as copas, folhas e flores pequenas levantadas do chão, linhas finas e curvas de poeira dourada atravessando o quadro da esquerda para a direita como vento visível, raios de luz entre as árvores; no centro-esquerda, bem alto, um fio de nuvem pérola; no alto à esquerda, dentro de um galho grosso entre as copas, bem pequena, uma cabaça creme-dourada de duas bolhas, pendurada e balançando de leve. Sem pessoas. Copas entre y 300 e 900, troncos entre y 700 e 1300. Canto inferior direito: samambaias e chão calmos. [ESTILO]. Referências ligadas: cenário ← `ep34/.../B1_mata_folhas_brilham.png`; cabaça ← P_cabaca.png. Sem personagens, sem rito, sem folhas arrancadas à força.
Câmera (código): sobe pela mata até as copas: (0,45, 0,75, zoom 1,0) → (0,5, 0,4, zoom 1,3), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; linhas de poeira dourada em partículas (rápidas, da esquerda para a direita, aumentando); copas em seno com amplitude crescente (de 1 px a 6 px); folhinhas voando; raios de luz; glints.
Som: silêncio de mata, depois um vento que sobe aos poucos, folhas se agitando; um sino quando o título entra; música de mistério e expectativa.
Continuidade: é a mata do Ep. 34 e do Ep. 35, agora em movimento; a cabaça pequena do alto leva ao P4; leva ao P2 (a clareira dos orixás).
Corte: seco (a pausa longa vem antes de L03).
Regras: só vento e luz, sem personagens; visual luminoso. Ok.

### P02, Os orixás e Oyá que chega   [L03, L04] · ~12,5 a 23,3 s (estimado)
Intenção: Os orixás não aceitam a cabaça fechada; Oyá, a senhora dos ventos, segue em direção à mata.
Narração: L03 "Numa das versões, os orixás não aceitaram que as folhas ficassem trancadas na cabaça." L04 "Então Oyá, a senhora dos ventos, caminhou até a mata."
Imagem: NOVA B2_orixas_clareira_oya_chega.png
Prompt da imagem: Clareira da mata em luz dourada e pérola de fim de tarde, plano geral vertical: ao centro-esquerda e ao longe, em fila solta e em contraluz dourado, as silhuetas coloridas de uns sete orixás de pé, parados, em conversa calma (Obatalá de branco à frente, com o adê de chorão fino e o opaxorô de pomba em repouso, e as cores amarelo-ouro, azul-escuro, azul-claro e branco, vermelho e branco), todos com o rosto voltado para o fundo da mata, sem detalhe de rosto, sem armas à vista; do lado direito do quadro, vindo da borda para dentro e passando junto das silhuetas, Oyá em corpo inteiro e três quartos, mulher alta e forte de pele marrom-escura, SEM chifres, ojá coral `#C8442F` sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia ampla em camadas coral e marrom, capa marrom levantada pelo vento, braçadeiras de cobre, contas coral e marrons, descalça, o alfanje na mão direita com a ponta para baixo e o eruexim na esquerda junto ao ombro, os dois em repouso, passo largo e queixo erguido, expressão calma e decidida, olhando para o fundo da mata; no alto da clareira, num galho grosso, a cabaça creme-dourada, fechada, parada. Oyá entre y 500 e 1250, rosto entre y 450 e 750 (centro-direita, longe da janela de Libras, que começa em x 678 e y 1164; manter pés e capa acima de y 1150); orixás entre y 800 e 1100. Canto inferior direito: chão da clareira calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png; Obatalá → C_obatala.png; cenário ← `ep34/.../B6_orixas_clareira.png`; cabaça → P_cabaca.png. Sem fúria, sem arma em ação, sem rito.
Câmera (código): começa nos orixás e acompanha Oyá entrando: (0,35, 0,55, zoom 1,1) → (0,6, 0,55, zoom 1,25), ease in-out, 10,8 s; troca de foco em L04; sem tremida.
Cel: opcional, Oyá (recorte, `C_oya.png`) andando da direita para o centro a 12 fps, balançando a capa e o pano.
Luz e efeitos: legenda dourada "Oyá" em L04; capa e saia em seno com vento leve; sweep de luz suave sobre as silhuetas coloridas; poeira dourada; folhas passando.
Som: murmúrio calmo dos orixás, farfalhar de muitos pés parados; um vento fino que vem com Oyá; passos firmes e o tilintar leve do cobre; música de tema do vento, acolhedora.
Continuidade: a clareira do Ep. 34 P6 e do Ep. 35 P7, agora com os orixás ainda pedindo; a cabaça fechada do P1; Oyá segue para o P3.
Corte: seco.
Regras: orixás só em silhueta, Oyá calma e luminosa, armas em repouso; sem rito; sem confronto. Ok.

### P03, Oyá respira fundo   [L05] · ~23,7 a 28,5 s (estimado)
Intenção: O momento íntimo antes do sopro: Oyá de olhos fechados respira fundo, e o vento já começa a se mexer em volta dela.
Narração: L05 "Ela respirou fundo e soprou, primeiro de leve, depois com força."
Imagem: NOVA B3_oya_respira.png
Prompt da imagem: Close do rosto e dos ombros de Oyá, em três quartos, no centro-esquerda, de olhos fechados, o queixo levemente erguido, as narinas e o peito se enchendo de ar, expressão serena e concentrada (sem fúria, quase um sorriso no canto da boca); pele marrom-escura quente com brilho cobre, ojá coral sob a coroa de cobre com chorão coral fino e translúcido (olhos legíveis) esvoaçando para a direita, contas coral e marrons, braçadeira de cobre no ombro; o pano do ojá e o fim da capa marrom já se levantam em ondas para a direita, e uma faixa fina de vento dourado e coral sai de sua boca entreaberta e se estende pelo quadro como linhas curvas de luz; ao fundo, desfocada, a mata dourada e pérola, e fios de poeira dourada girando. Rosto entre y 400 e 800. Canto inferior direito: ar e folhagem desfocados e calmos. [ESTILO]. Referências ligadas: Oyá → C_oya.png (só rosto, ojá e ombros). Sem arma à vista, sem fúria, sem rito.
Câmera (código): empurra devagar para o rosto: (0,4, 0,5, zoom 1,1) → (0,4, 0,42, zoom 1,4), ease in-out, 4,8 s; leve tremida de vento só no final (2 px).
Cel: nenhum.
Luz e efeitos: o pano do ojá em seno que cresce ao longo do plano; linhas de vento dourado e coral saindo em partículas, de leve e depois mais fortes; poeira dourada em espiral; glints no cobre.
Som: inspiração longa e grave (respiração musical, não realista), depois um sopro fino que vira assobio de vento; música em suspensão.
Continuidade: é a mesma Oyá do P2, agora em close; o vento que sai dela é o que vai balançar a cabaça no P4.
Corte: seco.
Regras: expressão calma, sem fúria; sem armas; sem rito; luminoso. Ok.

### P04, A cabaça se abre   [L06] · ~28,8 a 34,5 s (estimado)
Intenção: O clímax visual: a cabaça balança, gira no alto da árvore e se abre no ar, soltando um jorro de folhas de luz.
Narração: L06 "A cabaça balançou, rodou no alto da árvore e se abriu no ar."
Imagem: NOVA B4_cabaca_abre.png
Prompt da imagem: Contra-plongée, câmera embaixo olhando para cima, plano vertical numa mata em luz dourada e pérola: no centro-esquerda, no alto, a cabaça creme-dourada de duas bolhas girando solta do galho (a corda de fibra esticada ao vento, ainda presa ao galho grosso de uma grande árvore), a tampa de palha levantada, aberta no ar, e dela sai para cima e para os lados um jorro de folhas verdes, âmbar e lilás em brilho dourado, como uma pequena explosão suave de luz e cor (sem fumaça, sem rompante, sem estilhaços); em volta, as copas das árvores curvadas para o lado, raios de luz atravessando, poeira dourada em espiral, o céu pérola e dourado por trás. Cabaça entre y 400 e 800; folhas entre y 300 e 1000. Canto inferior direito: copas e céu calmos. [ESTILO]. Referências ligadas: cabaça → P_cabaca.png; cenário ← `ep34/.../B5_cabaca_alta.png`. Sem pessoas, sem mão em cena, sem rito, sem estilhaço, sem fogo.
Câmera (código): sobe e gira levemente (rotação lenta de 6 graus): (0,4, 0,6, zoom 1,0) → (0,4, 0,4, zoom 1,35), ease in-out, 5,7 s; tremida suave só no instante da abertura.
Cel: opcional, recorte da cabaça (`P_cabaca.png`, versão fechada) balançando e girando a 12 fps nos primeiros 3 s; depois o corte seco para a imagem com a cabaça aberta em L06 ("abriu").
Luz e efeitos: flash branco-dourado curto na abertura; glow dourado na boca da cabaça; partículas de folhas em três cores jorrando; raios de luz; poeira em espiral.
Som: rangido de corda, balanço de madeira, um "pop" cheio e musical na abertura, depois chuva de tilintares suaves como folhas; música sobe.
Continuidade: a cabaça do P1 e do Ep. 34; do jorro de folhas sai o céu do P5.
Corte: flash branco-dourado curto para o P5.
Regras: a abertura é de luz e de folhas, sem estouro, sem estilhaço; sem rito; luminoso. Ok.

### P05, O céu cheio de folhas   [L07] · ~34,8 a 40,9 s (estimado)
Intenção: A beleza e a abundância: o céu inteiro vira um redemoinho de folhas douradas, verdes, âmbar e lilás, que se espalham por toda parte.
Narração: L07 "As folhas saíram aos montes, giraram no céu e se espalharam por toda parte."
Imagem: NOVA B5_ceu_folhas_girando.png
Prompt da imagem: Plano aberto e aéreo vertical, o céu dourado e pérola ao fim da tarde sobre uma grande paisagem de mata e campo: milhares de folhas em brilho (verdes, âmbar, lilás-pérola e douradas) formam um grande redemoinho espiral que começa pequeno no centro-esquerda e se abre em arcos largos por todo o céu, algumas folhas descendo em direção à clareira ao longe, onde se veem, bem pequenos, pontos coloridos dos orixás olhando para cima; lá embaixo, a mata em manchas verdes e um rio claro refletindo a luz; raios de sol por entre as folhas. Redemoinho entre y 300 e 1000. Canto inferior direito: céu e campo calmos. [ESTILO]. Sem pessoas em detalhe, sem rito, sem fogo, sem escuro.
Câmera (código): gira devagar junto com as folhas (rotação de 10 graus) e abre: (0,4, 0,45, zoom 1,5) → (0,5, 0,5, zoom 1,0), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: centenas de partículas de folha em espiral (três cores), em velocidades diferentes, 12 fps; glints dourados; sweep de luz pelo céu; raios finos.
Som: um turbilhão musical de tilintares e de vento; folhas em farfalhar crescente; música sobe a um tema de festa.
Continuidade: o jorro do P4; as folhas descem em direção aos orixás do P6.
Corte: seco.
Regras: folhas só como luz e cor, nunca receita; sem rito; luminoso. Ok.

### P06, Orixás de braços abertos   [L08, L09] · ~41,2 a 52,9 s (estimado)
Intenção: A alegria: os orixás correm de braços abertos para pegar as folhas, e cada um fica com as que combinam com sua cor.
Narração: L08 "Os orixás correram de braços abertos para pegar as que passavam." L09 "Cada um apanhou algumas, e cada um ficou com as folhas que combinavam com ele."
Imagem: NOVA B6_orixas_pegam_folhas.png
Prompt da imagem: Grande clareira da mata em luz dourada de fim de tarde, plano geral médio vertical, muitas folhas de brilho (verdes, âmbar, lilás e douradas) descendo do alto em chuva suave; no centro-esquerda e em fila solta por toda a clareira, uns oito orixás de corpo inteiro, pequenos mas legíveis, de braços abertos e rostos erguidos e sorridentes, correndo ou parados com as mãos para o alto: Obatalá de branco, com o adê de chorão fino, o opaxorô em repouso no chão ao lado, uma figura de amarelo-ouro, uma de azul-escuro e franja dourada, uma de azul-claro e branco, uma de vermelho e branco, uma de coral e marrom (Oyá, com o ojá e a coroa de cobre) ao fundo, cada um com folhas pousando nas mãos e brilhando na cor dele (as de cada orixá em tom que combina com a roupa: folhas azuladas na mão do de azul, amarelas na do de amarelo); sem armas à vista, sem objetos de culto, alegria de festa, nenhuma queda ou empurrão; raios de luz e poeira dourada. Orixás entre y 650 e 1200, rostos pequenos entre y 650 e 850. Canto inferior direito (x 678 a 930, y 1164 a 1500): só capim, folhas caindo e chão calmo, nenhum orixá. [ESTILO]. Referências ligadas: Obatalá → C_obatala.png; Oyá → C_oya.png (pequena, ao fundo); cenário ← `ep34/.../B6_orixas_clareira.png`; cores ← C_oxum.png, C_ogum.png, C_iemanja.png, C_xango.png (sem marcas faciais). Sem rito, sem cesta de oferenda, sem arma em punho.
Câmera (código): travelling lateral da esquerda para a direita, passando pelos orixás: (0,25, 0,55, zoom 1,15) → (0,7, 0,55, zoom 1,25), ease in-out, 11,7 s; balanço leve de corrida (2 px); sem tremida.
Cel: opcional, quatro ou cinco figuras de orixás (recortes) correndo e levantando os braços a 12 fps; um brilho de cor sobe da mão de cada um no fim de L09.
Luz e efeitos: chuva de folhas em partículas; brilho colorido nas mãos de cada orixá (amarelo, azul, branco, vermelho) em L09; sweep dourado; poeira; glints.
Som: risos curtos e alegres e passos rápidos na grama; palmas leves; folhas tilintando; música festiva, cheia e calorosa; um acorde caloroso em L09.
Continuidade: as folhas do P5 descem aqui; a clareira é a do P2; Obatalá e os orixás voltam no P8; Ossaim, ao longe (fora de quadro), aparece no P7.
Corte: seco.
Regras: orixás só em silhueta ou plano pequeno, armas fora ou em repouso, sem rito, sem oferenda; só alegria. Ok.

### P07, Ossaim sorri   [L10] · ~53,2 a 61,5 s (estimado)
Intenção: A grandeza de Ossaim: ele vê tudo de longe, não se zanga e sorri, porque o saber continua com ele.
Narração: L10 "Ossaim viu tudo de longe e, em vez de se zangar, sorriu: o saber das folhas continuava com ele."
Imagem: NOVA B7_ossaim_sorri.png
Prompt da imagem: Colina de mata em luz pérola e dourada de fim de tarde, plano médio-geral vertical: no centro-esquerda, Ossaim em três quartos, de pé e firme, apoiado com a mão direita no cajado alto de ferro escuro com o pequeno pássaro de ferro e as 7 pontas curvas no topo, o pano longo verde-mata e branco levemente levantado pelo vento, contas verdes e brancas, dreads presos para trás com uma tira de folha, o corpo inteiro e digno (a perna única só sugerida pelo pano e pelo cajado, sem destaque); o rosto sereno e brando, olhando adiante e à direita com um sorriso calmo de quem entende, a mão esquerda com o cesto de palha vazio solto ao lado do corpo, a direita no cajado; ao longe, bem pequena e desfocada à direita no vale da clareira, uma chuva de folhas coloridas e os orixás correndo felizes; um pequeno pássaro pousado no cajado dele e outro no ombro; raios de luz sobre ele. Rosto entre y 400 e 750; Ossaim entre y 400 e 1200. Canto inferior direito: vale e capim calmos. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; cenário ← `ep35/.../B2_ossaim_mata.png`. Sem raiva, sem rito, sem receita, sem violência.
Câmera (código): empurra devagar para o rosto: (0,4, 0,55, zoom 1,1) → (0,4, 0,45, zoom 1,35), ease in-out, 8,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Ossaim" no início de L10; pano e dreads em seno leve; folhas pequenas pousando no ombro dele e brilhando; raios de luz sobre o rosto; glints; poeira dourada.
Som: o vento acalma, o canto doce dos pássaros volta; um acorde quente e terno quando ele sorri; farfalhar de folhas ao longe.
Continuidade: o Ossaim do Ep. 34 e do Ep. 35; a haste de ferro com o pássaro e as 7 pontas é a da folha; a clareira é a do P6, vista de longe; leva ao P8.
Corte: seco.
Regras: Ossaim sereno, sem raiva, sem caricatura, perna só sugerida; sem rito; luminoso. Ok.

### P08, As folhas entre todos   [L11] · ~61,9 a 67,5 s (estimado)
Intenção: O novo mundo: as folhas pousam em volta dos orixás e passam a viver entre todos eles.
Narração: L11 "A partir daquele dia, as folhas passaram a viver entre todos os orixás."
Imagem: NOVA B8_folhas_pousam_orixas.png
Prompt da imagem: Clareira da mata em luz dourada e rosa de fim de tarde, plano geral vertical: no chão da clareira, pelas pedras e pelo capim, folhas brilhantes em verde, âmbar e lilás pousadas e acesas em pontos de luz; ao redor, em grupos tranquilos, os orixás em corpo inteiro e pequenos, sentados e conversando e rindo, cada um segurando algumas folhas entre as mãos ou junto ao peito, com brilho da cor dele (branco e prata de Obatalá, amarelo-ouro, azul-escuro, azul-claro, vermelho e branco, coral e marrom), em paz; ao longe, à esquerda, sobre uma elevação, Ossaim de pé, pequeno, apoiado no cajado, olhando a cena com ternura; raios de luz e poeira dourada, pássaros pousando. Orixás entre y 750 e 1150, rostos pequenos. Canto inferior direito: chão da clareira e capim calmos. [ESTILO]. Referências ligadas: Obatalá → C_obatala.png; Ossaim → C_ossaim.png (pequeno, ao fundo); Oyá → C_oya.png (pequena); cenário ← `ep34/.../B6_orixas_clareira.png`. Sem rito, sem oferenda, sem arranjo de folhas em altar, sem armas.
Câmera (código): afasta devagar e sobe, mostrando a clareira inteira: (0,45, 0,6, zoom 1,3) → (0,5, 0,5, zoom 1,0), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: folhas pousando em pontinhos de luz em código, uma a uma, em cores que casam com cada orixá; glints; sweep dourado; poeira; copas em seno leve.
Som: o vento acalmado, vozes e risos baixos, folhas tilintando suave; música quente e conclusiva.
Continuidade: a mesma clareira do P6, agora calma; Ossaim ao fundo vem do P7; leva ao P9 (a festa vista de longe).
Corte: seco.
Regras: folhas como convivência, nunca arranjo ou rito; sem armas; luminoso. Ok.

### P09, A festa ao longe e o vulto de palha   [L12] · ~69,3 a 74,5 s (estimado)
Intenção: O gancho: ao longe, a festa dourada; na borda do quadro, um vulto coberto de palha, parado, fora da luz da festa, sem rosto.
Narração: L12 "Mas um orixá ainda se escondia, coberto de palha, longe das festas."
Imagem: NOVA B9_festa_longe_vulto_palha.png
Prompt da imagem: Plano aberto vertical ao entardecer dourado e rosa: ao fundo e à esquerda, a grande clareira da festa pequena e acesa em luz dourada, com muitos pontinhos de cor dos orixás e de folhas brilhando; na borda direita do quadro, em primeiro plano médio-pequeno e parado à margem da luz, num caminho de terra e capim, um vulto de pé coberto da cabeça aos pés por palha da costa clara cor de palha `#C9A66B` em franjas, o rosto totalmente oculto pela palha, ombros levemente caídos, o corpo todo coberto, só as mãos de pele marrom-escura lisa à mostra, uma delas apoiando um feixe curvo de nervuras de palmeira (xaxará) em repouso; ele está de lado e olha para a festa longe, imóvel e digno, em luz pérola e dourada suave (nunca escuro); algumas folhinhas brilhantes chegam até os pés dele e pousam. Vulto entre y 500 e 1100 (à direita do centro, x 560 a 760); acima da janela de Libras (que começa em y 1164). Canto inferior direito: capim e caminho calmos. [ESTILO]. Referências ligadas: vulto → C_omolu.png (palha cobrindo rosto e corpo, sem rosto visível); cenário ← B8_folhas_pousam_orixas.png. Sem nome, sem rosto, sem ferida, sem marca à mostra, sem cachorro, sem muleta, sem rito.
Câmera (código): aproxima devagar do vulto sem revelar o rosto: (0,45, 0,5, zoom 1,0) → (0,62, 0,52, zoom 1,4), ease in-out, 5,2 s; depois fade suave para dourado e a cartela.
Cel: opcional, a franja de palha do vulto se mexe de leve com o vento (seno de 2 px a 12 fps).
Luz e efeitos: pontinhos de luz da festa piscando ao fundo; folhinhas pousando; poeira dourada; palha em seno; sweep dourado; fade para a cartela.
Som: a música da festa distante, abafada; um vento fino e um silêncio na frente do vulto; uma nota longa e misteriosa; silêncio na cartela.
Continuidade: a festa do P8, mais longe; o vulto é o Omolu da Parte 20 (Ep. 38), mas aqui sem nome e sem rosto; leva à cartela.
Corte: fade para a cartela final.
Regras: Omolu com dignidade, rosto oculto pela palha (iconografia dele), sem feridas nem marcas, sem tom de doença como castigo; luminoso, nunca sombrio; sem rito. Ok.

## 5. Notas para o Vinicius
1. O P7 do roteiro (L10 e L11) virou dois planos (P7 e P8), porque L10 e L11 somam ~14 s; as pausas longas de 1,4 s continuam depois de L02 e antes de L12.
2. "Sombra" no roteiro: o P7 diz "Ossaim de longe, na sombra" e o P8 diz "fora da luz": ambos viram luz pérola e dourada suave, nunca escuro. O vulto de palha fica "à margem" da luz da festa, sem escurecer a cena.
3. Folha de Omolu criada aqui (primeiro uso, vulto); o Ep. 38 e os seguintes a reaproveitam. O roteiro avisa que o modelo do Ep. 16 (Oyá) precisa existir antes; se o Ep. 16 ainda não foi gerado, gerar `C_oya.png` primeiro.

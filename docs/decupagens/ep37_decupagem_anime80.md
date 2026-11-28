# Decupagem anime80 · Ep. 37, Origens: Euá, a senhora da névoa

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep37/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas: depois de L02 e antes de L12, como nos outros episódios, já que o roteiro não marca pausa própria); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de contemplação, sem conflito e sem outros orixás: a névoa é sempre luminosa (rosa-pérola, dourado claro e branco-azulado suave, como o fim de tarde ou a manhã clara), nunca cinza, nunca escura, nunca assombração. Euá aparece sempre serena, de rosto legível quando de frente (o "rosto meio velado" do roteiro vira o chorão fino e translúcido de contas rosa e coral do adê, com olhos e expressão legíveis, mais o véu translúcido só sobre o cabelo e os ombros), com a espada curta e o arpão só em repouso, ponta para baixo (ficha 4.24), sem cobra, sem búzios; nunca arma erguida. Quando ela "se desfaz em bruma" é só um desmanchar de cor e luz, sem susto e sem sumir de forma estranha.

## 1. Ficha do episódio
- Série: Origens: Euá. Título: "Euá, a senhora da névoa". Duração estimada: ~76,2 s de fala + 7 s de cartela = ~83,2 s (alvo 1:10 a 1:30), estimada. 160 palavras, 12 falas.
- 8 planos, os mesmos do roteiro (P1 a P8), um por grupo de falas. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: Origens ímpar, logo depois da Parte 19 (Ep. 36, O vento que espalhou as folhas) e do Ep. 35 (Ossaim); pareia com o Ep. 38 (Parte 20, Omolu e a palha na festa). Mesma assinatura da série (título "ORIGENS"; herói sozinho olhando o horizonte no fim: aqui, Euá de costas olhando o horizonte que se abre). É um episódio de lugar e de atmosfera: sem Obatalá, sem Oyá, sem Olodumarê. A cartela final fala da Parte 20.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Euá (P3, P4, P6 só as mãos, P7, P8) | `episodios/ep37/anime80/arte/cenarios/C_eua.png` | CRIAR FOLHA (ficha 4.24 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11): mulher jovem, alta e esguia, de pescoço longo e olhar distante e sereno; pele marrom-escura quente; cabelo preso no alto sob adê baixo de latão dourado com chorão de contas rosa e vermelho-coral, fino, espaçado e translúcido, até a altura do nariz (olhos e expressão legíveis); véu longo e translúcido rosa `#E8A0B4` sobre o cabelo e os ombros, flutuando como bruma (nunca fechado sobre o rosto); saia ampla em camadas leves vermelho-coral `#D2453A` e rosa `#E8A0B4` com barra amarelo-dourada `#E3B23C` e camada de névoa branca por baixo; pano curto rosa no peito; fios de contas vermelho-coral e rosa e braceletes de latão fino; descalça, com um fio de névoa nos tornozelos; espada curta de latão na mão direita e arpão (ofá de Euá) na esquerda, ambos ponta para baixo, em repouso (presos na faixa quando as mãos seguram a bruma). Cores pela referência pública (coral, rosa e vermelho, amarelo de detalhe). Nunca fantasma, noiva europeia, Nossa Senhora das Neves, roupa colada, arma erguida, cobra, búzios, rito |
Sem outros orixás, sem Obatalá, sem Oxum, sem Oyá, sem Olodumarê. Campo, névoa, nuvens e rio são cenário (sem folha). Pessoas e animais: nenhum, só aves ao longe no P1.

## 3. Lista de imagens
Novas (8), em `episodios/ep37/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_horizonte_nevoa.png | P01 |
| B2_campo_bruma.png | P02 |
| B3_eua_horizonte_costas.png | P03 |
| B4_eua_reaparece_plongee.png | P04 |
| B5_transformacoes_nevoa.png | P05 |
| B6_maos_bruma.png | P06 |
| B7_eua_frente.png | P07 |
| B8_eua_horizonte_abre.png | P08 |
Reaproveitadas: nenhuma imagem pronta serve (a névoa, o campo, o rio e Euá são novos). Referência de cenário ligada: `B1_horizonte_nevoa.png` (o mesmo horizonte) no P2, P3, P4 e P8; a ordem das imagens sugere gerar B1 e B2 primeiro e ligá-las nas demais. Folha a gerar antes das cenas: `C_eua.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "EUÁ, A" / "SENHORA" / "DA NÉVOA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Euá" em L03.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 20" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (o roteiro traz "A saga da criação continua na Parte 20."; a L12 fecha só com a névoa e a história que segue, então a frase vem na cartela).

---

### P01, O horizonte some na névoa   [L01, L02] · ~0,0 a 13,8 s (estimado)
Intenção: Abrir com a beleza calma do fim do dia: o horizonte largo e dourado desmancha numa névoa que muda tudo de forma.
Narração: L01 "No fim do dia, o horizonte some numa névoa, e tudo parece mudar de forma." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_horizonte_nevoa.png
Prompt da imagem: Paisagem larga e aberta ao fim do dia, plano geral vertical: em primeiro plano, um campo de capim claro e flores pequenas em luz dourada de fim de tarde; ao meio, uma colina baixa e suave, as árvores ao longe virando manchas; no horizonte (em y 800), uma névoa rosa-pérola e dourada se espalha e dissolve a linha entre a terra e o céu, com as formas das colinas, das árvores e das nuvens se misturando em tons suaves; o céu em degradê de dourado, rosa-pérola e azul-claro, algumas aves pequenas cruzando ao longe; raios de sol baixos atravessando a névoa. Sem pessoas. Horizonte entre y 700 e 900. Canto inferior direito: capim e flores calmos. [ESTILO]. Sem personagens, sem rito, sem escuro.
Câmera (código): avança devagar em direção ao horizonte: (0,5, 0,6, zoom 1,0) → (0,5, 0,5, zoom 1,4), ease in-out, 13,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; camadas de névoa em código deslizando devagar (cartões com alpha em rosa-pérola), cada uma a uma velocidade; raios de luz; poeira dourada; capim em seno leve; aves cruzando em partículas.
Som: ambiente de fim de tarde: vento fino, grilos começando, uma ave ao longe; um sino quando o título entra; música de mistério e carinho.
Continuidade: é a primeira vez que o público vê o horizonte; o mesmo campo volta nos P2, P3, P4 e P8.
Corte: seco (a pausa longa vem antes de L03).
Regras: só paisagem e luz, sem personagens; névoa luminosa, nunca escura. Ok.

### P02, O campo com bruma baixa   [L03, L04] · ~15,6 a 27,7 s (estimado)
Intenção: Dar dono à névoa e dizer o que ela guarda: o lugar onde uma coisa termina e outra começa.
Narração: L03 "Numa das versões, essa névoa tem dona. O nome dela é Euá." L04 "Ela é a senhora do horizonte, o lugar onde uma coisa termina e outra começa."
Imagem: NOVA B2_campo_bruma.png
Prompt da imagem: O mesmo campo aberto do plano anterior, agora em plano médio-geral vertical e mais perto do chão, ao fim da tarde dourada e rosa: uma bruma baixa de rosa-pérola e branco desliza rente ao capim e se enrola em fiapos pelas ervas altas e flores, subindo aos poucos em fios finos; no meio da bruma, bem no centro-esquerda, um redemoinho mais claro e dourado de névoa, como se tivesse uma presença, sem formar rosto nem figura; ao fundo, a linha suave do horizonte onde o campo e o céu se tocam e se misturam em dourado e rosa; raios de luz baixos. Sem pessoas. Redemoinho entre y 600 e 1000. Canto inferior direito: capim e bruma calmos. [ESTILO]. Referências ligadas: cenário ← B1_horizonte_nevoa.png. Sem personagens, sem forma de fantasma, sem rosto na névoa.
Câmera (código): deslize lateral acompanhando a névoa, da esquerda para a direita: (0,3, 0,6, zoom 1,2) → (0,65, 0,55, zoom 1,25), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Euá" em L03; camadas de bruma em cartões com alpha deslizando em velocidades diferentes; o redemoinho dourado pulsa de leve; fiapos subindo em partículas; capim em seno; glints no orvalho.
Som: vento baixo e macio, um sino de vidro fino que acompanha o redemoinho; grilos; música calma com uma nota longa de mistério.
Continuidade: o campo do P1 mais de perto; o redemoinho dourado é a presença de Euá, sem corpo ainda; leva ao P3 (ela de costas, ao longe).
Corte: seco.
Regras: névoa sem forma de fantasma, luminosa; sem rito. Ok.

### P03, Euá de costas, ao longe   [L05] · ~28,0 a 32,4 s (estimado)
Intenção: O mistério: Euá vive longe, vista só de costas, na linha do horizonte, e quase ninguém a vê com clareza.
Narração: L05 "Ela vivia longe, e quase ninguém a via com clareza."
Imagem: NOVA B3_eua_horizonte_costas.png
Prompt da imagem: Plano geral vertical do campo ao fim da tarde, luz dourada e rosa: bem pequena, de costas e no centro-esquerda, parada sobre a linha suave do horizonte, uma mulher alta e esguia, Euá, de pescoço longo, adê baixo de latão dourado, véu longo e translúcido rosa caindo pelas costas e flutuando, saia em camadas leves vermelho-coral e rosa com barra amarelo-dourada, descalça, a espada curta na mão direita e o arpão na esquerda, ambos ponta para baixo, em repouso, olhando o horizonte; em volta dela, a névoa rosa-pérola e dourada começa a envolver as bordas do véu e da saia, de modo que os contornos já se dissolvem em névoa, como se ela estivesse a meio caminho de virar bruma; céu em degradê de dourado, rosa e azul-claro; capim claro no primeiro plano. Euá entre y 600 e 950, pequena (cerca de 20% da altura do quadro). Canto inferior direito: capim e névoa calmos. [ESTILO]. Referências ligadas: Euá → C_eua.png; cenário ← B1_horizonte_nevoa.png. Sem rosto à vista, sem rito, sem forma de fantasma.
Câmera (código): aproxima devagar dela: (0,45, 0,55, zoom 1,0) → (0,45, 0,5, zoom 1,5), ease in-out, 4,4 s; sem tremida.
Cel: opcional, Euá (recorte, `C_eua.png`, de costas) pequena, com o véu em seno; no fim do plano o cel ganha fade para a névoa (alpha de 100% a 40% em 1,5 s).
Luz e efeitos: véu e saia em seno leve; camadas de névoa rosa-pérola engolindo as bordas dela; glow dourado fraco no horizonte; poeira dourada; glints.
Som: vento muito fino e um sino de vidro que se afasta; um suspiro musical; música calma e distante.
Continuidade: a mesma paisagem do P1 e do P2; Euá, pela primeira vez, como corpo; no P4 ela reaparece mais adiante.
Corte: seco.
Regras: Euá serena e luminosa, de costas; sem fantasma; sem rito. Ok.

### P04, Ela reaparece mais adiante   [L06] · ~32,7 a 37,5 s (estimado)
Intenção: O jogo de aparecer e desaparecer: quando alguém se aproxima, ela vira bruma e surge mais adiante, deixando um rastro de névoa.
Narração: L06 "Quando alguém se aproximava, ela virava bruma e aparecia mais adiante."
Imagem: NOVA B4_eua_reaparece_plongee.png
Prompt da imagem: Plano aéreo vertical (plongée), de cima e levemente inclinado, sobre o campo ao fim da tarde dourada e rosa: uma trilha clara de capim amassado atravessa o quadro da esquerda para a direita; no começo da trilha, à esquerda, um rastro de névoa rosa-pérola espesso, em forma de nuvem baixa, onde ela estava; e, bem mais à frente na trilha, no centro-direita, bem pequena vista de cima, Euá de pé, de corpo inteiro, adê de latão e saia coral e rosa, o véu rosa claro flutuando atrás dela, a espada curta e o arpão baixos, ponta para baixo, olhando para a frente, o corpo se formando de uma pequena nuvem rosada que ainda sobe de seus pés; entre o rastro e ela, fios de névoa ligam os dois pontos como um caminho de luz; capim e flores brilhando em dourado. Euá entre y 700 e 1000. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Euá → C_eua.png; cenário ← B1_horizonte_nevoa.png. Sem rosto à vista, sem rito, sem forma de fantasma.
Câmera (código): segue o rastro da esquerda para a direita, de cima: (0,25, 0,55, zoom 1,15) → (0,7, 0,5, zoom 1,3), ease in-out, 4,8 s; sem tremida.
Cel: opcional, cel de Euá (`C_eua.png`, pequeno) aparecendo com fade de alpha de 0% a 100% a partir de uma nuvem de névoa em cartão, no ponto final da trilha.
Luz e efeitos: o rastro de névoa se dissolve em partículas rosa-pérola e passa a se formar de novo no ponto final; capim em seno; poeira dourada; glints; sweep suave de luz.
Som: um "sopro" suave de vento quando ela some e outro quando reaparece; sino de vidro; música com uma nota brincalhona e terna.
Continuidade: o campo do P1 a P3; Euá agora mais adiante; abre o P5 (a névoa em suas formas).
Corte: seco.
Regras: transformação leve de cor e névoa, sem susto; sem rito. Ok.

### P05, Neblina, nuvem rosada, vapor do rio   [L07, L08] · ~37,8 a 47,8 s (estimado)
Intenção: As formas da névoa, uma depois da outra, e a ideia de Euá como orixá das transformações.
Narração: L07 "Era neblina da manhã, nuvem rosada do entardecer, vapor sobre o rio." L08 "Por isso a tradição a chama de orixá das transformações."
Imagem: NOVA B5_transformacoes_nevoa.png
Prompt da imagem: Composição vertical em três faixas que se fundem sem cortes duros, tudo em luz luminosa e sem pessoas. Faixa de cima (y 250 a 700): neblina da manhã clara, branco-azulada e dourada, sobre um campo de capim molhado de orvalho, sol nascendo baixo e raios finos. Faixa do meio (y 600 a 1050): uma grande nuvem rosada do entardecer, em rosa-pérola e dourado, suspensa sobre colinas baixas, com raios atravessando. Faixa de baixo (y 950 a 1500): um rio largo e calmo em azul-claro e prata, com vapor branco e rosa subindo da água em fios finos e curvos até se juntar à nuvem de cima; as três partes ligadas por fios de névoa que sobem e descem como uma só coisa em três formas. Canto inferior direito (x 678 a 930, y 1164 a 1500): só a água do rio calma e o vapor suave, sem objeto. [ESTILO]. Sem pessoas, sem barco, sem rito, sem escuro.
Câmera (código): desce devagar pela imagem, de faixa em faixa: (0,5, 0,28, zoom 1,4) → (0,5, 0,75, zoom 1,4), ease in-out, 10,0 s; fusão suave entre as faixas, sem tremida.
Cel: nenhum.
Luz e efeitos: cada faixa acende em glow na sua vez (dourado e azul-claro, depois rosa-pérola, depois prata) enquanto a câmera passa; névoa em cartões com alpha em movimento; vapor subindo em partículas; raios; poeira dourada; glints no rio.
Som: três ambientes que se fundem: manhã (pássaros e vento macio), fim de tarde (grilos e sino) e água corrente suave; um acorde que muda de timbre em L08; música ampla e acolhedora.
Continuidade: cada faixa é uma forma da mesma névoa do P1 a P4; o rosa-pérola e o dourado da névoa ecoam o rosa e o coral de Euá; leva ao P6 (as mãos que seguram a bruma).
Corte: seco.
Regras: só paisagem e luz; névoa luminosa, nunca cinza; sem rito. Ok.

### P06, A bruma que ainda não tem forma   [L09] · ~48,1 a 55,1 s (estimado)
Intenção: O segredo dela: ela guarda o que ainda não se mostrou, o que vai nascer e o que vai mudar. A bruma nas mãos é o futuro sem forma.
Narração: L09 "Ela guarda o que ainda não se mostrou: o que vai nascer, o que vai mudar."
Imagem: NOVA B6_maos_bruma.png
Prompt da imagem: Close de duas mãos de pele marrom-escura, de dedos longos e delicados, abertas em concha uma sobre a outra, no centro-esquerda do quadro, com braceletes finos de latão nos punhos, segurando com cuidado uma pequena bruma rosa-pérola e dourada que gira lentamente como um novelo de luz, ainda sem forma definida: dentro dela, pontinhos de luz e fios finos de cor que prometem várias formas (uma ponta de folha, uma curva de onda, uma pétala), sem nenhuma delas pronta; ao fundo, desfocados, o horizonte em névoa rosa e dourada e o céu do entardecer. Mãos entre y 550 e 1000. Canto inferior direito: névoa e céu desfocados e calmos. [ESTILO]. Referências ligadas: Euá → C_eua.png (só mãos e braceletes; a espada e o arpão ficam presos na faixa da cintura, fora do quadro). Sem rosto, sem rito, sem oferenda, sem objeto de culto, sem fogo.
Câmera (código): empurra devagar sobre a bruma: (0,4, 0,5, zoom 1,1) → (0,4, 0,5, zoom 1,5), ease in-out, 7,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a bruma gira em código e pulsa de leve, com pontinhos de luz que mudam de cor e de forma; fiapos rosa-pérola subindo; glints no latão; poeira dourada.
Som: um silêncio terno, o sino de vidro fino e rodando; vento quase parado; música com uma nota longa de expectativa.
Continuidade: as mãos são as de Euá (do P7); a bruma é a mesma névoa do P5; leva ao P7 (rosto dela).
Corte: seco.
Regras: mãos só como segurar a bruma, não como gesto de rito; sem fogo; luminoso. Ok.

### P07, Euá, a que não tem um só jeito   [L10, L11] · ~55,4 a 67,9 s (estimado)
Intenção: O retrato dela: serena, de frente, o rosto à mostra, a névoa se movendo em volta; quem espera encontrá-la parada nunca a encontra, e nisso está a sua força.
Narração: L10 "Quem espera encontrá-la parada, no mesmo lugar de ontem, nunca a encontra." L11 "Euá não tem um só jeito de ser, e a tradição vê nisso a sua força."
Imagem: NOVA B7_eua_frente.png
Prompt da imagem: Euá em meio-corpo (da cintura para cima), de frente em três quartos, no centro-esquerda, sobre um fundo de céu de entardecer em dourado e rosa-pérola, serena e firme, o queixo levemente erguido, o olhar distante e calmo voltado para a direita, um quase sorriso: mulher jovem alta e esguia, de pescoço longo, pele marrom-escura quente com brilho dourado, cabelo preso no alto sob adê baixo de latão dourado, do qual cai um chorão de fios de contas rosa e vermelho-coral, finos, espaçados e translúcidos, até a altura do nariz, com os olhos, a expressão e o quase sorriso bem legíveis através dele, véu longo e translúcido rosa `#E8A0B4` sobre o cabelo e os ombros flutuando como bruma, fios de contas vermelho-coral e rosa, pano curto rosa no peito, saia vermelho-coral `#D2453A` e rosa, braceletes de latão fino; em volta dela, a névoa rosa-pérola passa em camadas atrás e na frente do corpo, e as bordas do véu e do pano se misturam à névoa; na mão direita, baixa junto ao corpo, a espada curta de latão com a ponta para baixo, e na esquerda a haste fina do arpão, vertical e ponta para baixo, os dois em repouso. Rosto entre y 400 e 750. Canto inferior direito: névoa e céu calmos. [ESTILO]. Referências ligadas: Euá → C_eua.png. Sem véu fechado sobre o rosto (só o chorão fino e translúcido), sem arma erguida, sem cobra, sem búzios, sem rito.
Câmera (código): parada, com respiração lenta: (0,4, 0,5, zoom 1,15) → (0,4, 0,47, zoom 1,25), ease in-out, 12,5 s; sem tremida.
Cel: opcional, Euá (recorte, `C_eua.png`) com respiração lenta (balanço de 1 px a 12 fps); durante L10 o cel se desfaz em névoa e volta ao lugar em L11, em fade rápido.
Luz e efeitos: véu e pano em seno leve; camadas de névoa rosa-pérola passando à frente e atrás; sweep dourado do entardecer; glints nas contas e no latão; poeira dourada.
Som: um silêncio quase total, vento fino, um sino de vidro baixo; música: um acorde largo e acolhedor que se abre em L11.
Continuidade: a Euá do P3 e P4, agora de frente; o céu e a névoa são os do P5; leva ao P8.
Corte: seco (a pausa longa vem antes de L12).
Regras: rosto legível sob o chorão fino e translúcido, véu só no cabelo e ombros, espada e arpão só em repouso; sem rito; luminoso. Ok.

### P08, A névoa sobe e o horizonte se abre   [L12] · ~69,7 a 76,2 s (estimado)
Intenção: A assinatura de Origens: Euá sozinha, de costas, olhando o horizonte que se abre; a névoa sobe, o céu clareia e a história segue.
Narração: L12 "A névoa sobe de novo, o horizonte se abre outra vez, e a história segue."
Imagem: NOVA B8_eua_horizonte_abre.png
Prompt da imagem: O mesmo campo do primeiro plano, ao entardecer dourado e rosa, plano geral vertical: no centro-esquerda, Euá de costas e em três quartos, de pé sobre uma pequena elevação de capim, o véu rosa e a saia leve coral e rosa flutuando para a direita, o adê baixo de latão dourado com o chorão fino, a espada curta e o arpão baixos nas mãos, ponta para baixo, a cabeça erguida, olhando o horizonte à frente; diante dela, a névoa rosa-pérola sobe devagar em camadas e se abre como uma cortina de luz, revelando um horizonte largo e limpo, com uma linha de luz dourada no centro e o céu em dourado, rosa e azul-claro; pássaros cruzando; o capim e as flores brilhando. Euá entre y 450 e 1150; cabeça entre y 450 e 700; horizonte em y 750. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Euá → C_eua.png; cenário ← B1_horizonte_nevoa.png. Sem rito, sem prece, sem arma erguida.
Câmera (código): sobe devagar pelo céu que se abre: (0,45, 0,65, zoom 1,4) → (0,5, 0,35, zoom 1,0), ease in-out, 6,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: a névoa sobe em camadas de cartões com alpha, de baixo para cima; véu e saia em seno; sweep dourado do entardecer; pássaros em partículas; fade suave para dourado na cartela.
Som: a música sobe e se abre em um acorde largo; vento suave; ave ao longe; silêncio na cartela.
Continuidade: o campo e o horizonte do P1, agora abertos e limpos; Euá é a heroína sozinha olhando o horizonte; a luz do fim leva à cartela e abre a Parte 20 (Ep. 38).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Euá "rosto meio velado" (roteiro, P7): resolvido pela ficha 4.24 do `PERSONAGENS_ANIME80.md` (auditoria de 25/11): chorão fino e translúcido de contas rosa e coral (olhos legíveis) + véu translúcido só no cabelo e nos ombros. Cores pela referência pública: vermelho-coral `#D2453A` e rosa `#E8A0B4`, amarelo `#E3B23C` de detalhe (substituem o rosa-névoa `#D98FA0` do roteiro e o `#C9566F` da bíblia). Ferramentas da referência (espada curta e arpão) só em repouso; cobra e adô ficam de fora. A fonte de cor e ferramenta é fraca: conferir antes de gerar a folha.
2. A névoa é sempre luminosa (rosa-pérola e dourado claro): nunca cinza, nunca escura; o roteiro não usa "sombra" aqui, mas a regra vale para as bordas do P1 e do P5.
3. Pausas longas: o roteiro de Ep. 37 não marca a pausa; usei a mesma regra dos outros episódios (1,4 s depois de L02 e antes de L12). Ajustar com o `tempos.json`.

# Decupagem anime80 · Ep. 25, Origens: Iemanjá e o rio que fugiu para o mar

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep25/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de fuga e de libertação, sem violência: o marido é só uma silhueta em contraluz dourado, sem rosto, sem nome e sem arma, que nunca encosta nela; o "desprezo" é só indiferença (ele vira as costas); a perseguição é correria de estrada em luz de fim de tarde; o tropeço é só um tropeço (ela não se machuca). Iemanjá é uma mulher, nunca uma sereia.

## 1. Ficha do episódio
- Série: Origens: Iemanjá. Título: "Iemanjá e o rio que fugiu para o mar". Duração estimada: ~75,7 s de fala + 7 s de cartela = ~82,7 s (alvo 1:10 a 1:30). 158 palavras, 13 falas.
- 8 planos, como no roteiro; L12 e L13 ficam no mesmo plano (P8): a pausa longa de 1,4 s cai entre elas e a imagem final fica parada, com a câmera recuando devagar.
- Continuidade: Origens ímpar, depois do Ep. 23 (Oxalufã, Parte 2) e do Ep. 24 (Parte 13); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Iemanjá de costas na praia, olhando o mar sem fim). Pareia com o Ep. 24 (Iemanjá, a mãe das águas): é a mesma Iemanjá, a mesma folha. Aqui ela é uma mulher que foge a pé de uma cidade; por isso, sem o abebé nas mãos (só o pote) e com o pano azul-claro simples. A cartela final fala da Parte 14 (Ep. 26, Oxum e o mel que traz Ogum de volta). O "rio Ogum" (P7) é só o nome do rio e NÃO tem relação com o orixá Ogum, que não aparece neste episódio (nota 5.2).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12', 'L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Iemanjá (P2, P3, P4, P6, P7 pequena, P8) | `episodios/ep24/anime80/arte/cenarios/C_iemanja.png` | CRIAR FOLHA no Ep. 24 (ficha 4.16 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seção 18 e `REFERENCIAS_VISUAIS.md`): mulher madura de uns 45 anos, corpo cheio e firme, pele marrom-escura, cabelo em tranças presas sob o adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), vestido longo branco e pano amplo azul-claro `#8FC3E6`, contas azul-claro e transparentes, braceletes de prata, descalça. Neste episódio as mãos levam o pote: o abebé prateado fica preso na faixa da cintura, do lado direito (ficha 4.16); nunca cauda de peixe, nunca manto azul de santa, nunca pele clara. Gerar a folha antes de qualquer cena |
| Pote de barro (P1, P3, P4) | `episodios/ep25/anime80/arte/cenarios/P_pote.png` | CRIAR FOLHA (objeto; ficha em `PERSONAGENS.md` seção 18, "Pote de barro"): pote redondo grande de barro cru com gargalo estreito e duas alças pequenas, faixas azuis pintadas à mão, sem tampa, sem nenhuma oferenda dentro, sem velas, flores ou arranjo; é só o objeto da história. Fundo cinza liso, de frente |
| Marido (P2 ao fundo, P3, P4 e P6, só silhueta) | sem folha, sem modelo | SILHUETA: homem alto e de ombros largos, só o contorno em contraluz dourado, sem rosto, sem traje detalhado, sem arma, sem nome (decisão do roteiro). Sempre longe, nunca encosta nela e nunca ergue o braço |
Sem Ogum, Oxum ou outros orixás em cena. Sem povo nem Obatalá. Olodumarê não aparece.

## 3. Lista de imagens
Novas (8), em `episodios/ep25/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_pote_quebrado.png | P1 |
| B2_abeokuta_janela.png | P2 |
| B3_estrada_corrida.png | P3 |
| B4_tropeco_pote.png | P4 |
| B5_rio_nasce.png | P5 |
| B6_morro_marido.png | P6 |
| B7_rio_largo.png | P7 |
| B8_iemanja_mar.png | P8 |
Reaproveitadas: nenhuma imagem pronta serve (a cidade, a estrada e o rio são novos). Referência de estilo e de rio ligada: `ep24/anime80/arte/cenarios/B6_rios_vida.png` (o rio azul-claro e prata entre pedras e capim) no P5 e P7; `ep24/.../B2_iemanja_mar.png` (a mesma praia e o mesmo mar azul-petróleo claro) no P8. Folhas a gerar antes das cenas: `C_iemanja.png` (Ep. 24) e `P_pote.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "IEMANJÁ E O RIO" / "QUE FUGIU" / "PARA O MAR" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Iemanjá" em L03, "Abeokutá" em L03, "Ogum" em L11 (junto de "rio", como "RIO OGUM").
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 14" / "SIGA O CANAL". Entra ~0,4 s depois de L13 (a própria L13 diz a frase).

---

### P01, O pote que se quebrou   [L01, L02] · ~0,0 a 11,7 s (estimado)
Intenção: abrir com o enigma (um pote, um rio), mostrado como promessa, antes de contar como aconteceu.
Narração: L01 "Um pote caiu no chão, e dele nasceu um rio." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_pote_quebrado.png
Prompt da imagem: Close baixo de um pote de barro cru grande quebrado em cacos no chão de terra de uma estrada ao amanhecer dourado, no centro-esquerda: os cacos de barro com faixas azuis pintadas espalhados em semicírculo, e da boca do que restou do pote brota, em borbulhas, um fio de água azul-claro e prateado que escorre e já se alarga num pequeno riacho, brilhando; capim pequeno e pedras claras ao redor, e ao fundo, desfocados e distantes, colinas douradas e um céu claro rosa e dourado. Pingos de água no ar com brilho de prata. Sem pessoas. Pote e água entre y 700 e 1300. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: pote → P_pote.png. Sem oferenda, sem arranjo, sem velas ou flores.
Câmera (código): sobe devagar a partir da água: (0,42, 0,78, zoom 1,25) → (0,45, 0,42, zoom 1,0), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; água brotando em código (partículas azul-claras e prateadas subindo da boca do pote e deslizando em S pelo chão, a 12 fps); glow azul-claro e dourado; glints de prata; brilho que pulsa de leve.
Som: o ruído de barro quebrando (só no primeiro quadro, suave), depois borbulhas e água correndo; sino quando o título entra; nota de mistério e frescor.
Continuidade: é um adiantamento do P4 e do P5 (o mesmo pote); o riacho do P1 é o rio do P5.
Corte: seco (virada de cenário depois da pausa longa).
Regras: o pote é só objeto da história, nunca arranjo; sem pessoas; luminoso. Ok.

### P02, A janela de Abeokutá   [L03, L04] · ~13,4 a 25,1 s (estimado)
Intenção: a solidão de quem sente o mar chamar e está longe dele, sem ser tratada com carinho.
Narração: L03 "Numa das versões, Iemanjá vivia em Abeokutá, longe do mar que ela sentia chamar." L04 "Ali ela não era feliz, pois o marido a tratava com desprezo."
Imagem: NOVA B2_abeokuta_janela.png
Prompt da imagem: Vista de dentro de uma casa de barro claro de Abeokutá, manhã dourada e clara, plano médio vertical: no centro-esquerda, a janela larga e sem vidro, de barro, e nela, de perfil e em três quartos, Iemanjá de pé olhando para fora e ao longe, o queixo erguido, o olhar sonhador e triste, as mãos apoiadas no parapeito; mulher madura de corpo cheio, pele marrom-escura, adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), vestido branco e pano azul-claro simples, contas azul-claro, o abebé prateado preso na faixa da cintura, do lado direito. Pela janela se vê Abeokutá: casas de barro claro de telhado de palha descendo em morros baixos, um grande afloramento de rocha clara ao fundo, e muito ao longe, no horizonte, uma faixa fina e luminosa de azul (o mar que a chama). No fundo da sala, à direita atrás dela, na porta, a silhueta de um homem alto em contraluz dourado, de costas, saindo da sala sem olhar para ela (o desprezo, sem gesto, sem rosto, sem arma). Rosto de Iemanjá entre y 420 e 760. Canto inferior direito: chão e parede calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png. Sem violência, sem arma, sem gesto de agressão, sem mostrar o rosto do marido.
Câmera (código): da cena para o rosto e para a janela: em L03 empurra para a janela e o horizonte azul: (0,35, 0,55, zoom 1,05) → (0,38, 0,42, zoom 1,3); em L04 desliza para a silhueta do marido saindo, à direita: → (0,6, 0,5, zoom 1,2), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Iemanjá" e "Abeokutá" em L03; panos em seno leve; poeira dourada no feixe da janela; brilho azul suave na faixa de mar ao longe, pulsando de leve; glints nas contas.
Som: vento de manhã, galos e vozes de cidade ao longe, um som baixo de mar distante que só ela escuta (uma onda bem fraca), passos do homem se afastando; nota longa e triste, mas quente.
Continuidade: a mesma Iemanjá do Ep. 24, agora longe do mar; a janela leva à estrada do P3.
Corte: seco.
Regras: marido só silhueta e sem rosto; sem violência nem gesto de agressão; luminoso. Ok.

### P03, A partida   [L05, L06] · ~25,4 a 37,5 s (estimado)
Intenção: a decisão e a corrida: ela parte sem olhar para trás, e a silhueta do marido vem atrás, longe.
Narração: L05 "Um dia, Iemanjá decidiu partir. Pegou um pote e saiu sem olhar para trás." L06 "Ela corria pela estrada, e o marido, ao perceber a fuga, foi atrás."
Imagem: NOVA B3_estrada_corrida.png
Prompt da imagem: Estrada de terra clara que desce em curvas por colinas douradas ao amanhecer, plano geral vertical visto de lado: no centro-esquerda, em primeiro plano, Iemanjá correndo de lado em três quartos, decidida, o corpo inclinado para a frente, o pote de barro com faixas azuis abraçado contra o peito e o quadril com os dois braços, o pano azul-claro e o vestido branco voando para trás, o olhar fixo adiante e o queixo firme (sem olhar para trás), descalça, a poeira dourada levantando dos pés; atrás dela, bem longe, a uns 100 metros, no alto da estrada e em contraluz dourado, a silhueta pequena de um homem alto correndo, sem rosto, sem arma, os braços ao lado do corpo. Ao fundo, a cidade de barro e a rocha clara, pequenas. Céu rosa e dourado. Rosto entre y 450 e 800. Canto inferior direito: estrada calma. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; pote → P_pote.png. Sem violência, sem arma, sem pânico exagerado, sem o marido perto.
Câmera (código): travelling de lado, acompanhando a corrida: em L05 mais fechada em Iemanjá: (0,3, 0,55, zoom 1,25); em L06 abre e desliza para a silhueta ao fundo: → (0,6, 0,45, zoom 1,05), ease in-out, 12,1 s; tremida leve de 2 px contínua (a corrida).
Cel: opcional, a silhueta do marido (cel de contorno, sem rosto) correndo a 12 fps no alto da estrada, de y 520 a 600, altura 90 a 110 px, só em L06.
Luz e efeitos: poeira dourada levantando nos pés (partículas); panos voando (seno forte e rápido); sweep de luz da manhã; glints no pote; brilho azul-claro do pano.
Som: respiração e passos rápidos na terra, vento, poeira, passos distantes de outra pessoa correndo em L06; música rápida e firme, que acelera.
Continuidade: o pote do P1, inteiro; a janela do P2 leva a esta estrada; o marido sempre longe.
Corte: seco.
Regras: marido silhueta, longe e sem gesto agressivo; luminoso. Ok.

### P04, O tropeço   [L07, L08] · ~37,8 a 46,5 s (estimado)
Intenção: o momento-chave do enredo: o pote se quebra no chão, e Iemanjá, cansada, tropeça e cai, sem ferimento.
Narração: L07 "Ele era mais rápido e já estava quase alcançando." L08 "Cansada, Iemanjá tropeçou, e o pote se quebrou no chão."
Imagem: NOVA B4_tropeco_pote.png
Prompt da imagem: Câmera baixa, quase no chão, numa estrada de terra clara ao fim da tarde dourada, plano médio-geral vertical: no centro-esquerda, Iemanjá no instante do tropeço, o corpo inclinado para a frente, uma das mãos já tocando o chão, o rosto de cansaço e de surpresa (sem dor, sem ferida), o cabelo e o pano azul-claro voando; o pote de barro com faixas azuis acabou de cair e se abre no chão em cacos, com a água saindo em arco brilhante azul-claro e prateado; atrás, a 80 metros, no alto da estrada e em contraluz dourado, a silhueta pequena do marido, parada ou correndo, sem rosto, sem arma, ainda longe. Poeira dourada levantando. Rosto entre y 500 e 850; pote e água entre y 900 e 1300. Canto inferior direito: estrada calma. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; pote → P_pote.png. Sem ferida, sem sangue, sem violência, sem o marido perto.
Câmera (código): em L07 acompanha de baixo, em tremida leve de corrida: (0,4, 0,6, zoom 1,1) → (0,5, 0,55, zoom 1,25); em L08 trava e empurra para o pote que se abre: → (0,45, 0,72, zoom 1,5), ease in-out, 8,7 s; tremida de 8 px por 10 quadros no instante em que o pote bate no chão (flash azul-claro curto de 0,2 s).
Cel: opcional, os cacos do pote e a água em arco como partículas (barro e prata) saindo do ponto de impacto, a 12 fps.
Luz e efeitos: poeira dourada; flash azul-claro e prateado no impacto; água em arco brilhando (partículas); glints; brilho azul-claro nos pingos.
Som: respiração ofegante, passos mais rápidos do perseguidor ao longe, um tropeço curto, o estalo seco do barro e logo o som de água correndo; uma nota que cai e se abre.
Continuidade: o pote inteiro do P3 e o pote quebrado do P1; o marido ainda longe; segue para o P5.
Corte: seco.
Regras: tropeço sem ferimento; marido longe; sem violência; luminoso. Ok.

### P05, O rio nasce   [L09] · ~46,8 a 52,5 s (estimado)
Intenção: o milagre: do pote nasce um rio que corre para o horizonte.
Narração: L09 "Da água do pote nasceu um rio, que correu em direção ao horizonte."
Imagem: NOVA B5_rio_nasce.png
Prompt da imagem: Vista aérea inclinada, de cima e um pouco de lado, ao fim da tarde dourada: no primeiro plano, à esquerda, uma pequena mancha de terra escura molhada com cacos azuis do pote, de onde nasce um rio azul-claro e prateado que serpenteia em curvas amplas e crescentes pelas colinas douradas e capim claro até o horizonte, onde se perde numa luz branca e dourada; pedras claras nas margens, capim verde brotando junto à água; ao fundo, o céu de rosa, dourado e azul-claro e uma faixa fina de azul no horizonte (o mar). Sem pessoas. Rio entre y 400 e 1500. Canto inferior direito: capim e rio calmos. [ESTILO]. Sem personagens. Referência de cenário ligada: ep24/.../B6_rios_vida.png (mesmo rio) e B1_pote_quebrado.png (mesmo ponto de origem).
Câmera (código): acompanha o rio do alto, do pote para o horizonte: (0,4, 0,85, zoom 1,3) → (0,6, 0,25, zoom 1,0), ease in-out, 5,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o rio cresce em código (máscara de revelação do ponto de origem para o horizonte em 4 s, a 12 fps); brilho de prata correndo pelo leito; glow branco-dourado no horizonte; partículas azul-claras e prateadas; capim em seno leve.
Som: água que cresce de gotas para um rio correndo, um arpejo límpido, música que abre.
Continuidade: o mesmo ponto de origem do P1; o rio leva ao P6 e ao P7.
Corte: seco.
Regras: só água e luz; luminoso. Ok.

### P06, O marido que ficou para trás   [L10] · ~52,8 a 58,9 s (estimado)
Intenção: a libertação: ela segue a água, e o que a prendia fica parado, imóvel como um morro.
Narração: L10 "Iemanjá seguiu a correnteza, e o marido ficou para trás, parado como um morro."
Imagem: NOVA B6_morro_marido.png
Prompt da imagem: Panorama vertical de um vale dourado ao fim da tarde: à esquerda e ao fundo, um grande morro redondo e silencioso de terra e capim, cuja linha de contorno lembra, só de leve, a silhueta de um homem alto parado de pé com os braços ao lado do corpo, em contraluz dourado (sem rosto, sem detalhe, um morro de verdade com árvores pequenas); à direita e na frente, em primeiro plano, o rio azul-claro e prateado correndo em curva e Iemanjá de costas e em três quartos andando na margem de capim verde, seguindo a correnteza, o pano azul-claro e o vestido branco ao vento, o cabelo preso sob o adê, os ombros relaxados e a cabeça erguida, as mãos soltas e vazias; mais ao fundo, o rio se estende até o horizonte luminoso. Céu rosa e dourado. Iemanjá entre y 600 e 1200; morro entre y 450 e 900. Canto inferior direito: rio e capim calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png. Sem violência, sem rosto do marido, sem arma, sem escuridão.
Câmera (código): panorâmica da direita (Iemanjá) para a esquerda (morro) e depois de volta ao rio: (0,65, 0,6, zoom 1,1) → (0,3, 0,5, zoom 1,25), ease in-out, 6,1 s; sem tremida.
Cel: opcional, Iemanjá (cel de costas) andando devagar da esquerda para a direita a 12 fps, pé em y ≈ 1200.
Luz e efeitos: rio brilhando; capim e panos em seno leve; sweep dourado no morro; poeira dourada; o contorno do morro-homem fica nítido por um instante (glow dourado de 0,8 s) no meio do plano e depois se dissolve em morro comum.
Som: água correndo, vento no capim, passos dela em ritmo calmo, um som grave e longo e imóvel do "morro" (nota de baixo); música que abre.
Continuidade: o rio do P5; a silhueta de homem do P3 e do P4 agora é o morro; Iemanjá livre, sem pote.
Corte: seco.
Regras: marido só silhueta; sem violência; luminoso. Ok.

### P07, O rio Ogum   [L11] · ~59,2 a 65,8 s (estimado)
Intenção: dar nome ao rio e mostrar o caminho dele até o mar, com Iemanjá guiada pela água.
Narração: L11 "O povo chamou esse rio de rio Ogum, e ele levou Iemanjá até o mar."
Imagem: NOVA B7_rio_largo.png
Prompt da imagem: Rio largo e calmo entre campos verdes ao entardecer dourado, plano geral vertical: no primeiro plano, o rio azul-claro e prateado em curva larga com margens de capim e árvores jovens; no meio, algumas casas de barro claro de uma aldeia pequena junto à água e três pessoas do povo (algodão cru e ocre, de longe, pequenas) à margem acenando sorrindo; no fundo, o rio se alargando num estuário luminoso até o mar azul-petróleo claro e o céu rosa e dourado; Iemanjá bem pequena, de costas, andando na margem rumo ao mar à esquerda, com o pano azul-claro ao vento. Rio entre y 400 e 1300. Canto inferior direito: rio e capim calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png (pequena, de costas); cenário ← B5_rio_nasce.png e ep24/.../B6_rios_vida.png. Sem oferenda, sem barquinho, sem flores na água.
Câmera (código): sobe acompanhando o rio até o mar: (0,5, 0,78, zoom 1,2) → (0,5, 0,25, zoom 1,05), ease in-out, 6,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "RIO OGUM" em L11; brilho de prata correndo pelo rio (faixas de luz seguindo a curva); capim e árvores em seno leve; partículas azul-claras e douradas; glints no mar.
Som: rio largo e calmo, pássaros, vozes de pessoas ao longe, o mar cada vez mais perto; música que cresce.
Continuidade: o rio do P5 e P6, agora largo; o mar que ela sentia chamar no P2 aparece no fundo; liga com o P8.
Corte: seco (a pausa longa vem antes de L13).
Regras: sem rito nem oferenda; o nome "Ogum" é do rio, não do orixá; luminoso. Ok.

### P08, O azul infinito   [L12, L13] · ~66,1 a 75,7 s (estimado)
Intenção: a assinatura de Origens: a heroína sozinha, olhando o horizonte, enfim em paz. Depois, o convite para a próxima Parte.
Narração: L12 "Lá, ela finalmente descansou, de frente para o azul infinito." L13 "A saga da criação continua na Parte 14."
Imagem: NOVA B8_iemanja_mar.png
Prompt da imagem: Praia ao fim da tarde dourada e rosa, plano geral vertical: no centro-esquerda, Iemanjá de costas e em três quartos, de pé na espuma, os ombros relaxados e os braços soltos ao lado do corpo, a cabeça erguida, olhando para o mar azul-petróleo claro à frente que se estende até o horizonte luminoso e quase sem fim; adê de prata com chorão fino e translúcido de contas azul-claro e cristal, vestido branco e pano azul-claro ao vento, descalça; a foz do rio azul-claro e prata chega à praia ao lado dela e se mistura ao mar; o céu de azul-claro, rosa e dourado, com poucas nuvens e o sol baixo refletindo um caminho de prata na água. Cabeça entre y 450 e 800; horizonte em y 650. Canto inferior direito: areia e ondas calmas. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; cenário ← ep24/.../B2_iemanja_mar.png. Sem cauda, sem rito, sem prece, sem oferenda.
Câmera (código): recua devagar abrindo para o mar: (0,4, 0,52, zoom 1,4) → (0,47, 0,48, zoom 1,0), ease in-out, 9,6 s; depois cartela.
Cel: nenhum.
Luz e efeitos: ondas e espuma em movimento; pano e vestido em seno leve; caminho de prata do sol correndo na água (glints e sweep); partículas azul-claras e douradas; fade suave para dourado na cartela.
Som: ondas calmas, gaivotas ao longe, vento leve, uma nota longa de paz; silêncio na cartela.
Continuidade: o mar do P2 (a faixa distante), agora diante dela; o mesmo mar do Ep. 24 P2; o fim do rio do P7; abre a Parte 14 (Ep. 26).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem cauda; luminoso. Ok.

## 5. Notas para o Vinicius
1. O marido continua sem nome e sem rosto, como pede o roteiro: só contorno em contraluz dourado, sempre longe, sem arma e sem gesto de agressão; o "desprezo" é só ele virando as costas e o "parado como um morro" é um morro de verdade com contorno vagamente humano.
2. O rio Ogum e a cidade de Abeokutá (com a rocha clara ao fundo) vêm da referência de versão do roteiro; o roteiro avisa que a ligação precisa ser conferida. O "Ogum" do rio não é o orixá Ogum e por isso não aparece nenhuma imagem do orixá neste episódio; a legenda fica "RIO OGUM".
3. A rocha clara de Abeokutá (P2) é um detalhe discreto; se a conferência de fonte não confirmar, retira-se do prompt sem mudar o plano.
4. O pote (P1, P3, P4) só aparece como objeto da história: sem oferenda, sem arranjo e nunca como assentamento.

# Decupagem anime80 · Ep. 43, Origens: Ibeji, os gêmeos sagrados

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep43/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de alegria e infância: tudo é luz de fim de tarde, cores vivas, sorrisos. Oxum e Xangô (L03) aparecem só como efeito, sem corpo: o rio dourado de Oxum e, no lugar do relâmpago, arcos de luz dourada com um fio vermelho e branco (fogo e raio viram luz dourada, sem ira). Nenhuma estatueta ere ibeji em cena (é objeto de cuidado de família), nenhuma imagem de Cosme e Damião (sem aura, sem bandeja de doces); a mesa do P6 é uma mesa de casa, com frutas e pães, sem oferenda, sem vela, sem alguidar. O tambor é de brincar. Sem búzios.

## 1. Ficha do episódio
- Série: Origens: Ibeji. Título: "Ibeji, os gêmeos sagrados". Duração estimada: ~72,1 s de fala + 7 s de cartela = ~79,1 s (alvo 1:10 a 1:30), estimada. 157 palavras, 12 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: Origens ímpar, logo depois do Ep. 42 (Parte 22, Os Ibejis e a Morte); reaproveita as folhas dos gêmeos e o tambor de lá (mesmo rosto, azul e rosa). Mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, os dois irmãos juntos, de costas, ao pôr do sol, com o tambor). L11 relembra "a Morte" e o tambor do Ep. 42 sem mostrar nada de Iku. Pareia com o Ep. 44 (Parte 23, Exu e o chapéu de duas cores). A cartela final fala da Parte 23.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Taiwo (gêmeo de azul `#4F86C6`, o primeiro a chegar) | `episodios/ep42/anime80/arte/cenarios/C_ibeji_taiwo.png` | CRIAR FOLHA no Ep. 42 (ficha 4.27 do `PERSONAGENS_ANIME80.md`): criança de uns 8 anos, pele marrom-escura, tranças curtas rentes com uma risca lateral, calção e pano de ombro azul, fios finos de contas multicoloridas, descalço, sorriso aberto |
| Kehinde (gêmeo de rosa `#EDA6BF`, chega depois) | `episodios/ep42/anime80/arte/cenarios/C_ibeji_kehinde.png` | CRIAR FOLHA no Ep. 42: o mesmo rosto e corpo do Taiwo, calção e pano de ombro rosa, sem risca lateral |
| Tambor de brincar (P8, e ao fundo em P6) | `episodios/ep42/anime80/arte/cenarios/P_tambor.png` | CRIAR FOLHA no Ep. 42 (objeto: tambor de mão pequeno em ampulheta, madeira clara e pele creme, cordas de fibra) |
| Oxum e Xangô (P2, só efeito) | `ep19/.../C_oxum.png` (cores: amarelo-ouro) e `ep14/.../C_xango.png` (cores: vermelho e branco) só como referência de cor | sem corpo, sem rosto: rio dourado e arcos de luz dourada |
| Gente da casa (P6, pequena, ao fundo) | `ep06/.../C_mulher_barro.png`, `C_homem_barro.png` | referência prevista; só miniaturas sorrindo, cenário |
Sem Iku, sem Exu, sem Olodumarê.

## 3. Lista de imagens
Novas (8), em `episodios/ep43/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_duas_luzes_ceu.png | P01 |
| B2_rio_e_luz.png | P02 |
| B3_gemeos_lado_a_lado.png | P03 |
| B4_taiwo_passo.png | P04 |
| B5_kehinde_maos_dadas.png | P05 |
| B6_mesa_farta.png | P06 |
| B7_criancas_correm.png | P07 |
| B8_gemeos_horizonte.png | P08 |
Reaproveitadas: nenhuma imagem pronta (os gêmeos são novos em cena). Folhas dos gêmeos e do tambor: do Ep. 42.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "IBEJI," (azul e rosa, 70) / "OS GÊMEOS" / "SAGRADOS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ibeji" em L04; "Taiwo" em L05; "Kehinde" em L06.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 23" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (a L12 diz a frase).

---

### P01, Duas luzinhas juntas   [L01, L02] · ~0,0 a 11,7 s (estimado)
Intenção: Abrir com ternura: duas pequenas luzes que nascem juntas no céu e deixam o mundo mais alegre.
Narração: L01 "Dois irmãos nasceram juntos, e o mundo ficou mais alegre." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_duas_luzes_ceu.png
Prompt da imagem: Céu de fim de tarde em dourado, rosa e lilás com nuvens suaves, plano vertical, sobre colinas verdes e uma aldeia minúscula ao longe; no centro-esquerda, duas luzes pequenas e muito próximas, uma azul `#4F86C6` e outra rosa `#EDA6BF`, cada uma com um halo dourado e quatro pontas de brilho, como duas estrelinhas gêmeas dançando juntas; pequenas faíscas de luz douradas e pétalas em volta delas, que caem devagar sobre o campo e acendem flores. Luzes entre y 500 e 800. Canto inferior direito: colinas e capim calmos. [ESTILO]. Sem pessoas, sem rito.
Câmera (código): desce suave do céu em direção às luzes: (0,45, 0,3, zoom 1,3) → (0,45, 0,5, zoom 1,0), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; as duas luzes giram uma em volta da outra devagar em código (órbita de 20 px) com brilho pulsando; pétalas e faíscas descendo; glints; raios finos.
Som: um sino leve e duplo quando o título entra; vento suave; risadinhas de criança muito ao longe, como eco; música alegre e terna.
Continuidade: abre o episódio; as duas luzes viram as crianças do P3; leva ao P2 (de onde vêm).
Corte: seco.
Regras: só luz e céu; luminoso. Ok.

### P02, O rio dourado e a luz do trovão   [L03] · ~12,0 a 20,7 s (estimado)
Intenção: A origem: de um lado a água dourada de Oxum, do outro a luz de Xangô, e as duas luzes gêmeas no meio.
Narração: L03 "Numa das versões, os gêmeos são filhos de Oxum, a dona do rio, e de Xangô, o dono do trovão."
Imagem: NOVA B2_rio_e_luz.png
Prompt da imagem: Paisagem mágica em luz dourada de fim de tarde, plano vertical largo: à esquerda, um rio de luz dourada e brilho de latão serpenteando por entre pedras claras e flores amarelas, com ondas brilhantes e círculos de água como espelhos (a presença de Oxum, sem corpo e sem rosto); à direita, arcos e raios de luz dourada suave descendo de nuvens cor de pérola, com um fio fino vermelho e branco entrelaçado no dourado, calmos e quentes, como relâmpagos de festa (a presença de Xangô, sem corpo, sem ira, sem fogo que queima); no centro, onde o rio e a luz se encontram, duas luzinhas azul e rosa nascem juntas e sobem; faíscas douradas. Encontro e luzinhas entre y 500 e 950. Canto inferior direito: pedras e água calmas. [ESTILO]. Referências ligadas: só as cores de C_oxum.png (amarelo-ouro) e C_xango.png (vermelho e branco). Sem personagens, sem corpo, sem rosto, sem machado ou arma, sem raio que ataque, sem rito.
Câmera (código): panorâmica entre os dois lados: (0,3, 0,55, zoom 1,2) → (0,7, 0,55, zoom 1,2), ease in-out, 8,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o rio corre em código (faixas de luz deslizando) e os arcos piscam em dourado, devagar, com um flash suave no encontro; faíscas; glints; poeira dourada.
Som: água de rio com tilintar de metal (Oxum) de um lado; um trovão distante, macio e quente, sem estrondo (Xangô) do outro; os dois se juntam num acorde alegre.
Continuidade: as duas luzinhas do P1; leva ao P3 (agora crianças).
Corte: seco.
Regras: Oxum e Xangô só como efeito; raio vira luz dourada, sem ira; sem rito; luminoso. Ok.

### P03, Dois irmãos lado a lado   [L04] · ~21,1 a 26,7 s (estimado)
Intenção: O nome: os gêmeos aparecem pela primeira vez como crianças de verdade, iguais e felizes.
Narração: L04 "Os iorubás os chamam de Ibeji, palavra que quer dizer nascidos em dupla."
Imagem: NOVA B3_gemeos_lado_a_lado.png
Prompt da imagem: Um campo de capim e flores amarelas ao fim da tarde em luz dourada, plano médio-aberto vertical, de frente: no centro-esquerda, os gêmeos Ibeji de pé lado a lado, duas crianças de uns 8 anos exatamente iguais, pele marrom-escura, tranças curtas, olhos vivos e sorriso aberto, um de calção e pano de ombro azul `#4F86C6` (com uma risca lateral no cabelo) e o outro de rosa `#EDA6BF`, fios finos de contas multicoloridas no pescoço e na cintura, descalços, mãos soltas, os ombros encostados; luz dourada de recorte nos cabelos; ao fundo, as colinas e o céu rosa com duas luzinhas azul e rosa se apagando em brilho. Rostos entre y 450 e 750; corpos entre y 450 e 1300. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Taiwo → C_ibeji_taiwo.png (Ep. 42); Kehinde → C_ibeji_kehinde.png (Ep. 42). Sem aura, sem roupa europeia, sem bandeja de doces, sem rito.
Câmera (código): sobe de leve dos pés aos rostos: (0,4, 0,65, zoom 1,1) → (0,42, 0,5, zoom 1,3), ease in-out, 5,6 s; sem tremida.
Cel: opcional, os dois (recortes) com balanço leve e olhar de um para o outro a 12 fps.
Luz e efeitos: legenda dourada "Ibeji" em L04; capim em seno; flores brilhando; poeira dourada; glints nas contas.
Som: vento leve e campo, risadinha dupla; música travessa e carinhosa.
Continuidade: gêmeos iguais aos do Ep. 42; leva ao P4 (cada um tem seu nome).
Corte: seco.
Regras: sem aura nem referência a Cosme e Damião; luminoso. Ok.

### P04, Taiwo prova o mundo   [L05] · ~27,1 a 32,7 s (estimado)
Intenção: Taiwo, o primeiro, dá um passo à frente com curiosidade para provar o mundo.
Narração: L05 "O primeiro a chegar se chama Taiwo, aquele que vem provar o mundo."
Imagem: NOVA B4_taiwo_passo.png
Prompt da imagem: Plano americano de Taiwo, a criança de azul `#4F86C6` (de uns 8 anos, pele marrom-escura, tranças curtas com uma risca lateral, olhos grandes e brilhantes), dando um passo curioso e saltitante à frente num caminho de terra clara em meio ao capim, com um pé erguido, os braços um pouco abertos, o rosto de encantamento e sorriso largo, olhando para frente como quem prova o mundo; uma borboleta amarela pousa na mão dele; fios de contas multicoloridas; ao fundo, desfocado, o campo e o céu dourado; luz de recorte dourada. Rosto entre y 450 e 750; corpo entre y 450 e 1300, no centro-esquerda. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Taiwo → C_ibeji_taiwo.png. Sem o irmão ainda em quadro, sem rito, sem aura.
Câmera (código): acompanha o passo, empurrando: (0,4, 0,6, zoom 1,1) → (0,45, 0,5, zoom 1,35), ease in-out, 5,6 s; sem tremida.
Cel: opcional, Taiwo (recorte) com o passo à frente (sobe 15 px e desce) a 12 fps.
Luz e efeitos: legenda dourada "Taiwo" em L05; borboleta voando em partículas; poeira dourada; capim em seno; glints.
Som: um passinho leve no chão, um "oh" de encanto (sem voz), um sino curto; música alegre.
Continuidade: Taiwo do P3; o caminho leva Kehinde no P5.
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P05, Kehinde chega e dão as mãos   [L06, L07] · ~33,1 a 43,4 s (estimado)
Intenção: O segundo chega depois, o caminho já aberto, e os dois ficam de mãos dadas: pequenos, brincalhões e muito unidos.
Narração: L06 "O segundo, Kehinde, chega depois, quando o caminho já está aberto." L07 "São pequenos, brincalhões e muito unidos, e andam sempre lado a lado."
Imagem: NOVA B5_kehinde_maos_dadas.png
Prompt da imagem: Plano médio, vertical, no mesmo caminho de terra clara entre capim e flores ao fim da tarde: no centro-esquerda, os dois gêmeos de mãos dadas, Taiwo de azul e Kehinde de rosa (recém-chegado, ainda um pouco ofegante e rindo), os rostos virados um para o outro e depois para frente, sorrisos largos; as mãos dadas bem visíveis no meio, entre y 850 e 1000; fios de contas multicoloridas; luz dourada de recorte; borboletas amarelas em volta; ao fundo, atrás, o caminho se abrindo em curva até o horizonte dourado. Rostos entre y 450 e 700. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Taiwo → C_ibeji_taiwo.png; Kehinde → C_ibeji_kehinde.png; cenário ← B4_taiwo_passo.png. Sem aura, sem roupa europeia, sem rito.
Câmera (código): fixo com respiração e leve afastamento: (0,42, 0,55, zoom 1,25) → (0,45, 0,5, zoom 1,1), ease in-out, 10,3 s; sem tremida.
Cel: opcional, Kehinde entra pela direita correndo e para ao lado do irmão, depois os dois balançam as mãos dadas, a 12 fps.
Luz e efeitos: legenda dourada "Kehinde" em L06; borboletas em partículas; poeira dourada; capim em seno; glints.
Som: passos leves correndo e parando; duas risadas em harmonia; música alegre.
Continuidade: o caminho do P4; os dois ficam juntos até o fim do episódio; leva ao P6.
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P06, A mesa farta e a risada   [L08, L09] · ~43,8 a 55,8 s (estimado)
Intenção: Onde eles estão, a casa se enche de risada e a mesa de fartura: uma bênção em dobro.
Narração: L08 "Dizem que, onde eles estão, a casa se enche de risada e a mesa de fartura." L09 "Por isso a tradição os vê como uma bênção em dobro."
Imagem: NOVA B6_mesa_farta.png
Prompt da imagem: Interior de uma casa iorubá de barro em luz dourada de fim de tarde que entra por uma porta e janela redondas, plano vertical visto um pouco de cima: no centro-esquerda, uma mesa baixa de madeira clara repleta de fartura simples: mangas, bananas, mamões, goiabas, abacaxi, pães redondos e inhame cozido em cestas de palha, jarra de água clara e cuias; em volta, uma família em miniatura (mulher, homem, avó) rindo à mesa; os dois gêmeos, um de azul e um de rosa, sentados juntos na ponta da mesa, rindo de boca aberta, um com uma banana na mão; luz quente, flores amarelas em uma cuia. Mesa entre y 650 e 1200; gêmeos entre y 500 e 900 (à esquerda). Canto inferior direito: chão de terra e esteira calmos. [ESTILO]. Referências ligadas: gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png; família ← C_mulher_barro.png, C_homem_barro.png (só miniaturas). Sem oferenda, sem vela, sem alguidar, sem bandeja de doces, sem rito: é uma mesa de família.
Câmera (código): passa por cima da mesa: (0,3, 0,6, zoom 1,2) → (0,6, 0,65, zoom 1,3), ease in-out, 12 s; sem tremida.
Cel: nenhum.
Luz e efeitos: luz dourada pela porta (raios); poeira dourada; glints nas frutas; vapor leve dos pães em partículas; as miniaturas balançam de rir (1 px).
Som: risadas de uma casa cheia, talheres de cuia, crianças, uma música de festa leve; o som de um tambor pequeno batucando no fundo.
Continuidade: os gêmeos vestidos do P3 a P5; leva ao P7 (eles saem correndo).
Corte: seco.
Regras: mesa de casa, nunca de oferenda; luminoso. Ok.

### P07, Correndo no campo   [L10] · ~56,2 a 61,8 s (estimado)
Intenção: A infância protegida: duas crianças correm felizes num campo de flores.
Narração: L10 "São lembrados também como protetores das crianças e guardiões da alegria da infância."
Imagem: NOVA B7_criancas_correm.png
Prompt da imagem: Campo florido de capim alto e flores amarelas, lilás e brancas, em luz dourada de fim de tarde, plano médio-aberto vertical: no centro-esquerda, os gêmeos correndo lado a lado em direção ao canto superior, Taiwo de azul e Kehinde de rosa, os cabelos e os panos de ombro voando, de braços abertos e rindo; mais atrás, outras crianças da aldeia em miniatura, de panos cru, ocre e índigo, correndo e brincando de roda atrás deles; uma pipa colorida no céu rosa; borboletas e pétalas. Gêmeos entre y 650 e 1150. Canto inferior direito: capim e flores calmos. [ESTILO]. Referências ligadas: gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png. Sem aura, sem rito, sem perigo.
Câmera (código): acompanha a corrida, deslizando para a direita: (0,3, 0,6, zoom 1,15) → (0,6, 0,55, zoom 1,3), ease in-out, 5,6 s; balanço leve de corrida (3 px).
Cel: opcional, os gêmeos (recortes) correndo a 12 fps, com subida e descida.
Luz e efeitos: capim em seno forte; pétalas e borboletas em partículas; poeira dourada; sweep de luz; glints.
Som: risadas de criança, passos no capim, vento; música rápida e alegre.
Continuidade: os gêmeos do P5; leva ao P8 (hora de pôr do sol).
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P08, A dupla olha o pôr do sol   [L11, L12] · ~62,2 a 72,1 s (estimado)
Intenção: A assinatura de Origens: a dupla, de costas, olhando o horizonte com o tambor, lembrando o que fizeram juntos.
Narração: L11 "Na saga, foram eles que enganaram a Morte com um tambor que nunca parava." L12 "A saga da criação continua na Parte 23."
Imagem: NOVA B8_gemeos_horizonte.png
Prompt da imagem: Pôr do sol dourado e rosa sobre uma planície ampla, plano geral vertical: no centro-esquerda, os dois gêmeos de costas e em três quartos, sentados lado a lado sobre uma pedra baixa, as cabeças um pouco encostadas, Taiwo de azul e Kehinde de rosa, o tambor pequeno em ampulheta no colo de um deles, olhando as colinas e o céu à frente, que se estende luminoso até o horizonte; céu rosa, dourado e lilás, linha de luz no horizonte em y 700; duas primeiras estrelinhas azul e rosa aparecendo no céu; pássaros voltando para casa; capim brilhando. Cabeças entre y 550 e 800; corpos entre y 550 e 1100. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: gêmeos → C_ibeji_taiwo.png, C_ibeji_kehinde.png; tambor → P_tambor.png. Sem Iku em quadro, sem rito, sem prece.
Câmera (código): sobe devagar para o céu e as duas estrelinhas: (0,4, 0,6, zoom 1,35) → (0,5, 0,35, zoom 1,0), ease in-out, 9,9 s; depois cartela.
Cel: nenhum.
Luz e efeitos: as duas estrelinhas azul e rosa piscam em código (voltando ao P1); capim em seno; pássaros cruzando; sweep dourado do entardecer; fade suave para dourado na cartela.
Som: fim de tarde: grilos, vento leve; um toque suave de tambor pequeno uma só vez na fala "um tambor que nunca parava"; nota de paz; silêncio na cartela.
Continuidade: os dois do P7, agora sentados; liga com o P1 pelas duas luzinhas; leva à cartela e abre a Parte 23 (Ep. 44).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Os gêmeos são de menino ou menina? O roteiro diz "irmãos"; mantive duas crianças neutras, de calção e pano de ombro, como na ficha.
2. Xangô e Oxum só como efeito (rio dourado, arcos de luz dourada), conforme o roteiro; sem corpo nem rosto.
3. Ordem das cores e dos nomes (Taiwo azul, Kehinde rosa) é decisão deste lote; ver nota do Ep. 42.

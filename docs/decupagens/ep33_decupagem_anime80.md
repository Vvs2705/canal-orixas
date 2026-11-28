# Decupagem anime80 · Ep. 33, Origens: Oxóssi, o caçador de uma flecha só

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep33/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de paciência e de escuta, sem caça mostrada: nenhuma flecha é disparada em cena, nenhum animal é ferido (a "caça" é só aprender a ver, ouvir e esperar); o brilho de forja do Ogum é só luz dourada, sem fogo violento; o menino Oxóssi aparece só de costas e pequeno. A mata é sempre luminosa, com luz dourada e pérola entre as folhas.

## 1. Ficha do episódio
- Série: Origens: Oxóssi. Título: "Oxóssi, o caçador de uma flecha só". Duração estimada: ~77,5 s de fala + 7 s de cartela = ~84,5 s (alvo 1:10 a 1:30), estimada. 163 palavras, 12 falas.
- 8 planos. Os 8 planos são os do roteiro (P1 a P8), um por grupo de falas, com um ajuste: L03 e L04 ganham um plano cada (como no roteiro). O P6 (flash da festa do Ep. 32) é reaproveitado. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: Origens ímpar, logo depois da Parte 17 (Ep. 32) e do Ep. 31; mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Oxóssi de costas na mata ao entardecer, olhando as copas e o céu). A pausa longa de 1,4 s cai dentro do P8, entre L11 e L12. Pareia com o Ep. 34 (Parte 18, Ossaim e o segredo das folhas). É o mesmo Oxóssi do Ep. 32 (mesma folha), aqui em três idades: menino de costas e pequeno (P2, P3), jovem caçador (P4, P5) e adulto, rei de Ketu (P1, P7, P8). O P6 volta à praça em festa do Ep. 32 para dizer "como se vê na Parte 17". A cartela final fala da Parte 18.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxóssi (P1, P2 menino de costas, P3 menino pequeno, P5, P7, P8) | `episodios/ep29/anime80/arte/cenarios/C_oxossi.png` (nome previsto; a folha nasce no Ep. 29, conferir com a decupagem dele) | CRIAR FOLHA no Ep. 29 (ver a descrição completa na decupagem do Ep. 32): homem esguio e alto, pele marrom-escura, saiote azul-turquesa `#1E9AA0` (cor dominante) com pano verde `#2F6B3A` e faixa de couro marrom `#7A5230`, chapéu baixo de couro com contas turquesa, contas turquesa, capanga, eruquerê preso na faixa, arco de madeira escura na mão ESQUERDA e flecha única na DIREITA, sempre baixos; sem marcas faciais. Aqui: menino de uns 10 anos (P2, P3, só de costas ou muito pequeno, túnica curta de algodão cru com pano verde, sem arma) e jovem de uns 20 anos (P4, P5, mesma roupa de couro e turquesa, cabelo curto). Nunca em golpe |
| Ogum (P3, só silhueta de costas e pequeno, em contraluz) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): cabeça raspada, azul-escuro `#1F3A68`, mariô dourado, contas azul-escuras, braceletes de ferro, àdá/facão na mão direita. Aqui SÓ contorno de costas, muito pequeno, diante do brilho de forja, com a lâmina baixa (só abre trilha no mato, nunca golpe em alguém); o roteiro pede "só brilho e silhueta, sem personagem" |
| Rei de Ketu (P7) | `episodios/ep32/anime80/arte/cenarios/C_rei_festa.png` | CRIAR FOLHA no Ep. 32 (rei sem nome: túnica de algodão cru com bordado ocre, pano índigo desbotado, gorro baixo de contas ocre e marfim; nunca vermelho e branco). Reaproveitada aqui como "o rei que governava Ketu"; se o Vinicius preferir outro rosto, criar `C_rei_ketu.png` |
| Povo de Ketu (P7 ao fundo, pequeno) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): algodão cru, ocre, índigo desbotado; sem vermelho puro, sem azul-escuro |
Sem Obatalá, sem pássaro gigante (só citado em L08 sem aparecer), sem Olodumarê. Animais pequenos da mata (veado, pássaros, borboletas) são cenário, sem folha.

## 3. Lista de imagens
Novas (7), em `episodios/ep33/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_flecha_arco.png | P01 |
| B2_mata_trilha.png | P02 |
| B3_clareira_forja.png | P03 |
| B4_pegadas_passaros.png | P04 |
| B5_oxossi_espera.png | P05 |
| B6_ketu_portao.png | P07 |
| B7_oxossi_mata_fim.png | P08 |
Reaproveitada: P6 = `/mnt/project-files/canal-orixas/episodios/ep32/anime80/arte/cenarios/B2_praca_festa.png` (a festa na praça, vista de cima; o Ep. 32 gera primeiro). Referências de cenário ligadas: `ep32/.../B9_praca_dourada_mata.png` (a mata ao fundo) no P2 e P8; `ep32/.../B2_praca_festa.png` (o palácio) no P7. Folhas a gerar antes das cenas: `C_oxossi.png` (Ep. 29) e, se ainda não existirem, `C_ogum.png` (Ep. 10) e `C_rei_festa.png` (Ep. 32).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OXÓSSI, O CAÇADOR" / "DE UMA" / "FLECHA SÓ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxóssi" em L03, "Ogum" em L04, "Ketu" em L09.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 18" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (a própria L12 diz a frase; o roteiro lista "NA PARTE 18 / OSSAIM E O SEGREDO DAS FOLHAS", que fica para o Ep. 34, ver nota 2).

---

### P01, Uma flecha só   [L01, L02] · ~0,0 a 11,7 s (estimado)
Intenção: Abrir com a promessa do título: uma flecha, e um caçador imóvel que a segura sem pressa.
Narração: L01 "Ele só tinha uma flecha, e nunca precisava de outra." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_flecha_arco.png
Prompt da imagem: Close baixo de um arco de madeira escura com reforços de metal, segurado na mão esquerda de um homem, e de uma única flecha longa de ponta de ferro apoiada nele, em primeiro plano nítido, no centro-esquerda do quadro, ao amanhecer dourado numa mata verde; atrás, em foco suave, Oxóssi adulto imóvel, de pé, o corpo calmo, o rosto sereno e paciente, o olhar fixo em algo à frente, saiote azul-turquesa, pano verde, faixa de couro marrom, chapéu baixo de couro com contas turquesa, eruquerê preso na faixa, contas turquesa no pescoço; mais ao fundo, a mata verde desfocada, com raios de luz dourada entre as folhas e pontinhos de pó brilhando. Arco e flecha entre y 700 e 1250 (à esquerda); rosto de Oxóssi entre y 400 e 750. Canto inferior direito: folhas desfocadas e calmas. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png. Arco baixo e flecha em repouso, sem mira em ninguém, sem animal, sem violência.
Câmera (código): começa no arco e na flecha e recua revelando Oxóssi: (0,3, 0,7, zoom 1,6) → (0,45, 0,45, zoom 1,0), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de luz entre as folhas (`rays_layer`); poeira dourada parada; glints na ponta de ferro da flecha; folhas em seno leve.
Som: mata de manhã: pássaros longe, vento nas folhas, um silêncio paciente; um sino quando o título entra; nota longa de mistério e calma.
Continuidade: o Oxóssi adulto, que volta no P5 e P8; a mata é a mesma do P2.
Corte: seco (a pausa longa vem antes de L03).
Regras: arco em repouso, sem caça nem animal; sem violência; luminoso. Ok.

### P02, Perto da mata   [L03] · ~13,4 a 19,5 s (estimado)
Intenção: Mostrar a infância: um menino que cresce à beira da mata, entre gente de caça.
Narração: L03 "Numa das versões, Oxóssi nasceu numa família de caçadores e cresceu perto da mata."
Imagem: NOVA B2_mata_trilha.png
Prompt da imagem: Mata densa e viva, luz dourada e pérola cortando as folhas em raios, plano geral vertical: uma trilha de terra clara serpenteia da frente do quadro até o fundo; no centro-esquerda, bem pequeno, o menino Oxóssi de uns 10 anos, visto de costas, andando pela trilha em direção à mata, túnica curta de algodão cru com um pano verde no ombro, um arco pequeno de madeira nas costas (só carregado, nunca usado), descalço, a cabeça erguida e curiosa; à esquerda, no limite da mata, o telhado de palha de uma casa de barro e a silhueta de dois adultos caçadores sentados à porta consertando uma cesta de palha, longe; árvores altas, samambaias, flores pequenas; pássaros pequenos nos galhos. Menino entre y 700 e 1000. Canto inferior direito: trilha e samambaias calmas. [ESTILO]. Referências ligadas: menino → C_oxossi.png (só de costas, pequeno); cenário da mata ← `ep32/.../B9_praca_dourada_mata.png`. Sem violência, sem animal ferido.
Câmera (código): caminha pela trilha atrás do menino: (0,45, 0,8, zoom 1,1) → (0,45, 0,45, zoom 1,25), ease in-out, 6,1 s; balanço leve de passo (2 px).
Cel: opcional, o menino (recorte) andando devagar para o fundo a 12 fps, encolhendo 15% ao longo da trilha.
Luz e efeitos: legenda dourada "Oxóssi" em L03; raios de luz nas copas; folhas caindo devagar; poeira dourada; sweep verde-dourado.
Som: mata acordando: pássaros, insetos, vento; passos leves de criança na terra; uma flauta suave; música calorosa.
Continuidade: o mesmo mundo do P1, anos antes; a mata do P2 é a mesma do P3 e P4.
Corte: seco.
Regras: arco de criança só carregado nas costas, nunca em uso; sem violência; luminoso. Ok.

### P03, O brilho da forja   [L04] · ~19,8 a 27,2 s (estimado)
Intenção: O irmão mais velho já abre trilhas com o ferro; o menino olha e quer aprender.
Narração: L04 "Seu irmão mais velho, Ogum, já abria trilhas com o ferro, e o menino queria aprender também."
Imagem: NOVA B3_clareira_forja.png
Prompt da imagem: Clareira aberta no meio da mata ao fim da manhã dourada, plano geral vertical: ao fundo, no centro, um brilho quente dourado de forja entre as árvores (só luz dourada, sem chamas violentas, com pequenas faíscas douradas flutuando); diante do brilho, bem pequena e de costas, em contraluz, a silhueta de um homem forte de cabeça raspada (Ogum), com uma lâmina de ferro baixa ao lado do corpo apontando para o chão, ao lado de uma trilha recém-aberta no mato (capim cortado em fileiras limpas, galhos arrumados); no canto esquerdo, mais perto e também de costas, o menino Oxóssi pequeno olhando admirado; azul-escuro `#1F3A68` só como um traço no pano do homem; árvores altas, luz e poeira. Brilho entre y 500 e 900. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (só silhueta de costas, pequeno); menino → C_oxossi.png (de costas). Sem violência, sem golpe, sem fogo grande: o ferro só abre trilha no mato.
Câmera (código): aproxima do brilho: (0,45, 0,55, zoom 1,05) → (0,5, 0,5, zoom 1,4), ease in-out, 7,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Ogum" em L04; faíscas douradas em partículas subindo devagar; glow dourado pulsando no centro; raios finos; poeira dourada; pontinhos de luz de vaga-lume.
Som: ferro batendo de leve e ritmado ao longe (martelo na forja), faíscas, mata ao fundo; música com um pulso de ferro, calma e firme.
Continuidade: o menino do P2, agora na clareira; o brilho de forja é o do Ogum do Ep. 10 (mesma cor azul-escura só no pano).
Corte: seco.
Regras: Ogum só silhueta, lâmina baixa só abrindo trilha no mato; fogo só como luz dourada; sem violência; luminoso. Ok.

### P04, Pegadas e pássaros   [L05] · ~27,6 a 33,7 s (estimado)
Intenção: O ofício aprendido: ler as pegadas, escutar os pássaros e andar sem fazer barulho.
Narração: L05 "Aprendeu a ler pegadas, a ouvir os pássaros e a andar sem fazer barulho."
Imagem: NOVA B4_pegadas_passaros.png
Prompt da imagem: Detalhe do chão e dos galhos de uma mata ao amanhecer dourado, plano vertical: em primeiro plano, no centro-esquerda, pegadas nítidas de um animal pequeno (marcas de patas de antílope) numa faixa de terra úmida e clara entre folhas, com raios de luz dourada tocando o chão; mais acima, em segundo plano, um galho grosso e curvo com cinco pássaros pequenos de cores vivas (azul-turquesa, amarelo, verde, laranja suave) cantando de bico aberto, e atrás, a mata desfocada e dourada; no canto da pegada, um pé jovem e descalço de pessoa pisando devagar na borda, sem esmagar nada. Pegadas entre y 800 e 1250; pássaros entre y 350 e 700. Canto inferior direito: folhas calmas. [ESTILO]. Sem personagens (só o pé), sem violência, sem animal ferido.
Câmera (código): panorâmica curta das pegadas para os pássaros: (0,35, 0,75, zoom 1,3) → (0,5, 0,35, zoom 1,3), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: raios de luz e poeira dourada; pássaros balançando de leve (2 poses, 12 fps); folhas em seno; glints no orvalho.
Som: canto de vários pássaros, bem claros, um por vez; o ranger bem suave de uma folha sob um pé que pisa devagar; música quase só um ritmo leve de flauta.
Continuidade: a mata do P2 e P3; o pé jovem é o do menino, agora crescendo; segue para o P5 (o caçador adulto e a espera).
Corte: seco.
Regras: só pegadas, pássaros e luz; sem caça; sem violência; luminoso. Ok.

### P05, A paciência   [L06, L07] · ~34,0 a 46,5 s (estimado)
Intenção: A fama que nasce da espera: ele fica parado, o dia passa, e a mata aprende a respeitá-lo.
Narração: L06 "Dizem que o segredo dele era a paciência: esperava dias por uma só flecha." L07 "Com o tempo, a fama cresceu, e a mata passou a respeitar aquele caçador."
Imagem: NOVA B5_oxossi_espera.png
Prompt da imagem: Mata aberta de grandes árvores ao fim da manhã dourada, plano médio-aberto vertical: no centro-esquerda, Oxóssi jovem de uns 20 anos, de pé e imóvel, o corpo calmo, o rosto sereno e atento, os olhos fixos nas copas, o arco de madeira escura baixo ao lado do corpo (na mão esquerda) e a flecha única na mão direita, também baixa; saiote azul-turquesa, pano verde, faixa de couro marrom, chapéu baixo de couro com contas turquesa, eruquerê preso na faixa, contas turquesa; ao redor dele, sem medo, animais da mata se aproximando com calma: um pequeno antílope, pássaros pousando nos galhos baixos, uma borboleta azul no ombro dele; raios de luz dourada e pérola entre as folhas. Rosto entre y 400 e 750. Canto inferior direito: folhas e capim calmos. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png (versão jovem). Arma sempre baixa, sem mira em nenhum animal, sem violência.
Câmera (código): quase fixa com um empurrar mínimo: (0,42, 0,5, zoom 1,1) → (0,42, 0,46, zoom 1,15), 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a passagem do tempo em código: a luz muda de dourado da manhã para âmbar da tarde em 8 s (tint gradual, sem escurecer), a sombra das folhas se desloca devagar; poeira dourada; folhas em seno; os animais entram por fusão suave.
Som: mata com o tempo passando: pássaros que trocam, o vento mudando, um sino bem leve marcando as horas; sem passos; música paciente e calorosa.
Continuidade: o Oxóssi jovem do P4; o mesmo local mais tarde mostra a respeitada fama; segue para o flash da festa no P6.
Corte: seco.
Regras: arma sempre baixa; os animais se aproximam sem medo (nada de caça em cena); sem violência; luminoso. Ok.

### P06, A festa de relance   [L08] · ~46,9 a 53,9 s (estimado)
Intenção: Lembrar o feito: uma flecha dele salvou uma festa inteira, como se vê na Parte 17.
Narração: L08 "Certo dia, uma única flecha dele salvou uma festa inteira, como se vê na Parte 17."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep32/anime80/arte/cenarios/B2_praca_festa.png
Câmera (código): flash rápido sobre a imagem: (0,5, 0,45, zoom 1,05) → (0,45, 0,5, zoom 1,2), ease in-out, 7,0 s; vem de um flash branco curto (0,15 s) e sai por fusão curta (0,3 s).
Cel: nenhum.
Luz e efeitos: legenda dourada pequena "Parte 17" no canto superior esquerdo (opcional); a mesma luz dourada do Ep. 32; glints; um leve virar de contraste para parecer lembrança.
Som: um som de lembrança (um arpejo brilhante e curto) e a música da festa muito baixa por baixo; volta à mata por fusão.
Continuidade: é a praça em festa do Ep. 32 P2 (antes do susto), aqui como lembrança alegre; volta à mata no P7 já em Ketu.
Corte: fusão curta.
Regras: festa comum, sem rito; sem violência; luminoso. Ok.

### P07, O portão de Ketu   [L09, L10] · ~54,2 a 65,9 s (estimado)
Intenção: O reconhecimento: o rei de Ketu convida o caçador a ficar, e ele aceita com um aceno simples.
Narração: L09 "O rei, que governava Ketu, quis agradecer e o convidou a ficar." L10 "O caçador aceitou e virou rei, protegendo o povo e a fartura da mata."
Imagem: NOVA B6_ketu_portao.png
Prompt da imagem: Portão de uma grande cidade de muralhas de barro claro e telhados altos de palha, de manhã dourada, plano médio-aberto vertical: no centro-esquerda, diante do portão aberto, o rei de Ketu (homem de uns 50 anos, túnica longa de algodão cru com bordado ocre, pano índigo desbotado sobre o ombro, gorro baixo de contas ocre e marfim) estendendo uma mão aberta em convite, sorrindo; na frente dele, de lado, Oxóssi adulto, alto e esguio, saiote azul-turquesa, pano verde, faixa de couro marrom, chapéu baixo de couro com contas turquesa, eruquerê preso na faixa, contas turquesa, o arco baixo na mão esquerda, acenando com a cabeça em sinal de aceite, o rosto sereno e agradecido; ao fundo, dentro do portão, ruas com pessoas pequenas do povo (algodão cru e ocre) olhando com respeito; céu azul-claro e dourado. Rostos entre y 400 e 750. Canto inferior direito: chão da entrada calmo. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; rei → C_rei_festa.png; povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png. Sem coroa de Xangô, sem vermelho e branco, sem rito, sem violência.
Câmera (código): sobe até o portão e para nos dois: (0,5, 0,75, zoom 1,05) → (0,4, 0,45, zoom 1,3), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Ketu" em L09; poeira dourada; panos em seno; sweep da manhã; glints nas contas.
Som: uma cidade acordada ao fundo: vozes, tambor leve de longe, vento; um som de portão de madeira que se abre; música que abre com um tema nobre e caloroso.
Continuidade: o mesmo Oxóssi do P5 (agora adulto); o rei é o da folha do Ep. 32; leva ao P8 (já como rei, de volta à mata).
Corte: seco.
Regras: gesto de convite e aceno simples, sem rito nem cerimônia religiosa; sem violência; luminoso. Ok.

### P08, O senhor das matas   [L11, L12] · ~66,2 a 77,5 s (estimado)
Intenção: A assinatura de Origens: Oxóssi sozinho, de costas, olhando a mata e o céu ao entardecer, rei e guardião.
Narração: L11 "Por isso é lembrado como o rei de Ketu e o senhor das matas." L12 "A saga da criação continua na Parte 18."
Imagem: NOVA B7_oxossi_mata_fim.png
Prompt da imagem: Mata ao entardecer dourado, plano geral vertical: no centro-esquerda, Oxóssi adulto de costas e em três quartos, de pé numa pequena elevação de terra e capim, os ombros relaxados, a cabeça erguida, o arco de madeira escura baixo na mão esquerda e a flecha na direita ao lado do corpo, olhando as copas das grandes árvores e o céu à frente, que se estende luminoso até o horizonte; saiote azul-turquesa e pano verde ao vento, faixa de couro, chapéu baixo de couro, eruquerê preso na faixa, contas turquesa; a mata verde-esmeralda embaixo e ao longe, copas banhadas em luz dourada e rosa, pássaros pequenos cruzando o céu; uma linha de luz no horizonte. Cabeça entre y 450 e 800; horizonte em y 700. Canto inferior direito: capim e copas calmos. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; cenário ← B2_mata_trilha.png. Sem rito, sem prece, sem animal ferido, sem violência.
Câmera (código): sobe devagar pelas copas até o céu: (0,4, 0,6, zoom 1,4) → (0,5, 0,35, zoom 1,0), ease in-out, 11,3 s; depois cartela.
Cel: nenhum.
Luz e efeitos: copas em seno leve; pássaros pequenos cruzando em código; sweep dourado de entardecer; poeira dourada; pano em seno; fade suave para dourado na cartela.
Som: mata ao fim do dia: pássaros se recolhendo, vento nas copas, grilos começando; uma nota longa de paz; silêncio na cartela.
Continuidade: a mata do P2 a P5; Oxóssi já como rei e senhor das matas; abre a Parte 18 (Ep. 34).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem violência; luminoso. Ok.

## 5. Notas para o Vinicius
1. O roteiro desta Origens fala de uma flecha única e de paciência, mas nenhuma flecha é disparada em cena: mostrar caçada seria violência sobre animais, então a imagem fica em "esperar, ouvir, aprender".
2. A cartela final do roteiro (Ep. 33) diz "NA PARTE 18 / OSSAIM E O SEGREDO DAS FOLHAS", mas a série Origens usa "A SAGA DA CRIAÇÃO / CONTINUA NA PARTE n" (como no Ep. 25). Fiz a de Origens; trocar se o Vinicius preferir a do roteiro.
3. Dependências: `C_oxossi.png` (Ep. 29), `C_ogum.png` (Ep. 10), `C_rei_festa.png` e `B2_praca_festa.png` (Ep. 32). O rei de Ketu reaproveita o rosto do rei do Ep. 32; a fonte (Johnson) diz só que Ketu era um reino iorubá, então não há ficha própria.

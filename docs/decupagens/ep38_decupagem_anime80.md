# Decupagem anime80 · Ep. 38, A Criação, Parte 20: Omolu e a palha na festa

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep38/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas: depois de L02 e antes de L12, como nos outros episódios, já que o roteiro não marca pausa própria); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de acolhimento e de amizade, sem conflito: Omolu é mostrado com dignidade total. As "marcas" e a "vergonha" do roteiro (L05) ficam SÓ no corpo recolhido, na cabeça baixa e nas mãos fechadas: o corpo vai sempre coberto (manto longo de algodão cru, depois a palha), sem pele à mostra com marcas, sem feridas, sem close em pele; nenhum tom de doença como castigo ou nojo. O rosto de Omolu nunca aparece (de costas, ou sob o capuz baixo, ou sob a palha: é a iconografia dele). Ogum só colhe folhas com as mãos; o àdá fica em repouso, ponta para baixo, nunca em golpe; nenhum corte em palmeira, só colher folhas caídas e finas. O salão é sempre dourado e luminoso; música e riso são sugeridos por luz e por silhuetas, sem dança e sem ritual; ninguém bate palmas em roda nem canta em rito.

## 1. Ficha do episódio
- Série: A Criação, Parte 20 (arco "A palha e o vento"). Título: "Omolu e a palha na festa". Duração estimada: ~74,9 s de fala + 7 s de cartela = ~81,9 s (alvo 1:10 a 1:30), estimada. 157 palavras, 12 falas.
- 8 planos, os mesmos do roteiro (P1 a P8), um por grupo de falas (o P3 do roteiro, "close do corpo com marcas", vira close das mãos fechadas e do manto cru). A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: A Criação contínua, Parte 20, depois da Parte 19 (Ep. 36, O vento que espalhou as folhas: o vulto de palha do P9 é o Omolu daqui) e do Origens do Ep. 37 (Euá). Pareia com o Ep. 39 (Origens, Omolu) e abre a Parte 21 (Ep. 40, O vento que revelou Omolu): o final daqui (L12) deixa o gancho do vento. Ogum é o do Ep. 10 (mesma folha).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Omolu sem palha (P2 a P5, P7 no começo) | `episodios/ep38/anime80/arte/cenarios/C_omolu_pano.png` | CRIAR FOLHA (neste Ep. 38; ficha 4.25 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11): o mesmo homem adulto do vulto do Ep. 36, ainda sem a palha: ombros levemente caídos, postura recolhida e digna, cabeça baixa; manto longo e simples de algodão cru `#D8C7A3` com capuz levantado, cobrindo cabeça, rosto (voltado para baixo, nunca visível), pescoço, braços e corpo até os pés; só os pés descalços e as mãos fechadas (pele marrom-escura lisa, sem marcas) à mostra; faixa vermelha `#A3242A` na cintura; pulseira fina de contas pretas, vermelhas e brancas no punho direito; nenhum xaxará. Fundo cinza liso, de frente, cabeça baixa |
| Omolu com palha (P7 no fim, P8) | `episodios/ep36/anime80/arte/cenarios/C_omolu.png` | CRIAR FOLHA no Ep. 36 (ficha 4.22 do `PERSONAGENS_ANIME80.md`; primeiro uso, vulto no P9): filá e azê de palha da costa clara `#C9A66B` do alto da cabeça aos pés (franja caindo até o chão), rosto totalmente oculto, braços de pele lisa à mostra, faixa vermelha `#A3242A`, pulseiras de contas pretas, vermelhas e brancas, xaxará na mão direita em repouso, descalço; ombros caídos |
| Ogum (P5 a P8) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): homem forte de ~35 anos, cabeça raspada, pele marrom-escura lisa, sem marcas; calça curta azul-escuro `#1F3A68` com faixa larga, mariô dourado de palha de dendezeiro no pescoço, na cintura e nos braços, contas azul-escuras, braceletes de ferro, àdá na mão direita, ponta para baixo, em repouso (nunca erguido); descalço. Aqui amigo atento, olhar brando |
| Orixás da festa em silhueta (P1, P4, P8) | refs de cor: `C_obatala.png` (Obatalá, branco, ficha 3.1), `ep19/.../C_oxum.png` (amarelo-ouro), `ep24/.../C_iemanja.png` (azul-claro), `ep14/.../C_xango.png` (vermelho e branco, sem marcas), `ep16/.../C_oya.png` (coral), `ep34/.../C_ossaim.png` (verde-mata) | só COR e contorno em contraluz dourado, pequenos, sem armas à vista; no P8 alguns rostos pequenos e alegres, sem close |
| Palmeira de dendê (P6) | sem folha | cenário: palmeira alta de folhas finas e desfiadas, cor de palha |
Sem Nanã, sem Iemanjá em cena (só a cor azul-clara em silhueta), sem Oyá em primeiro plano, sem Olodumarê, sem rito, sem Ifá. "Orum" não é nomeado na narração: sem legenda dele.

## 3. Lista de imagens
Novas (8), em `episodios/ep38/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_salao_orum_chegam.png | P01 |
| B2_omolu_porta_costas.png | P02 |
| B3_omolu_maos_fechadas.png | P03 |
| B4_salao_luz_limiar.png | P04 |
| B5_ogum_ve_omolu.png | P05 |
| B6_ogum_palmeira_folhas.png | P06 |
| B7_ogum_veste_palha.png | P07 |
| B8_omolu_entra_festa.png | P08 |
Reaproveitadas: nenhuma imagem pronta serve (o salão, a porta, a palmeira e a palha são novos). Referência de cenário ligada: `B1_salao_orum_chegam.png` (o mesmo salão) no P2, P4 e P8; `B2_omolu_porta_costas.png` (a mesma porta e o mesmo chão) no P3, P5 e P7. Folhas a gerar antes das cenas: `C_ogum.png` (Ep. 10), `C_omolu.png` (Ep. 36), `C_omolu_pano.png` (aqui).

## 4. Cartelas
- Abertura: "PARTE 20" (dourado, 50) + "OMOLU E A" / "PALHA" / "NA FESTA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Omolu" em L04; "Ogum" em L07.
- Final: "NA PARTE 21" / "O VENTO QUE REVELOU OMOLU" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O salão aceso para a festa   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: Abrir com alegria: depois do vento e das folhas, os orixás fazem uma festa num grande salão dourado.
Narração: L01 "Depois que o vento espalhou as folhas, os orixás fizeram uma festa." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_salao_orum_chegam.png
Prompt da imagem: Grande salão aberto de colunas altas e arcos claros, em luz dourada e rosa quente de fim de tarde, plano geral vertical: o chão de lajes claras refletindo a luz, folhas brilhantes (verdes, âmbar e lilás) em guirlandas leves penduradas entre as colunas e pousadas pelo chão, lamparinas de luz dourada flutuando; no centro-esquerda, ao longe, pela grande porta de arco ao fundo, um grupo de uns oito orixás chegando em fila solta, em silhuetas coloridas pequenas e em contraluz dourado (branco de Obatalá, amarelo-ouro, azul-claro, vermelho e branco, coral e marrom, verde-mata), conversando e sorrindo; sem rostos de perto, sem armas à vista, sem rito; pétalas e poeira dourada no ar. Salão entre y 300 e 1300, orixás entre y 750 e 1050. Canto inferior direito: lajes do chão e folhas calmas. [ESTILO]. Referências ligadas: cores ← C_obatala.png, C_oxum.png, C_iemanja.png, C_xango.png, C_oya.png, C_ossaim.png. Sem rito, sem oferenda, sem altar, sem escuro.
Câmera (código): panorâmica horizontal suave da esquerda para a direita, mostrando o salão e a chegada: (0,3, 0,55, zoom 1,15) → (0,65, 0,55, zoom 1,3), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; lamparinas e glints piscando; folhas caindo devagar; sweep dourado passando pelas colunas; poeira dourada; silhuetas com leve balanço.
Som: murmúrio alegre de muita gente conversando, passos leves no piso de lajes, risos curtos; um sino quando o título entra; música de festa calorosa, sem batuque ritual.
Continuidade: os orixás e as folhas do Ep. 36 (P6 a P8), agora numa festa; leva ao P2 (a porta por fora).
Corte: seco (a pausa longa vem antes de L03).
Regras: festa de convivência, sem rito, sem oferenda, sem dança ritual; luminoso. Ok.

### P02, Todos chegam, menos Omolu   [L03, L04] · ~14,3 a 24,6 s (estimado)
Intenção: O contraste: de um lado a festa cheia de cores; do outro, Omolu sozinho, parado diante da grande porta, de costas.
Narração: L03 "Numa das versões, todos chegaram com seus colares e suas cores." L04 "Menos Omolu, que parou sozinho diante da grande porta e ali ficou."
Imagem: NOVA B2_omolu_porta_costas.png
Prompt da imagem: Plano médio-geral vertical, ao fim da tarde dourada e rosa, do lado de fora da grande porta de arco alto do salão da festa: a luz quente e dourada sai pela porta aberta e cai sobre os degraus de pedra clara; no centro-esquerda, em primeiro plano, de costas e em três quartos, parado no pé dos degraus, Omolu, um homem adulto de ombros levemente caídos, coberto da cabeça aos pés por um manto longo de algodão cru com capuz levantado e a cabeça baixa, só os pés descalços e a faixa vermelha na cintura à mostra, as mãos fechadas junto ao corpo, o corpo todo recolhido; a luz dourada da porta desenha o contorno dele; pela porta, ao fundo, pequenas silhuetas coloridas de orixás se movendo na festa; folhas em brilho e flores nos degraus. Omolu entre y 500 e 1150, cabeça entre y 520 e 750. Canto inferior direito: degraus e chão calmos. [ESTILO]. Referências ligadas: Omolu → C_omolu_pano.png; cenário ← B1_salao_orum_chegam.png. Rosto nunca visível, sem marcas à mostra, sem ferida, sem rito.
Câmera (código): começa na festa e vem até Omolu: (0,6, 0,45, zoom 1,0) → (0,4, 0,6, zoom 1,3), ease in-out, 10,3 s; sem tremida.
Cel: opcional, Omolu (recorte, `C_omolu_pano.png`, de costas) com respiração lenta de 1 px a 12 fps.
Luz e efeitos: legenda dourada "Omolu" em L04; luz da porta pulsando de leve; folhas e pétalas caindo; sweep dourado sobre as colunas; manto em seno mínimo.
Som: a festa ao longe, abafada: risos e música suave; um vento fino do lado de fora; um silêncio ao redor dele; uma nota de violoncelo terna.
Continuidade: a porta do P1 vista de fora; o mesmo Omolu volta nos P3, P5 e P7; leva ao P3 (as mãos fechadas).
Corte: seco.
Regras: Omolu de costas, rosto nunca à vista, corpo coberto; sem rito; luminoso. Ok.

### P03, As mãos fechadas e os ombros caídos   [L05] · ~25,0 a 30,6 s (estimado)
Intenção: O que ele sente: vergonha de ser visto. Mostrada só no corpo recolhido, nunca em pele marcada.
Narração: L05 "Ele tinha o corpo cheio de marcas e sentia vergonha de ser visto."
Imagem: NOVA B3_omolu_maos_fechadas.png
Prompt da imagem: Plano baixo e próximo, da cintura para baixo e depois subindo, em luz dourada quente que vem da porta, plano vertical: Omolu parado no pé dos degraus, de três quartos e de lado, o manto longo de algodão cru cobrindo o corpo e os braços até os punhos, as duas mãos fechadas e apertadas uma contra a outra junto ao corpo (a pele das mãos é lisa e marrom-escura, sem marcas; uma pulseira fina de contas pretas, vermelhas e brancas no punho direito), os ombros caídos para dentro, a cabeça baixa sob o capuz levantado de modo que o rosto não aparece (só o queixo e o capuz), os pés descalços firmes no chão; a luz quente da porta o contorna de leve, e uma única folha pequena e brilhante pousa no ombro dele; ao fundo, desfocados, os degraus e a luz dourada da festa. Mãos entre y 700 e 1000, cabeça entre y 420 e 700. Canto inferior direito: degraus e chão calmos. [ESTILO]. Referências ligadas: Omolu → C_omolu_pano.png; cenário ← B2_omolu_porta_costas.png. Sem close em pele, sem marcas, sem ferida, sem rosto, sem rito.
Câmera (código): baixa, sobe devagar das mãos para a cabeça baixa: (0,45, 0,7, zoom 1,3) → (0,45, 0,5, zoom 1,3), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a folhinha no ombro pulsa em glow dourado; poeira dourada; luz da porta pulsando muito de leve; manto em seno mínimo.
Som: a festa ao longe, quase só um zumbido; um respirar longo e baixo; música reduzida a uma nota terna e lenta.
Continuidade: o Omolu do P2, agora de lado; a folhinha no ombro é a mesma que fica no ombro dele no P5 (detalhe de continuidade); leva ao P4.
Corte: seco.
Regras: vergonha mostrada só na postura, corpo coberto, rosto fora de quadro; nenhuma ferida, nenhuma pele marcada; luminoso. Ok.

### P04, Música e riso lá dentro   [L06] · ~31,0 a 36,6 s (estimado)
Intenção: O que ele quer e não consegue: a alegria está logo ali, a um passo; o pé não se mexe.
Narração: L06 "Lá dentro havia música e riso, mas ele não conseguia dar um passo."
Imagem: NOVA B4_salao_luz_limiar.png
Prompt da imagem: Câmera dentro do limiar da grande porta, olhando para dentro do salão dourado, plano médio-geral vertical: em primeiro plano à esquerda e cortado pela borda, o pé descalço de Omolu e a barra do manto de algodão cru no último degrau, parado à beira da luz; do lado de dentro, à frente, o salão cheio de luz dourada, folhas brilhantes em guirlandas, lamparinas flutuando, e muitas silhuetas coloridas de orixás em pé e sentados, conversando, sorrindo e rindo (branco, amarelo-ouro, azul-claro, vermelho e branco, coral e marrom), alguns com folhas brilhando nas mãos; no alto, instrumentos de música apenas sugeridos por notas de luz dourada que sobem em fios curvos (sem tambores, sem rito, sem dança); poeira dourada. Pé de Omolu entre y 1000 e 1250 à esquerda (fora da janela de Libras, que começa em x 678); salão entre y 400 e 1100. Canto inferior direito: lajes do chão e luz calmas. [ESTILO]. Referências ligadas: cenário ← B1_salao_orum_chegam.png; Omolu → C_omolu_pano.png (só pé e barra do manto). Sem rosto de Omolu, sem tambor ritual, sem dança de rito, sem escuro.
Câmera (código): passa devagar pela porta, entrando no salão sem atravessar: (0,3, 0,6, zoom 1,0) → (0,6, 0,5, zoom 1,3), ease in-out, 5,6 s; o pé de Omolu fica parado e fora do foco no fim; sem tremida.
Cel: nenhum.
Luz e efeitos: notas de luz dourada subindo em partículas curvas; silhuetas com balanço leve de risada; lamparinas piscando; sweep dourado; poeira.
Som: música alegre e suave (flauta e cordas, sem batuque), risos de muita gente, taças e passos leves; o som some um pouco quando a câmera vem do pé dele.
Continuidade: o salão do P1 por dentro; o pé e o manto são os do P3; leva ao P5.
Corte: seco.
Regras: música e riso só sugeridos por luz e silhuetas; sem rito, sem dança de culto; luminoso. Ok.

### P05, Ogum vê o amigo sozinho   [L07] · ~37,0 a 43,1 s (estimado)
Intenção: A amizade: Ogum, o ferreiro, percebe o amigo parado lá fora e se aproxima sem pressa.
Narração: L07 "Ogum, o ferreiro, viu o amigo sozinho lá fora e se aproximou sem pressa."
Imagem: NOVA B5_ogum_ve_omolu.png
Prompt da imagem: Plano médio-geral vertical, à luz dourada e rosa que sai da porta aberta do salão, ao pé dos degraus de pedra: no centro-esquerda, Ogum de corpo inteiro e três quartos, descendo o último degrau com passos calmos na direção do amigo, homem forte de uns 35 anos, cabeça raspada, pele marrom-escura lisa e sem marcas, calça curta azul-escuro com faixa larga, franja de palha de dendezeiro dourada no pescoço, na cintura e nos braços, contas azul-escuras, braceletes de ferro, descalço, a mão direita com o facão largo de ferro e lâmina curva apontado para o chão, em repouso e relaxado, a mão esquerda aberta e estendida um pouco à frente em sinal de amizade, o rosto brando e atento, quase um sorriso, olhando para Omolu; à direita e à frente, de costas e em três quartos, Omolu de manto longo de algodão cru com capuz levantado e a cabeça baixa, as mãos fechadas junto ao corpo, ombros caídos, uma folhinha brilhante no ombro; a luz dourada contorna os dois. Ogum entre y 450 e 1150, rosto entre y 450 e 750; Omolu entre y 600 e 1150, bem à direita do centro mas acima da janela de Libras (pés até y 1150). Canto inferior direito: degraus e chão calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Omolu → C_omolu_pano.png; cenário ← B2_omolu_porta_costas.png. Sem golpe, sem arma erguida, sem sangue, sem rito.
Câmera (código): começa em Ogum e passa a Omolu, "trocando" entre os dois: (0,35, 0,55, zoom 1,2) → (0,6, 0,6, zoom 1,25), ease in-out, 6,1 s; sem tremida.
Cel: opcional, Ogum (recorte, `C_ogum.png`) descendo o degrau e se aproximando, balanço de passo de 2 px a 12 fps.
Luz e efeitos: legenda dourada "Ogum" em L07; luz da porta; folhas caindo; glints no ferro e no mariô; manto em seno mínimo; sweep dourado.
Som: passos firmes e calmos de Ogum, um tilintar leve de ferro e de palha; a festa ao fundo, mais baixa; música: um tema de amigo, caloroso.
Continuidade: o Omolu dos P2 e P3 (manto cru e a folhinha no ombro); Ogum sai da festa; leva ao P6.
Corte: seco.
Regras: Ogum com o àdá só em repouso, ponta para baixo; sem violência; sem rito; luminoso. Ok.

### P06, Ogum colhe folhas de palmeira   [L08] · ~43,4 a 49,1 s (estimado)
Intenção: O gesto de cuidado: Ogum vai à palmeira e junta folhas finas e desfiadas, cor de palha, para o amigo.
Narração: L08 "Foi até a palmeira e juntou folhas finas e desfiadas, cor de palha."
Imagem: NOVA B6_ogum_palmeira_folhas.png
Prompt da imagem: Fim de tarde dourado e rosa ao lado do salão, plano médio vertical: uma grande palmeira de dendê, de tronco claro e escamoso e copa de folhas finas e desfiadas cor de palha `#C9A66B` que caem em franjas macias, sob uma luz dourada que as faz brilhar; no centro-esquerda, Ogum de corpo inteiro e três quartos, de pé junto ao pé da palmeira, juntando com as duas mãos um grande feixe de folhas finas caídas e desfiadas, já macias e claras, que apoia no braço (o facão largo de ferro está encostado, em repouso, ponta para baixo, no tronco da palmeira ao lado, sem ser usado); ele sorri de leve com ternura, olhando as folhas; ao redor, folhas finas soltas brilhando em dourado, flores pequenas no capim; ao fundo, bem pequena, a luz do salão. Ogum entre y 450 e 1250, rosto entre y 450 e 750. Canto inferior direito: capim e chão calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png. Sem corte da palmeira, sem golpe do facão, sem rito.
Câmera (código): empurra devagar de Ogum para as folhas nas mãos: (0,4, 0,5, zoom 1,1) → (0,45, 0,6, zoom 1,4), ease in-out, 5,7 s; sem tremida.
Cel: opcional, as folhas desfiadas (recorte) balançando e caindo em fios a 12 fps.
Luz e efeitos: glints dourados nas folhas; fios de palha em seno; poeira dourada; sweep dourado; folhas pequenas flutuando.
Som: vento fino nas palmas, um farfalhar suave e seco de folhas desfiadas; os passos dele no capim; música terna.
Continuidade: a palha é a mesma do mariô dourado de Ogum (a cor e o material se repetem); o facão fica no tronco, em repouso; leva ao P7.
Corte: seco.
Regras: Ogum só colhe folhas, sem cortar nada com o àdá; sem rito; luminoso. Ok.

### P07, Ogum veste Omolu de palha   [L09, L10] · ~49,4 a 61,5 s (estimado)
Intenção: O ato de carinho: Ogum veste o amigo de palha, devagar, da cabeça aos pés, até ele ficar inteiro coberto, com a palha caindo em franjas até o chão.
Narração: L09 "Com cuidado, vestiu Omolu da cabeça aos pés, até as marcas sumirem." L10 "A palha cobria o rosto e o corpo, e caía em franjas até o chão."
Imagem: NOVA B7_ogum_veste_palha.png
Prompt da imagem: Ao pé dos degraus de pedra, em luz dourada e rosa quente que sai da porta aberta do salão, plano vertical: no centro-esquerda, Omolu de pé e de frente em três quartos, imóvel e de ombros caídos, já vestido da cabeça aos pés por palha da costa clara cor de palha `#C9A66B` em franjas macias e longas, o capuz de palha cobrindo toda a cabeça e o rosto (o rosto não aparece), as franjas descendo do alto da cabeça aos pés e caindo até o chão em camadas, só os pés descalços e os braços de pele marrom-escura lisa à mostra, uma faixa vermelha na cintura aparecendo entre as franjas, a mão direita com um xaxará (feixe curvo de nervuras de palmeira com contas pretas, vermelhas e brancas) em repouso; ao lado e um pouco atrás, Ogum, o rosto brando e atento, ajeitando com as duas mãos, com cuidado, uma última franja de palha sobre o ombro de Omolu, o facão preso na faixa da cintura, em repouso e fora de vista; no chão, em volta dos pés dos dois, restos de folhas finas de palha e folhinhas brilhando; a luz dourada da porta faz a palha brilhar como ouro claro. Omolu entre y 400 e 1250, cabeça entre y 420 e 700; Ogum à esquerda entre y 450 e 1250. Canto inferior direito: degraus e chão calmos. [ESTILO]. Referências ligadas: Omolu → C_omolu.png (palha, rosto oculto); Ogum → C_ogum.png; cenário ← B2_omolu_porta_costas.png. Sem rosto de Omolu, sem pele marcada, sem ferida, sem rito, sem escuro.
Câmera (código): sobe devagar dos pés à cabeça coberta: (0,45, 0,85, zoom 1,5) → (0,45, 0,35, zoom 1,3), ease in-out, 12,1 s; sem tremida.
Cel: opcional, as franjas de palha (recorte) balançando e caindo a 12 fps; Ogum com a mão ajeitando a franja a 12 fps; ou crossfade em L09 do Omolu de manto cru (`C_omolu_pano.png`) para o Omolu de palha (`C_omolu.png`), sobre o cenário.
Luz e efeitos: a palha brilha em dourado claro; glints e poeira; folhinhas e fios de palha caindo; sweep dourado; franjas em seno leve.
Som: o farfalhar suave e longo da palha sendo ajeitada; passos pequenos; vento fino; música terna e crescente, sem batuque.
Continuidade: o Omolu do P5 (manto cru) agora de palha; a palha é a do P6; o Omolu de palha é o da folha `C_omolu.png`; leva ao P8.
Corte: seco.
Regras: Omolu coberto, rosto sob a palha, sem pele marcada à mostra; sem tom de doença; sem rito (vestir é só carinho entre amigos); luminoso. Ok.

### P08, Omolu entra e a festa o recebe   [L11, L12] · ~61,9 a 74,9 s (estimado)
Intenção: A acolhida: Omolu entra coberto de palha, a festa inteira o recebe com alegria; e, no fim, o gancho: a palha esconde algo grandioso, e falta um vento.
Narração: L11 "Só então Omolu entrou, e a festa inteira o recebeu com alegria." L12 "Mas a palha escondia algo grandioso, e ainda faltava um vento passar por ali."
Imagem: NOVA B8_omolu_entra_festa.png
Prompt da imagem: Grande salão dourado visto de dentro, plano geral vertical: no centro-esquerda, parado no limiar da grande porta de arco aberta à luz do fim de tarde, Omolu de corpo inteiro e de frente, coberto da cabeça aos pés por palha da costa clara cor de palha, o rosto oculto, a postura ainda recolhida mas firme, a palha brilhando em dourado claro com a luz da porta atrás dele; à frente dele, o salão cheio de orixás em silhuetas coloridas e pequenas (branco de Obatalá, amarelo-ouro, azul-claro, vermelho e branco, coral e marrom, verde-mata, azul-escuro de Ogum que entra logo atrás), todos virados para ele com os braços abertos e rostos pequenos e sorridentes, sem close, em recepção calorosa; folhas brilhantes em guirlandas, lamparinas flutuando, pétalas caindo; um fio fino de luz clara dourada escapa por baixo das franjas, nos pés dele. Omolu entre y 400 e 1200; orixás entre y 650 e 1050. Canto inferior direito: lajes do chão calmas. [ESTILO]. Referências ligadas: Omolu → C_omolu.png; Ogum → C_ogum.png (de costas, atrás de Omolu, pequeno); cenário ← B1_salao_orum_chegam.png. Sem rosto de Omolu, sem rito, sem oferenda, sem dança de culto, sem escuro.
Câmera (código): começa aberta no salão e empurra devagar para Omolu: (0,5, 0,5, zoom 1,0) → (0,4, 0,5, zoom 1,35), ease in-out, 13,0 s; a partir de L12, desacelera quase parando.
Cel: opcional, Omolu (recorte, `C_omolu.png`) dando um passo à frente em L11 e parando; as silhuetas em risada e braços abertos com balanço de 2 px a 12 fps.
Luz e efeitos: o fio de luz clara sob as franjas pulsa devagar em L12; folhas e pétalas caindo; glints; poeira dourada; no fim, as duas folhas da porta se fecham como duas faixas de luz dourada que deslizam das bordas para o centro (cartões), dando "a porta fecha em luz dourada"; fade suave para a cartela.
Som: a festa explode em palmas e risadas calorosas; passos; um acorde caloroso; em L12, o som da festa abaixa, um vento fino e distante, e uma nota longa e misteriosa; silêncio na cartela.
Continuidade: o salão do P1 e do P4; o Omolu de palha é o do P7; o fio de luz sob a palha é o gancho do Ep. 40 (Parte 21); leva à cartela.
Corte: fade para a cartela final.
Regras: Omolu acolhido e digno, rosto sob a palha, sem pele marcada; sem rito, sem oferenda; luminoso. Ok.

## 5. Notas para o Vinicius
1. O P3 do roteiro ("close do corpo de Omolu com marcas discretas") virou close das mãos fechadas e do manto longo: por decisão do canal, nenhuma marca ou pele doente aparece; a vergonha vive só na postura. L09 diz "até as marcas sumirem": o plano mostra só a palha cobrindo, sem nada à mostra antes.
2. Omolu fica sempre sem rosto visível (de costas, capuz baixo, palha). Foi criada a folha `C_omolu_pano.png` (manto cru com capuz) para os planos antes da palha; a folha da palha é a do Ep. 36.
3. O "Orum" citado no roteiro (Nomes novos para a legenda dourada) não é dito na narração: não há legenda dele aqui. O salão é só "o salão da festa", dourado.
4. A pausa longa de 1,4 s antes de L12 não está marcada no roteiro; usei a regra dos outros episódios. Ajustar com o `tempos.json`.

# Decupagem anime80 · Ep. 35, Origens: Ossaim, o guardião da mata

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep35/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de escuta e de cuidado, sem conflito: as folhas são só o tema (brilho e cor, nunca receita, nunca preparo, nunca rito); Ossaim é mostrado com dignidade total, sempre sereno; a "perna só" da tradição (L08 e L09) é só imagem de firmeza, sugerida pelo pano longo, pelo cajado e pela sombra da árvore de um tronco só, sem destaque, sem caricatura e sem deformar o corpo; o olho único da ficha não é mostrado. A mata é sempre luminosa (luz dourada e pérola filtrada pelas copas).

## 1. Ficha do episódio
- Série: Origens: Ossaim. Título: "Ossaim, o guardião da mata". Duração estimada: ~81,0 s de fala + 7 s de cartela = ~88,0 s (alvo 1:10 a 1:30), estimada. 171 palavras, 12 falas.
- 8 planos. Os 8 planos são os do roteiro (P1 a P8), um por grupo de falas. A pausa longa de 1,4 s cai depois de L02 e antes de L12. O flash da cabaça e dos orixás (P7 do roteiro) é uma imagem nova, com Ossaim, para não depender do Ep. 34 e mostrar que "foi a ele que olharam".
- Continuidade: Origens ímpar, logo depois da Parte 18 (Ep. 34) e do Ep. 33; mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Ossaim de costas olhando a mata ao entardecer, as copas e o céu). Pareia com o Ep. 36 (Parte 19, O vento que espalhou as folhas). É o mesmo Ossaim do Ep. 34 (mesma folha `C_ossaim.png`). A cabaça do P7 é a de `P_cabaca.png` (Ep. 34). A cartela final fala da Parte 19.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ossaim (todos os planos, menos P1 e P4 em detalhe) | `episodios/ep34/anime80/arte/cenarios/C_ossaim.png` | CRIAR FOLHA no Ep. 34 (ficha completa na decupagem dele): homem esguio de meia-idade, pele marrom-escura, dreads grossos presos para trás com uma tira de folha, pano longo verde-mata `#5A9A3C` e branco `#F4F2EA`, contas verdes e brancas, haste de Ossaim (cajado alto de ferro escuro com pequeno pássaro de ferro no topo cercado de 7 pontas curtas e curvas) na mão DIREITA, cesto de palha vazio na mão ESQUERDA; perna única só sugerida pelo pano e pelo cajado, dignidade total. Aqui sempre sereno e firme |
| Cabaça (P7, pequena, no alto) | `episodios/ep34/anime80/arte/cenarios/P_cabaca.png` | CRIAR FOLHA no Ep. 34 (objeto: cabaça de duas bolhas, creme-dourada, tampa de palha, corda de fibra; sem fitas, búzios ou arranjo) |
| Orixás em silhueta colorida (P7, ao longe, pequenos) | refs de cor: `C_obatala.png` (Obatalá, branco, ficha 3.1), `ep19/.../C_oxum.png` (amarelo), `ep10/.../C_ogum.png` (azul-escuro) | só COR e contorno em contraluz, sem rosto, sem armas à vista, em fila calma na borda da clareira |
| Pássaros e bichos da mata (P5, P8) | sem folha | cenário: pássaros pequenos e coloridos (turquesa, amarelo, verde), um pequeno antílope e um coelho do mato; sem caça, sem animal ferido |
Sem Obatalá em primeiro plano, sem Oxóssi, sem Oyá (o vento só vem na Parte 19), sem Olodumarê.

## 3. Lista de imagens
Novas (8), em `episodios/ep35/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_folha_treme.png | P01 |
| B2_ossaim_mata.png | P02 |
| B3_plantas_toque.png | P03 |
| B4_mao_galho.png | P04 |
| B5_passaros_ombros.png | P05 |
| B6_sombra_arvore.png | P06 |
| B7_orixas_olham.png | P07 |
| B8_ossaim_costas_entardecer.png | P08 |
Reaproveitadas: nenhuma imagem pronta serve (Ossaim, os detalhes e a clareira são novos). Referência de cenário ligada: `ep34/.../B1_mata_folhas_brilham.png` (a mesma mata) no P2 e P8; `ep34/.../B6_orixas_clareira.png` no P7. Folhas a gerar antes das cenas: `C_ossaim.png`, `P_cabaca.png` (Ep. 34).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OSSAIM, O" / "GUARDIÃO" / "DA MATA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ossaim" em L03.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 19" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (a própria L12 diz a frase; o roteiro lista "NA PARTE 19 / O VENTO QUE ESPALHOU AS FOLHAS", que fica para o Ep. 36, ver nota 3).

---

### P01, A folha que treme   [L01, L02] · ~0,0 a 11,7 s (estimado)
Intenção: Abrir com o mistério sereno: uma folha que treme sem vento, como se falasse.
Narração: L01 "Havia um orixá que ouvia o que as folhas diziam." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_folha_treme.png
Prompt da imagem: Close de uma grande folha verde-clara e macia em primeiro plano, no centro-esquerda do quadro, num galho da mata em luz dourada e pérola de manhã: a folha treme de leve, com ondinhas de luz dourada saindo dela como um som visível (círculos finos e translúcidos); gotinhas de orvalho brilhando nas bordas; ao fundo, desfocada, a mata verde em muitas camadas, raios de luz entre as árvores e pontinhos de luz dourada. Sem pessoas. Folha entre y 450 e 1100. Canto inferior direito: folhagem desfocada e calma. [ESTILO]. Sem personagens, sem mãos, sem preparo.
Câmera (código): recua pela mata a partir da folha: (0,3, 0,55, zoom 1,6) → (0,5, 0,5, zoom 1,0), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; a folha treme em código (balanço mínimo de 1 px, 12 fps) com círculos de luz que se espalham; raios de luz; poeira dourada; folhas em seno.
Som: mata de manhã em silêncio de vento, a folha "falando" como um tilintar muito baixo e musical; um sino quando o título entra; nota de mistério e carinho.
Continuidade: é a mata do Ep. 34 P1, agora mais íntima; leva ao P2 (a mata inteira e quem a escuta).
Corte: seco (a pausa longa vem antes de L03).
Regras: só folha e luz; luminoso. Ok.

### P02, Ossaim no meio da mata   [L03] · ~13,4 a 18,6 s (estimado)
Intenção: Mostrar o isolamento sereno: um homem sozinho entre árvores altas, longe das cidades.
Narração: L03 "Numa das versões, Ossaim vivia no meio da mata, longe das cidades."
Imagem: NOVA B2_ossaim_mata.png
Prompt da imagem: Mata alta e antiga em luz dourada e pérola de manhã, plano geral vertical: troncos enormes e retos subindo até as copas, samambaias e flores pequenas no chão, raios de luz descendo em colunas entre as árvores; no centro-esquerda, bem pequeno e inteiro no quadro, Ossaim caminhando devagar por uma trilha estreita de terra e folhas, homem esguio de meia-idade, pele marrom-escura, dreads presos para trás, pano longo verde-mata e branco, contas verdes e brancas, apoiado com a mão direita no cajado alto de ferro escuro com o pequeno pássaro de ferro e as 7 pontas curvas no topo, o passo calmo e firme, um pequeno cesto de palha vazio na mão esquerda; nenhum sinal de cidade, só mata. Ossaim entre y 700 e 1150. Canto inferior direito: trilha e samambaias calmas. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; cenário ← `ep34/.../B1_mata_folhas_brilham.png`. Sem rito, sem receita, sem violência.
Câmera (código): caminha ao lado dele, deslizando para a direita: (0,3, 0,6, zoom 1,1) → (0,55, 0,55, zoom 1,2), ease in-out, 5,2 s; balanço leve de passo (2 px).
Cel: opcional, Ossaim (recorte, `C_ossaim.png`) andando devagar da esquerda para a direita a 12 fps, apoiado no cajado.
Luz e efeitos: legenda dourada "Ossaim" em L03; colunas de luz (`rays_layer`); poeira dourada; folhas caindo devagar; glints no pano; samambaias em seno.
Som: mata de manhã: pássaros, insetos, vento fino; passos lentos de um homem e um bastão batendo suave no chão; música calorosa e solitária.
Continuidade: a mata do P1; é a mesma mata do P3 em diante.
Corte: seco.
Regras: Ossaim com dignidade, perna única só sugerida pelo pano; sem rito; luminoso. Ok.

### P03, A planta que cura, a que dá força, a que dá sono   [L04] · ~19,0 a 26,8 s (estimado)
Intenção: O conhecimento paciente: ele conhece cada planta, e só toca nelas, sem arrancar.
Narração: L04 "Ele aprendeu a conhecer cada planta: a que cura, a que dá força e a que dá sono."
Imagem: NOVA B3_plantas_toque.png
Prompt da imagem: Detalhe do chão e dos arbustos da mata em luz dourada e pérola, plano vertical: três plantas diferentes lado a lado, em primeiro plano: à esquerda uma de folhas largas e macias e brilho verde-dourado suave (a que cura), no centro uma de folhas pontudas e firmes e brilho âmbar-dourado quente (a que dá força), à direita uma de folhas finas e flores pequenas lilás-pérola com brilho lilás suave (a que dá sono); a mão direita de Ossaim, de pele marrom-escura, com pulseira de fibra verde, toca de leve a folha do meio, só um toque de ponta de dedos, sem arrancar nada; ao fundo, a mata desfocada em dourado e pérola. Mão entre y 700 e 1000 (à esquerda); plantas entre y 600 e 1300. Canto inferior direito: chão e capim calmos. [ESTILO]. Sem rosto, sem receita, sem preparo, sem rito, sem arrancar folha.
Câmera (código): desliza de planta em planta e termina na mão: (0,25, 0,6, zoom 1,25) → (0,6, 0,55, zoom 1,35), ease in-out, 7,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: cada planta acende em glow de uma cor ao ser olhada (verde-dourado, âmbar, lilás), uma depois da outra em 6 s; glints no orvalho; poeira dourada; plantas em seno leve.
Som: cada planta com uma nota (suave, firme e ninando); o roçar leve de um dedo numa folha; vento fino; música calma.
Continuidade: a mata do P2; a mão é a de Ossaim, que no P4 está parada sobre um galho; as três plantas são cenário (sem receita).
Corte: seco.
Regras: plantas só como tema e luz; sem receita nem preparo; sem arrancar; sem rito; luminoso. Ok.

### P04, A regra que ele nunca quebrava   [L05, L06] · ~27,1 a 42,3 s (estimado)
Intenção: O coração do personagem: a mão parada sobre um galho, a folha intacta, "cada folha é uma vida pequena".
Narração: L05 "E havia uma regra que ele nunca quebrava: não arrancar uma folha sem saber o valor dela." L06 "Para ele, cada folha era uma vida pequena, e só devia sair do galho quando fosse preciso."
Imagem: NOVA B4_mao_galho.png
Prompt da imagem: Close de uma mão de pele marrom-escura, de dedos longos e calmos, com uma pulseira fina de fibra verde, parada no ar sobre um galho verde com várias folhas viçosas, sem tocá-las, a um dedo de distância, a ponto de decidir não colher; uma folha pequena e nova no centro do galho brilha de leve em verde-dourado, com uma gota de orvalho na ponta; ao fundo, desfocado, o rosto sereno e atento de Ossaim (olhar baixo sobre a folha, expressão de respeito, quase um sorriso) e a mata em luz dourada e pérola suave. Mão e galho entre y 600 e 1100 (à esquerda); rosto desfocado entre y 400 e 700. Canto inferior direito: folhagem desfocada e calma. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png (só rosto e mão). Sem arrancar, sem corte, sem receita, sem rito.
Câmera (código): empurra devagar sobre a mão e a folha: (0,35, 0,55, zoom 1,2) → (0,4, 0,5, zoom 1,5), ease in-out, 15,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o glow da folha pulsa devagar (como um coração pequeno); a gota de orvalho brilha e desliza 10 px; poeira dourada; raios finos; galho em seno mínimo.
Som: um silêncio de respeito, um tilintar baixo e puro da folha, vento quase parado; música quase só uma nota longa e terna.
Continuidade: a mão do P3; a folha é a mesma da primeira imagem do episódio (uma folha pequena que "fala"); leva ao P5.
Corte: seco.
Regras: a regra mostrada é "não arrancar"; sem receita, sem rito, sem corte; luminoso. Ok.

### P05, Os bichos confiam nele   [L07] · ~42,6 a 49,2 s (estimado)
Intenção: O resultado do respeito: os bichos da mata se aproximam, e os pássaros pousam nos ombros de Ossaim.
Narração: L07 "Por isso os bichos da mata confiavam nele, e os pássaros pousavam em seus ombros."
Imagem: NOVA B5_passaros_ombros.png
Prompt da imagem: Plano médio vertical na mata em luz dourada e pérola de manhã: no centro-esquerda, Ossaim de frente e em três quartos, de pé, sereno, o rosto brando e quase sorrindo, apoiado com a mão direita no cajado alto de ferro escuro com o pequeno pássaro de ferro e as 7 pontas curvas no topo, a respiração calma; pano longo verde-mata e branco, contas verdes e brancas; vários pássaros pequenos e coloridos (turquesa, amarelo, verde, laranja suave) pousados nos ombros, na cabeça e no cajado dele, um deles bem perto da orelha, como se contasse um segredo; aos pés, sem medo, um pequeno antílope e um coelho do mato olhando para cima; raios de luz dourada, folhas caindo devagar. Rosto entre y 400 e 750. Canto inferior direito: capim e flores calmos. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png. Sem caça, sem animal ferido, sem rito.
Câmera (código): plano médio quase fixo com respiração lenta: (0,4, 0,52, zoom 1,15) → (0,4, 0,48, zoom 1,25), ease in-out, 6,5 s; sem tremida.
Cel: opcional, os pássaros (recortes) mexendo a cabeça e batendo as asas de leve a 12 fps; um pássaro novo pousa no ombro em L07.
Luz e efeitos: raios de luz sobre o rosto; penas pequenas flutuando; folhas caindo devagar; glints nas penas; poeira dourada.
Som: canto de vários pássaros ao mesmo tempo, claros e doces, um bater de asas leve quando um pousa, passos miúdos de bichos; música calorosa.
Continuidade: o Ossaim do P2; os pássaros e os bichos voltam, menores, no P8; as plantas do P3 e P4 estão atrás dele, desfocadas.
Corte: seco.
Regras: bichos em confiança, sem caça; sem rito; luminoso. Ok.

### P06, Firme como uma árvore   [L08, L09] · ~49,5 a 62,0 s (estimado)
Intenção: A imagem da tradição: a perna única como firmeza, não como falta; ele pertence à mata.
Narração: L08 "Em muitas tradições, ele é lembrado com uma perna só, firme como uma árvore." L09 "Não é uma falta: é um jeito de dizer que ele pertence à mata."
Imagem: NOVA B6_sombra_arvore.png
Prompt da imagem: Câmera baixa, quase ao nível do chão, numa clareira da mata em luz dourada de fim de manhã, plano vertical: no centro-esquerda, Ossaim de pé ao lado de uma grande árvore de um único tronco largo e firme que sobe até as copas, ele também firme e imóvel, apoiado no cajado, o pano longo verde-mata e branco caindo até quase o chão e cobrindo uma perna dobrada, só uma perna descalça e forte à mostra, o corpo inteiro, ereto e saudável, o rosto sereno e digno olhando para a frente; sobre o chão de terra e folhas, uma sombra longa e suave do tronco da árvore e dele juntos, uma só base, como duas árvores gêmeas; raios de luz atravessam as folhas, flores pequenas no capim. Ossaim entre y 450 e 1250; rosto entre y 450 e 750. Canto inferior direito: sombra e capim calmos. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png. Corpo inteiro e saudável, sem deformação, sem destaque da perna, sem caricatura, sem susto, sem rito.
Câmera (código): baixa, empurra de leve e sobe pela árvore: (0,35, 0,75, zoom 1,05) → (0,4, 0,45, zoom 1,3), ease in-out, 12,5 s; sem tremida.
Cel: opcional, a sombra do tronco desenhada em código sobre o chão, ligada à base do tronco e à de Ossaim.
Luz e efeitos: raios de luz em colunas; a sombra do tronco desliza de leve com o sol; poeira dourada; copas em seno; glints no pano.
Som: um silêncio firme e amplo, vento alto nas copas, o ranger lento de um tronco antigo; nota de baixo longa, respeitosa e acolhedora.
Continuidade: o Ossaim do P5, agora de pé junto a uma árvore; a clareira é a do Ep. 34 P4, ao lado; leva ao P7.
Corte: seco.
Regras: perna única como imagem de firmeza, só sugerida e com dignidade; sem caricatura, sem susto, sem deformar o corpo; sem rito; luminoso. Ok.

### P07, Foi a ele que olharam   [L10] · ~62,4 a 68,9 s (estimado)
Intenção: A lembrança: quando os orixás precisaram das folhas, todos olharam para Ossaim, e a cabaça ficou no alto.
Narração: L10 "Quando os orixás precisaram das folhas, foi a ele que olharam, como na Parte 18."
Imagem: NOVA B7_orixas_olham.png
Prompt da imagem: Grande clareira da mata em luz dourada e pérola de fim de tarde, plano geral vertical: no centro-esquerda, Ossaim de lado e em três quartos, de pé e firme, apoiado no cajado, o rosto sereno e atento; do outro lado da clareira, ao longe e à direita, em fila solta e em contraluz dourado, as silhuetas coloridas de uns seis orixás (branco de Obatalá com o adê e o opaxorô, amarelo-ouro, azul-escuro, azul-claro, vermelho e branco), todos pequenos, parados, com o rosto voltado para Ossaim, sem detalhe de rosto, sem armas à vista; no alto à esquerda, num galho grosso, a cabaça grande de duas bolhas, creme-dourada, balançando de leve; raios de luz, poeira dourada. Ossaim entre y 500 e 1200; orixás entre y 800 e 1100. Canto inferior direito: chão da clareira calmo. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; cabaça → P_cabaca.png; cenário ← `ep34/.../B6_orixas_clareira.png`. Sem rito, sem armas em punho, sem confronto.
Câmera (código): empurra devagar de Ossaim para os orixás e a cabaça: (0,35, 0,55, zoom 1,1) → (0,6, 0,5, zoom 1,25), ease in-out, 6,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: sweep de luz suave que passa pelas silhuetas coloridas; a cabaça balança em pêndulo lento; poeira dourada; copas em seno; glints no opaxorô.
Som: um silêncio de espera, um farfalhar de muitos pés parados, o ranger leve da corda da cabaça; música que desce a um acorde quente e longo.
Continuidade: é o reencontro do Ep. 34 (P6 e P7) visto do lado de Ossaim; a cabaça é a do Ep. 34; leva ao P8 (L11 já abre o plano final).
Corte: seco.
Regras: orixás só como silhuetas, sem armas em punho, sem confronto; sem rito; luminoso. Ok.

### P08, O guardião olha a mata   [L11, L12] · ~69,2 a 81,0 s (estimado)
Intenção: A assinatura de Origens: Ossaim sozinho, de costas, olhando a mata e o céu ao entardecer, o dono do segredo das folhas.
Narração: L11 "Assim ficou conhecido como o guardião da mata e o dono do segredo das folhas." L12 "A saga da criação continua na Parte 19."
Imagem: NOVA B8_ossaim_costas_entardecer.png
Prompt da imagem: Mata ao entardecer dourado e rosa, plano geral vertical: no centro-esquerda, Ossaim de costas e em três quartos, de pé numa pequena elevação de terra e folhas, apoiado com a mão direita no cajado alto de ferro escuro com o pequeno pássaro de ferro e as 7 pontas curvas no topo, a cabeça erguida, os ombros relaxados, o pano longo verde-mata e branco ao vento leve, olhando as copas das grandes árvores e o céu à frente, que se estende luminoso até o horizonte; pássaros pequenos cruzando o céu e dois pousados no cajado; folhas pequenas brilhando em pontinhos de luz verde e dourada pela mata inteira; céu rosa, dourado e azul-claro, uma linha de luz no horizonte. Cabeça entre y 450 e 800; horizonte em y 700. Canto inferior direito: capim e copas calmos. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; cenário ← B2_ossaim_mata.png. Sem rito, sem prece, sem receita, sem violência.
Câmera (código): sobe devagar pelas copas até o céu: (0,4, 0,6, zoom 1,4) → (0,5, 0,35, zoom 1,0), ease in-out, 11,8 s; depois cartela.
Cel: nenhum.
Luz e efeitos: folhas brilhando em pontinhos de luz em código (glints verdes e dourados piscando, 12 fps); pássaros cruzando em partículas; copas e pano em seno leve; sweep dourado do entardecer; fade suave para dourado na cartela.
Som: mata ao fim do dia: pássaros se recolhendo, vento nas copas, grilos começando; uma nota longa de paz; silêncio na cartela.
Continuidade: a mata dos P2 a P6; Ossaim é o guardião; a luz do fim leva à cartela e abre a Parte 19 (Ep. 36).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. O P7 do roteiro era um "flash curto" da cabaça e dos orixás; fiz uma imagem nova com Ossaim e os orixás em silhueta (em vez de reaproveitar o Ep. 34), para a lembrança ficar do lado do herói. A pausa longa de 1,4 s cai dentro do P8, entre L11 e L12 (a imagem final fica parada).
2. Perna única (L08 e L09 do roteiro): imagem de firmeza e de pertencimento, só sugerida pelo pano e pelo cajado, com a sombra de uma árvore de um tronco só ao lado; corpo inteiro e saudável. O roteiro marca "revisar com atenção no revisor cruzado": sugiro revisão com alguém do candomblé antes de postar.
3. A cartela final do roteiro (Ep. 35) diz "NA PARTE 19 / O VENTO QUE ESPALHOU AS FOLHAS", mas a série Origens usa "A SAGA DA CRIAÇÃO / CONTINUA NA PARTE n" (como no Ep. 25). Fiz a de Origens; trocar se o Vinicius preferir a do roteiro.

# Decupagem anime80 · Ep. 21, Origens: Oxalufã na prisão de Xangô, Parte 1

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep21/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". O tom é de dignidade e calma: a "cela escura" do roteiro vira cela de pedra clara com luz pérola e poeira dourada; o "céu pesado" vira céu de fim de tarde com nuvens carregadas de topos dourados; nada de correntes, tronco, humilhação ou castigo no corpo. Oxalufã nunca em pose de oração (mãos nos joelhos ou no cajado, olhar para a frente).

## 1. Ficha do episódio
- Série: Origens: Oxalufã, Parte 1. Título: "Oxalufã na prisão de Xangô". Duração estimada: ~73,6 s de fala + 7 s de cartela = ~80,6 s (alvo 1:10 a 1:30). 154 palavras, 12 falas.
- 8 planos, como no roteiro (P1 a P8 batem com os planos do roteiro; só o P8 muda de ângulo, ver nota 5.2).
- Continuidade: Origens ímpar, depois do Ep. 19 (Obá) e do Ep. 20 (Parte 11); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Oxalufã sentado de costas diante da janela da cela, olhando Oyó ao longe). Pareia com o Ep. 22 (Parte 12) e continua no Ep. 23 (Parte 2). O P1 é um adiantamento (gancho): mostra o velho já preso, por isso a mancha pequena de dendê já aparece na barra do pano; o P2 e o P3 mostram o pano ainda limpo, e a mancha nasce no P4 e fica até o fim do episódio. A Oyó dos P5, P6 e P8 é a de antes do fogo (`ep14/.../B1_oyo_ceu.png`): Origens conta outro tempo, e o palácio queimado do Ep. 20 não aparece aqui. Xangô não aparece em cena.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxalufã (todos os planos) | `episodios/ep21/anime80/arte/cenarios/C_oxalufa.png` | CRIAR FOLHA (ficha 4.15 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; descrição baseada em `PERSONAGENS.md` seção 17 e `REFERENCIAS_VISUAIS.md` "Oxalufã"). É o mesmo corpo e rosto do Obatalá (`ep01/.../C_obatala.png`, ficha 3.1, ligado como referência de rosto, adê e roupa) em versão velho: coluna curvada, ombros caídos, passo curto, apoiado com a mão direita no opaxorô de 3 níveis com sininhos e pomba (o mesmo do Obatalá); cabelo e barba brancos MAIS LONGOS que os do Obatalá (cabelo na altura da nuca, barba até o peito, sem repartir o cabelo e sem barba bipartida, para nunca lembrar o Jesus); rosto cansado e brando, linhas finas de Ifé na lateral do rosto; bata, saia plissada e manto, tudo marfim `#F3EEE3` (branco puro, sem azul), mais gastos e com remendos limpos, sem rasgos; 3 voltas de contas brancas; braceletes de prata; descalço. Adê (ficha 4.15 atualizada): o do Obatalá, um pouco mais baixo, base prateada de contas brancas leitosas, pequena pomba branca no topo e chorão de contas brancas e de cristal, fino, espaçado e translúcido, até a altura do nariz (olhos, expressão e barba legíveis). Sem halo, sem cruz, sem pintura de efun. Mancha de dendê (ocre-alaranjado `#C8651B`) só a partir do P4 (e no P1, adiantamento) |
| Cavalo de Xangô (P5) | `episodios/ep21/anime80/arte/cenarios/C_cavalo_xango.png` | CRIAR FOLHA (ficha em `PERSONAGENS.md` seção 36): cavalo pequeno e robusto de savana, pelagem castanha `#6B4A32`, crina curta e eriçada e cauda `#2A1E17`, patas escuras, cabresto de couro `#7A5230`, manta de pano simples com uma faixa vermelha `#C1272D` e branca `#F5F1EA` (o liga ao rei), corda frouxa no pescoço, sem sela, sem cavaleiro. NUNCA branco nem cinza, nunca com cavaleiro de armadura, lança ou dragão (imagem de São Jorge) |
| Guardas de Oyó (P5, P6) | `episodios/ep21/anime80/arte/cenarios/C_guarda_oyo.png` | CRIAR FOLHA (variante do povo de Oyó, ficha 4.14, adulto forte de uns 30 anos): túnica curta de algodão cru `#D8C7A3`, faixa ocre `#B88A4E` cruzada no peito, pano terra `#7A5A3A` na cintura, descalço, um bastão alto de madeira lisa (sem ponta de ferro, sem lâmina) segurado vertical ao lado, sem armadura, sem vermelho puro, sem azul-escuro. Variar rosto e porte entre os guardas |
| Povo de Oyó e viajantes (P3, P6) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): algodão cru, ocre, índigo desbotado; sem vermelho puro, sem azul-escuro. No P4 o homem do dendê é uma variação do homem do povo (sem rosto de vilão: ele esbarra e o vaso inclina, é um acidente de rua) |
Sem Xangô, Obatalá, Oyá ou Obá em cena (Xangô é só o dono do cavalo e da cidade). Olodumarê não aparece. O "aviso" do P2 é dito sem cena de rito e sem Ifá: o plano mostra só o velho calmo diante do caminho duro.

## 3. Lista de imagens
Novas (8), em `episodios/ep21/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_cela_luz.png | P1 (reaproveitada no Ep. 23 P2) |
| B2_oxalufa_partida.png | P2 |
| B3_estrada_ajuda.png | P3 |
| B4_mancha_dende.png | P4 |
| B5_cavalo_guardas.png | P5 |
| B6_portao_oyo.png | P6 |
| B7_cela_sentado.png | P7 |
| B8_cela_janela_oyo.png | P8 |
Reaproveitadas: nenhuma imagem pronta serve (Oxalufã, estrada, cavalo e cela são novos). Referências de cenário ligadas: `ep14/.../B1_oyo_ceu.png` (muralha e telhados de Oyó) no P5, P6 e P8; `ep12/.../B7_estrada_oyo.png` (a estrada que leva a Oyó) no P3. Folhas a gerar antes das cenas: `C_oxalufa.png`, `C_cavalo_xango.png`, `C_guarda_oyo.png`.

## 4. Cartelas
- Abertura: "ORIGENS · PARTE 1" (dourado, 50) + "OXALUFÃ NA" / "PRISÃO" / "DE XANGÔ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome (só do que a narração diz): "Oxalufã" e "Oyó" em L03; "opaxorô" em L05; "dendê" em L07. "Xangô" não aparece na narração deste episódio (só no título e na cartela final), então não ganha legenda de nome.
- Final: "NA PARTE 2" / "OXALUFÃ NA PRISÃO DE XANGÔ" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O velho de branco na cela   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: abrir com o gancho e a injustiça: um velho calmo, preso sem culpa, mas cercado de luz e de dignidade.
Narração: L01 "O orixá do pano branco foi preso sem ter feito nada." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_cela_luz.png
Prompt da imagem: Interior de uma cela de pedra e barro claros de Oyó, plano médio-geral levemente de cima, luz pérola e dourada. No centro-esquerda do chão de terra batida, Oxalufã sentado, de frente em três quartos, o corpo um pouco curvado, as mãos pousadas sobre os joelhos (nunca juntas em reza), o opaxorô de 3 níveis com sininhos e pomba deitado ao lado dele no chão; velho de pele marrom-escura, cabelo e barba brancos longos, adê de contas brancas com pomba e chorão fino e translúcido até o nariz (olhos legíveis), rosto cansado, sereno e brando, olhando para a frente; bata, saia plissada e manto marfim #F3EEE3, com uma pequena mancha ocre-alaranjada de azeite de dendê na barra do manto e no ombro; três voltas de contas brancas, braceletes de prata, descalço. Da janelinha alta e estreita na parede da esquerda cai um feixe de luz branca e dourada sobre ele, com poeira dourada flutuando no feixe. Paredes de pedra clara e porta de madeira grossa fechada ao fundo, sem correntes, sem grades pesadas, sem objetos de castigo; claro o bastante para ver tudo, sem escuridão fechada. Cabeça entre y 450 e 800. Canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png (e C_obatala.png para o rosto e o adê). Sem rezas, sem halo, sem cruz.
Câmera (código): empurra devagar em direção ao velho: (0,45, 0,6, zoom 1,0) → (0,42, 0,48, zoom 1,35), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; poeira dourada subindo no feixe (partículas lentas); o feixe respira (brilho de 5 % a 12 %, seno lento); glints nos braceletes e nas contas; sino do opaxorô só como brilho, sem movimento.
Som: silêncio de pedra, um sopro de vento pela janelinha, poeira; sino quando o título entra; nota longa e quente de mistério.
Continuidade: é um adiantamento (a cela do fim da história); a mancha pequena de dendê já está no pano. Volta no Ep. 23 P2.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem correntes nem castigo; sem pose de oração; luminoso. Ok.

### P02, Partida   [L03, L04] · ~13,8 a 27,2 s (estimado)
Intenção: o velho decide visitar o rei e recebe o aviso: o caminho será duro, e a calma é o conselho.
Narração: L03 "Numa das versões, Oxalufã, o Oxalá já velho, quis visitar o rei de Oyó." L04 "Antes de partir, recebeu um aviso: o caminho seria duro, e ele devia manter a calma."
Imagem: NOVA B2_oxalufa_partida.png
Prompt da imagem: Manhã clara diante de uma casa simples de barro claro de palha alta, com uma única árvore de copa larga ao lado. No centro-esquerda, na porta de casa, Oxalufã de pé, de perfil e três quartos, curvado e firme, ajeitando o manto marfim sobre o ombro com a mão esquerda e segurando o opaxorô com a direita, a ponta apoiada no chão de terra; pano limpo, sem nenhuma mancha; olhar sereno e atento, olhando para a direita ao longe, onde uma estrada de terra clara sobe por colinas de pedra e capim, longa e áspera, até sumir no horizonte (o caminho duro). Luz dourada rasante de manhã, nuvens leves com topos dourados. Rosto entre y 450 e 800. Canto inferior direito: chão da estrada calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png. Sem rito, sem pessoa dando aviso em cena, sem oferenda, sem objeto de culto.
Câmera (código): lateral, acompanha o ajuste do manto e depois abre para a estrada: (0,3, 0,5, zoom 1,25) → (0,6, 0,5, zoom 1,05), ease in-out, 13,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: manto e barba ao vento leve (seno suave, 12 fps); poeira dourada; sweep de luz da manhã sobre a estrada na L04; glints nas contas e no opaxorô; legendas douradas "Oxalufã" e "Oyó" na L03.
Som: vento suave, galo ao longe, passo curto no chão; sino fino do opaxorô quando ele o apoia; música calorosa e sóbria.
Continuidade: pano ainda limpo; a estrada que sobe é a que aparece no P3.
Corte: seco.
Regras: o "aviso" é só uma frase e o olhar para o caminho, sem rito e sem Ifá. Ok.

### P03, A estrada e a ajuda   [L05, L06] · ~27,6 a 36,6 s (estimado)
Intenção: a bondade em movimento: ele vai a pé, e ainda assim ajuda quem encontra.
Narração: L05 "Vestiu o pano branco, pegou o opaxorô e seguiu a pé." L06 "No caminho, alguém lhe pediu ajuda, e ele ajudou."
Imagem: NOVA B3_estrada_ajuda.png
Prompt da imagem: Estrada de terra longa ao pôr do sol dourado e rosa, plano médio-geral com a estrada subindo em S até o horizonte (capim claro dos dois lados, árvores esparsas). No centro-esquerda, Oxalufã de lado em três quartos, curvado, o opaxorô na mão direita, a mão esquerda segurando a ponta de um feixe grande de lenha seca que um jovem viajante do povo (algodão cru, ocre e índigo desbotado, pele marrom-escura, descalço) carrega curvado sob o peso; o velho ajuda a erguer o feixe, os dois sorrindo de leve; pano branco ainda limpo, manto ao vento. Rostos entre y 450 e 800. Canto inferior direito: estrada e capim calmos. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; viajante → C_povo_oyo_homem.png; cenário ← ep12/.../B7_estrada_oyo.png. Sem pote, sem cabaça de água, sem oferenda; nada de enquadrar rito.
Câmera (código): acompanha, da esquerda para a direita, parando no gesto da ajuda: (0,3, 0,55, zoom 1,05) → (0,55, 0,5, zoom 1,3), ease in-out, 9,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira da estrada; capim ondulando e manto em seno leve; sweep dourado de pôr do sol; partículas douradas; glints no opaxorô.
Som: passos na terra, vento no capim, sino do opaxorô a cada passo, voz de agradecimento sem palavras.
Continuidade: continua a estrada do P2; a luz do fim da tarde se mantém até o P4 e o P5.
Corte: seco.
Regras: ajuda comum, sem rito; luminoso. Ok.

### P04, A mancha de dendê   [L07] · ~37,0 a 42,6 s (estimado)
Intenção: o gesto-chave da calma: o pano branco suja, e o rosto do velho não se altera.
Narração: L07 "Mais adiante, um homem derramou dendê no pano branco. O velho não reclamou."
Imagem: NOVA B4_mancha_dende.png
Prompt da imagem: Plano fechado, de baixo, na altura do peito, ao pôr do sol: o manto e a bata marfim de Oxalufã ocupam o centro-esquerda do quadro, com uma grande mancha ocre-alaranjada de azeite de dendê espalhada pelo ombro e pelo peito, com gotas escorrendo; a mão esquerda do velho aberta, relaxada, ao lado. Acima da mancha, no terço de cima, o rosto de Oxalufã de frente em três quartos, sereno, sobrancelhas calmas, um leve sorriso brando, sem raiva, olhando para a frente (rosto entre y 400 e 700). Bem ao lado, esquerda e desfocado, um homem do povo (algodão cru e ocre) com um vaso de barro inclinado, de olhos arregalados pelo susto do esbarrão, mas sem malícia: é um acidente de rua. Fundo desfocado de estrada e muros claros de aldeia em luz dourada. Canto inferior direito: chão e capim calmos. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; homem → C_povo_oyo_homem.png. Sem violência, sem humilhação, sem sangue (a mancha é azeite alaranjado, nunca vermelho-sangue).
Câmera (código): empurra devagar sobre a mancha e sobe até o rosto: (0,35, 0,62, zoom 1,0) → (0,38, 0,4, zoom 1,35), ease in-out, 5,6 s; sem tremida.
Cel: opcional, uma mancha alaranjada (disco translúcido com bordas moles) que cresce de 40 % a 100 % do tamanho em 2 s sobre a mancha pequena já desenhada, a 12 fps; dispensável se a imagem já entregar bem a mancha.
Luz e efeitos: legenda dourada "dendê" na L07; brilho úmido na mancha (glint); poeira dourada; respiração lenta do peito (zoom de 0,5 %).
Som: um "plof" suave de líquido sobre pano, um respiro curto de susto do homem, depois silêncio; sino do opaxorô muito leve; nota de mistério que desce.
Continuidade: a mancha nasce aqui e fica nos planos seguintes (ombro, peito e barra do manto).
Corte: seco.
Regras: nunca vermelho de sangue; sem agressão; luminoso. Ok.

### P05, O cavalo do rei   [L08, L09] · ~43,0 a 55,1 s (estimado)
Intenção: a boa ação vira mal-entendido: o velho puxa o cavalo, os guardas veem um ladrão.
Narração: L08 "Perto de Oyó, viu o cavalo do rei, solto, e quis levá-lo de volta." L09 "Os guardas viram um velho puxando o cavalo do rei e gritaram: ladrão!"
Imagem: NOVA B5_cavalo_guardas.png
Prompt da imagem: Perto dos muros claros de Oyó ao fim da tarde dourada: o muro alto de barro claro e as torres de telhado de palha ocupam o fundo à direita, bem pequenos. No centro-esquerda, em primeiro plano, Oxalufã de lado em três quartos, curvado, o opaxorô apoiado na dobra do braço direito (ou a ponta encostada no chão), a mão esquerda estendida segurando a corda frouxa de um cavalo castanho pequeno e robusto de savana (cabresto de couro, manta simples com uma faixa vermelha e branca, sem sela) que está de pé, calmo, deixando-se levar, a cabeça baixa junto ao ombro do velho; manto marfim com a mancha de dendê no ombro. Ao fundo à direita, três guardas de Oyó (túnica de algodão cru, faixa ocre no peito, bastões altos de madeira lisa na mão, sem armadura, sem ponta de ferro, sem lança) correndo e apontando para o velho com um braço, bocas abertas gritando, expressão de susto e acusação (nunca ódio), a uns 15 metros. Rostos do velho e do cavalo entre y 450 e 850. Canto inferior direito: capim e terra calmos. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; cavalo → C_cavalo_xango.png; guardas → C_guarda_oyo.png; cenário ← ep14/.../B1_oyo_ceu.png. Sem cavaleiro, sem lança, sem armadura, sem cavalo branco ou cinza, sem pânico nem violência.
Câmera (código): em L08 fica no velho e no cavalo: (0,3, 0,55, zoom 1,25) → (0,32, 0,5, zoom 1,15); em L09 desliza para os guardas, à direita: → (0,65, 0,5, zoom 1,05), ease in-out, 12,1 s; sem tremida (a emoção é a corrida dos guardas, em código: três cels simples de guarda entram pela direita, passo a 12 fps, só a cabeça e o braço apontando).
Cel: guardas (três cópias da folha, variações de tamanho) entrando pela direita a 8 px por quadro, y do pé ≈ 1300, altura 280 a 340 px, só na L09; opcional (a imagem já mostra os guardas).
Luz e efeitos: poeira de pés dos guardas (partículas rasteiras); crina e manto em seno leve; sweep dourado nos muros; recuo curto do cavalo (2 % de deslocamento) quando os gritos começam, sem pânico; legenda dourada nenhuma.
Som: cavalo respirando, passo calmo de cascos, depois gritos curtos de "ladrão!" ao longe, correria de pés na terra; nota de tensão leve.
Continuidade: manto com mancha; o muro é a Oyó do Ep. 14; o cavalo só aparece neste plano e no Ep. 23 se preciso.
Corte: seco.
Regras: cavalo castanho, sem cavaleiro (nada de São Jorge); guardas sem lança nem golpe; luminoso. Ok.

### P06, O portão de Oyó   [L10] · ~55,4 a 60,2 s (estimado)
Intenção: a injustiça calada: ninguém escuta, e o velho segue de cabeça erguida.
Narração: L10 "Ninguém quis ouvi-lo. Calado, ele foi levado pelo portão da cidade."
Imagem: NOVA B6_portao_oyo.png
Prompt da imagem: Plano frontal do grande portão de madeira entalhada de Oyó entre duas torres de barro claro, ao fim da tarde dourada, com o muro alto abrindo-se para as casas de telhado de palha e, ao fundo, o palácio de telhado alto. No centro do portão aberto, de frente, Oxalufã caminhando calmo e curvado, com o opaxorô na mão direita, cabeça levemente erguida, boca fechada, olhar sereno; um guarda de cada lado, um passo atrás dele, bastões de madeira verticais ao lado do corpo, sem tocá-lo, sem corda e sem empurrão, caminhando com ele; atrás, na rua, alguns moradores do povo olham curiosos de longe, sem hostilidade. Manto marfim com a mancha de dendê. Rosto de Oxalufã entre y 500 e 850. Canto inferior direito: chão da rua calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; guardas → C_guarda_oyo.png; povo → C_povo_oyo_*.png; cenário ← ep14/.../B1_oyo_ceu.png. Sem correntes, sem corda, sem violência, sem humilhação.
Câmera (código): recua devagar do velho e abre para a muralha: (0,45, 0,55, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease out, 4,8 s; tremida leve de 2 px contínua só nos últimos 0,6 s (o portão batendo); fusão rápida para o P7.
Cel: opcional, duas folhas do portão (cel de madeira) que fecham de 20 % a 100 % nos últimos 1,5 s, deslizando de fora para dentro do quadro a partir das bordas, para o "portão se fecha" do roteiro.
Luz e efeitos: poeira no portão; sweep dourado na madeira; glints nas contas e no opaxorô.
Som: passos de três pessoas, sino do opaxorô a cada passo, silêncio de multidão, e um baque grave e abafado do portão ao fim.
Continuidade: manto manchado; o portão leva à cela do P7; a Oyó é a do Ep. 14.
Corte: fusão curta (0,4 s) para a cela.
Regras: sem violência e sem humilhação; luminoso. Ok.

### P07, A espera   [L11] · ~60,6 a 65,3 s (estimado)
Intenção: a força do velho é a calma: ele senta e espera, sem raiva.
Narração: L11 "Na cela escura, o velho de branco sentou-se, pois sabia esperar."
Imagem: NOVA B7_cela_sentado.png
Prompt da imagem: Interior da cela de pedra e barro claros de Oyó, plano médio frontal, luz pérola e dourada, porta de madeira grossa fechada à esquerda. No centro-esquerda do chão de terra batida, Oxalufã sentado de frente, a coluna ereta e curvada de velho, as mãos descansando sobre os joelhos, o opaxorô encostado na parede ao lado dele, olhar tranquilo para a frente, boca em um quase sorriso, respiração calma (nunca olhos fechados em reza, nunca mãos unidas); manto marfim com a mancha de dendê já seca no ombro e na barra; poeira dourada flutuando num feixe de luz branca vindo de cima, à esquerda. Rosto entre y 450 e 800. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; cenário ← B1_cela_luz.png. Sem correntes, sem castigo, sem pose de oração, sem escuridão fechada.
Câmera (código): aproxima do rosto devagar: (0,42, 0,6, zoom 1,0) → (0,42, 0,45, zoom 1,3), ease in-out, 4,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada subindo no feixe; respiração lenta (zoom de 0,7 %, seno de 4 s); glints leves; feixe com brilho suave pulsando.
Som: silêncio de cela, a respiração calma e lenta dele, um pingo distante; nota longa e acolhedora.
Continuidade: a cela e a luz do P1; o manto manchado do P4 em diante.
Corte: seco (a pausa longa vem antes de L12).
Regras: espera, não reza; sem castigo; luminoso. Ok.

### P08, A cidade que ainda não sabe   [L12] · ~67,1 a 73,6 s (estimado)
Intenção: o gancho e a assinatura de Origens: o herói sozinho olhando o horizonte, e uma luz branca e quieta que a cidade ainda não entende.
Narração: L12 "Só que ninguém em Oyó sabia quem ele era. E a cidade logo sentiria isso."
Imagem: NOVA B8_cela_janela_oyo.png
Prompt da imagem: Visto de dentro da cela, por trás, plano médio-geral vertical: no centro-esquerda, Oxalufã sentado de costas e em três quartos num banco baixo de pedra, junto a uma abertura estreita e larga o bastante para a cabeça na parede de pedra à frente, curvado, o opaxorô encostado ao lado, olhando para fora; manto marfim com a mancha de dendê, barba e cabelo brancos longos, adê de contas brancas com pomba e chorão fino e translúcido até o nariz (olhos legíveis) (visto de trás), e uma luz branca suave e baixa que vem do próprio velho e da janela, sem halo, sem raios de santo. Pela abertura vê-se, ao longe, Oyó ao entardecer: a muralha de barro claro, os telhados de palha, o palácio de telhado alto, sob um céu de nuvens de trovão carregadas, mas com topos dourados e vãos rosa e dourado, claro e vivo, um brilho branco fraco no ponto da janela. Cabeça entre y 450 e 800; a janela e a cidade entre y 300 e 900. Canto inferior direito: chão de pedra calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; cenário ← ep14/.../B1_oyo_ceu.png e B7_cela_sentado.png. Sem halo, sem rezas, sem escuridão fechada.
Câmera (código): do velho para a cidade: (0,42, 0,6, zoom 1,0) → (0,5, 0,3, zoom 1,45), ease in-out, 6,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: brilho branco suave pulsando na janela; poeira dourada; nuvens se movendo bem devagar no céu de fora (deslocamento em código); fade suave para dourado na cartela.
Som: vento fino pela janela, trovão muito distante e baixo, um sino do opaxorô quase inaudível; nota de suspense que se abre; silêncio na cartela.
Continuidade: o mesmo velho, o mesmo manto manchado; a janela mostra a Oyó do P6; abre a Parte 2 (Ep. 23, em que a chuva some e a cidade sente).
Corte: fade para a cartela final.
Regras: sem halo; olhando o horizonte, não rezando; luminoso. Ok.

## 5. Notas para o Vinicius
1. "Cela escura" e "céu pesado" do roteiro viraram luz pérola, poeira dourada e céu de fim de tarde com topos dourados, para cumprir a regra de visual luminoso.
2. O P8 do roteiro é um plano geral de Oyó com a janelinha brilhando por fora; aqui virou o velho de costas, visto de dentro, olhando Oyó pela janela: cumpre a assinatura de Origens (herói sozinho olhando o horizonte) e mantém o brilho branco. Se preferir o plano de fora, dá para gerar uma versão extra (a cidade e uma janelinha acesa) sem mexer no resto.
3. A parte de Oxalufã e do cavalo: o roteiro de personagens manda "evitar qualquer imagem de São Jorge": por isso o cavalo é castanho, sem cavaleiro, e os guardas têm bastões de madeira, sem lança nem armadura.
4. Duas coisas pedem folha antes das cenas: `C_oxalufa.png` (variante do Obatalá) e `C_cavalo_xango.png`; os guardas são uma variante do povo de Oyó e dependem da folha do Ep. 14.

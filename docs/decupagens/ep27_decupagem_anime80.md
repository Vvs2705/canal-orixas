# Decupagem anime80 · Ep. 27, Origens: Oxum, a senhora do rio

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep27/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de fundação, sem violência e sem rito: o rio é azul-petróleo claro com reflexos de ouro e mel, a correnteza "lambe" a margem em ondinhas (nunca enchente); o povo de Larô não se ajoelha nem faz oferenda diante do rio: ele para, olha, entende e segue o brilho; nenhum banho, flor ou arranjo na água. Oxum é a orixá-rio: aparece como mulher luminosa, de pé na margem, e como brilho dourado na água. Os "orixás em roda" do P7 são só silhuetas coloridas muito distantes.

## 1. Ficha do episódio
- Série: Origens: Oxum. Título: "Oxum, a senhora do rio". Duração estimada: ~78,3 s de fala + 7 s de cartela = ~85,3 s (alvo 1:10 a 1:30). 164 palavras, 13 falas.
- 7 planos, como no roteiro.
- Continuidade: Origens ímpar, depois do Ep. 25 (Origens: Iemanjá) e do Ep. 26 (Parte 14, Oxum e o mel que traz Ogum de volta); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Oxum de costas na margem, olhando o céu onde os orixás se reúnem sem ela). É a mesma Oxum do Ep. 26 e do Ep. 19 (mesma folha `C_oxum.png`); aqui, sem o pote de mel. Pareia com o Ep. 28 (Parte 15, Oxum e a reunião dos orixás): o gancho (L13) é a reunião em que ela ficará de fora, e a cartela final fala da Parte 15. Obatalá não aparece. O rio de Oxum não tem relação com o "rio Ogum" do Ep. 25.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxum (P2, P7; só como brilho de luz no P4 e no P6) | `episodios/ep19/anime80/arte/cenarios/C_oxum.png` | CRIAR FOLHA no Ep. 19 (ficha 4.13): mulher jovem de uns 24 anos, esbelta, pele marrom-escura quente com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia ampla amarelo-ouro `#E8B422`, top creme `#FFF1B8`, faixa amarela na cintura, contas amarelas e douradas, pulseiras finas de latão nos dois punhos, descalça, abebé na mão DIREITA, à altura do peito, como na ficha (nunca erguido acima da cabeça como em rito); mão esquerda aberta e solta. Nunca manto azul, nunca vilã nem caricata |
| Larô (P3 à frente, P4 pequeno, P5) | `episodios/ep27/anime80/arte/cenarios/C_laro.png` | CRIAR FOLHA (ficha 4.17 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seção 34 e `REFERENCIAS_VISUAIS.md` "Larô"): homem maduro de uns 45 anos, ombros firmes, corpo de quem caminha longe, pele marrom-escura, cabeça raspada, barba curta e grisalha rente ao queixo, olhar atento e paciente de quem escuta o lugar antes de decidir; pano de algodão cru `#D8C7A3` na cintura até o joelho, faixa verde-folha `#4F7F3A` atravessada no peito, trouxa de viagem nas costas, cajado liso de caminhante (sem discos, sem pássaro, nada do opaxorô), descalço, com poeira de estrada nas pernas. Sem amarelo-ouro (é da Oxum), sem vermelho (é do Xangô), sem branco nem barba comprida (para nunca lembrar o Obatalá), sem cocar, sem coroa, sem pintura de guerra. Líder que ouve, não guerreiro |
| Viajantes e povo de Larô (P3, P4, P5, P6 pequenos) | variações de `C_laro.png` e de `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | sem folha própria (ficha 34 manda reusar o modelo): 6 a 10 pessoas de idades e portes diferentes, homens e mulheres, algodão cru, terra `#7A5A3A` e toques de verde-folha, trouxas e cestos de viagem, descalços; sem armas, sem cocar, sem vermelho puro, sem amarelo-ouro; variar rosto e pano a cada plano |
| Orixás em roda ao longe (P7, silhuetas pequenas e distantes) | sem folha, sem modelo | SILHUETA: 5 figuras minúsculas, só cor chapada e contorno em contraluz dourado, sem rosto e sem arma, sentadas ou de pé em roda com um espaço vazio na roda: branco `#F8F6EF` (Oxalá), azul-escuro `#1F3A68`, vermelho `#C1272D` e branco, turquesa `#1E9AA0` e verde e branco `#5A9A3C` (Ossaim) (cores da bíblia) |
Sem Obatalá, Ogum ou Iemanjá em cena. Olodumarê não aparece. Casas, rio, mata e cidade são cenário.

## 3. Lista de imagens
Novas (7), em `episodios/ep27/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_rio_amanhecer.png | P1 |
| B2_oxum_pedra.png | P2 |
| B3_viajantes_laro.png | P3 |
| B4_margem_caminho.png | P4 |
| B5_casas_nascem.png | P5 |
| B6_cidade_rio.png | P6 |
| B7_oxum_horizonte.png | P7 |
Reaproveitadas: nenhuma imagem pronta serve (Oxogbô, o rio de Oxum e os viajantes são novos). Referência de cenário ligada: `ep24/.../B6_rios_vida.png` e `ep25/.../B7_rio_largo.png` (rio azul-claro e prata, margens de capim) em P1 e P6; `ep19/.../B7_rios_encontro.png` (o rio amarelo-ouro de Oxum) em P1 e P2, se existir. Folhas a gerar antes das cenas: `C_oxum.png` (Ep. 19) e `C_laro.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OXUM, A SENHORA" / "DO RIO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxum" e "Oxogbô" em L03, "Larô" em L06, "Oxogbô" em L10.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 15" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, O rio que também é orixá   [L01, L02] · ~0,0 a 10,8 s (estimado)
Intenção: abrir com a imagem do próprio rio, brilhando, antes de dizer que ele tem nome e vontade.
Narração: L01 "Existe um rio que é também uma orixá." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_rio_amanhecer.png
Prompt da imagem: Rio largo e calmo ao amanhecer dourado, vista baixa rente à água, plano geral vertical: a água azul-petróleo clara e luminosa, cheia de reflexos de ouro e de mel, corre do primeiro plano até uma curva ao fundo entre margens de capim claro e pedras lisas, com mata verde-vivo dos dois lados e a neblina fina e dourada do amanhecer subindo da água; o céu de rosa, dourado e azul pálido, o sol nascendo atrás da mata e fazendo uma estrada de luz de ouro na água; algumas folhas e pétalas de luz flutuando sobre a corrente. Sem pessoas, sem barcos. Rio entre y 600 e 1500. Canto inferior direito: água calma. [ESTILO]. Sem personagens. Sem escuridão. Referência de cenário ligada: ep25/.../B7_rio_largo.png (o mesmo estilo de rio).
Câmera (código): avança baixa sobre a água em direção à margem do fundo: (0,45, 0,75, zoom 1,05) → (0,5, 0,45, zoom 1,4), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; faixas de brilho de ouro correndo pela água (sweep em S); neblina dourada em seno leve; partículas de luz douradas subindo; glints no rio, mais fortes no centro; glow do sol nascendo.
Som: rio correndo calmo, pássaros do amanhecer, uma gota que cai; sino quando o título entra; nota acolhedora, quase uma voz de mulher sem palavras (apenas timbre, sem canto).
Continuidade: é o rio de Oxum que o P2 mostra como mulher e o P4 como caminho brilhante.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem pessoas, sem oferenda; luminoso. Ok.

### P02, Bela como o ouro, doce como o mel   [L03, L04] · ~12,5 a 23,8 s (estimado)
Intenção: apresentar Oxum como a própria luz do rio: graciosa, calma, de brilho dourado.
Narração: L03 "Na tradição de Oxogbô, ela é Oxum, a senhora das águas doces." L04 "Dizem que ela é bela como o ouro e doce como o mel."
Imagem: NOVA B2_oxum_pedra.png
Prompt da imagem: Margem de um rio de águas azul-petróleo claras e douradas ao nascer do sol, plano médio-geral vertical visto de baixo e de lado: no centro-esquerda, Oxum de pé e de corpo inteiro numa pedra grande e lisa à beira da água, em três quartos, o rosto erguido e calmo, o sorriso suave e o olhar quente e brilhante voltados para o rio; mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia ampla e fluida amarelo-ouro #E8B422 caindo em dobras até as pedras, top creme #FFF1B8, faixa amarela na cintura, fios de contas amarelas e douradas, pilha de pulseiras finas de latão, descalça; o abebé de latão dourado na mão direita, à altura do peito, e a mão esquerda aberta e solta; na água diante dela, o reflexo dourado dela e uma faixa de brilho de ouro e mel que sobe até a saia; a luz do sol atrás faz um recorte dourado em todo o contorno do corpo. Margem de capim e pedras claras; mata verde ao fundo. Rosto entre y 420 e 740. Canto inferior direito: água e pedras calmas. [ESTILO]. Referências ligadas: Oxum → C_oxum.png. Sem manto azul, sem coroa europeia, sem banho, sem flores na água, sem oferenda, sem dança.
Câmera (código): sobe devagar até o rosto: em L03 começa nos pés e no reflexo: (0,45, 0,72, zoom 1,1); em L04 sobe para o rosto: → (0,42, 0,38, zoom 1,5), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Oxum" e "Oxogbô" em L03; brilho de ouro e mel (partículas douradas) subindo da água em volta dela e se juntando na saia; glints nas pulseiras e nas contas; saia e franja em seno leve; o reflexo na água ondula de leve; glow dourado pulsando devagar atrás dela.
Som: água corrente e calma, um tilintar fino de pulseiras; nota doce e clara que sobe; o som de mel escorrendo em "doce como o mel" (borbulhar baixo e suave).
Continuidade: o mesmo rio do P1, agora com ela; é a Oxum do Ep. 26, sem o pote; liga com os viajantes do P3.
Corte: seco.
Regras: sem banho, sem rito, sem dança; abebé à altura do peito, nunca erguido em rito; luminoso. Ok.

### P03, Os viajantes e Larô   [L05, L06] · ~24,1 a 34,9 s (estimado)
Intenção: gente comum procurando casa: um grupo grande a pé, e à frente deles, Larô.
Narração: L05 "Um dia, um grupo de viajantes procurava um lugar para viver." L06 "O chefe deles se chamava Larô, e todos pararam à margem do rio."
Imagem: NOVA B3_viajantes_laro.png
Prompt da imagem: Uma trilha de terra clara que sai de uma mata verde e chega à margem de um rio azul-petróleo claro e dourado, fim de manhã de luz clara e dourada, plano geral vertical visto de lado e um pouco de cima: uma fila de uns oito viajantes de idades e portes diferentes, homens e mulheres, de algodão cru, terra e toques de verde-folha, com trouxas nas costas e cestos, descalços, vem andando pela trilha da esquerda para a direita, pequenos; à frente deles e já parado na margem de capim, Larô, de pé em três quartos e à frente do grupo, homem maduro de uns 45 anos, cabeça raspada, barba curta grisalha, pano de algodão cru na cintura, faixa verde-folha cruzada no peito, trouxa nas costas e um cajado liso de caminhante, olhando a correnteza com atenção e paciência; os outros param atrás dele e olham o rio. Larô entre y 450 e 1100 e x abaixo de 560; fila entre y 700 e 1150. Canto inferior direito: capim e água calmos. [ESTILO]. Referências ligadas: Larô → C_laro.png; viajantes → variações de C_laro.png. Sem armas, sem cocar, sem coroa, sem ajoelhar, sem oferenda, sem rito.
Câmera (código): travelling lateral acompanhando a fila: em L05 acompanha os viajantes da esquerda: (0,25, 0,55, zoom 1,25) → (0,5, 0,55, zoom 1,2); em L06 para em Larô e empurra: → (0,32, 0,48, zoom 1,4), ease in-out, 10,8 s; sem tremida.
Cel: opcional, a fila de viajantes (cels pequenos, de lado) andando a 12 fps, pé em y ≈ 1100, entrando em L05 e parando em L06.
Luz e efeitos: legenda dourada "Larô" em L06; poeira baixa levantando nos pés; folhas em seno leve; glints no rio; sweep de luz de manhã; pássaros pequenos cruzando.
Som: passos de muitas pessoas na terra, trouxas e cestos balançando, vozes baixas e cansadas de viagem, o rio crescendo na margem; no "pararam", os passos cessam e fica só o rio; música de caminhada que desacelera.
Continuidade: o mesmo rio do P1 e do P2; Larô é o centro do P4 e do P5.
Corte: seco.
Regras: sem armas, sem ajoelhar, sem oferenda; Larô diferente do Obatalá; luminoso. Ok.

### P04, O rio mostra o lugar certo   [L07, L08] · ~35,2 a 47,8 s (estimado)
Intenção: o momento-chave do enredo: o rio, em brilho, indica aos viajantes onde construir.
Narração: L07 "A terra era boa, mas a margem ficava perto demais da correnteza." L08 "Dizem que o próprio rio lhes mostrou o lugar certo, um pouco mais longe da água."
Imagem: NOVA B4_margem_caminho.png
Prompt da imagem: Margem baixa de um rio ao meio da manhã dourada, plano geral vertical visto de um pouco acima: no primeiro plano, a água azul-petróleo clara lambendo a terra e o capim da margem em ondinhas pequenas e espuma branca, fazendo a terra baixa brilhar molhada; do rio sai uma faixa luminosa e estreita de ouro e mel, que corre pelo capim, desvia para dentro da mata e sobe uma colina de terra mais alta e seca até uma clareira iluminada de dourado no alto (o lugar certo); à esquerda, pequena, a figura de Larô de pé na margem com o cajado, de costas e em três quartos, olhando o brilho; ao fundo e atrás dele, os viajantes pequenos parados, olhando também. Capim claro, árvores jovens, pedras. Colina e clareira entre y 450 e 850; faixa de brilho entre y 650 e 1300. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: Larô → C_laro.png (de costas, pequeno). Sem enchente, sem violência, sem escuridão, sem ajoelhar.
Câmera (código): em L07 olha a margem de perto: (0,35, 0,8, zoom 1,3); em L08 segue o brilho do rio para a mata e a colina: → (0,6, 0,45, zoom 1,1), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o brilho dourado corre pela margem em código (máscara de revelação do rio para a clareira, em 5 s, a 12 fps), com partículas douradas seguindo a faixa; ondinhas lambendo a margem (sweep de brilho de prata e ouro); glow dourado na clareira, crescendo devagar; capim em seno leve.
Som: água batendo suave na margem, um som de "chamado" quase musical, claro e baixo, que acompanha o brilho (sem voz e sem canto); passos dos viajantes mudando de direção; música que se abre.
Continuidade: Larô e o povo do P3, na mesma margem; o lugar alto e seco do fundo é onde o P5 mostra as casas.
Corte: seco.
Regras: sem rito; o rio só "mostra" com luz; luminoso. Ok.

### P05, As primeiras casas   [L09, L10] · ~48,1 a 58,0 s (estimado)
Intenção: a cidade nasce: casas de barro, mãos trabalhando, o povo em casa.
Narração: L09 "Larô e seu povo entenderam, e ergueram ali as primeiras casas." L10 "Assim nasceu a cidade de Oxogbô, a poucos passos do rio."
Imagem: NOVA B5_casas_nascem.png
Prompt da imagem: Uma colina de terra seca e alta, a poucos passos de um rio azul-petróleo claro e dourado que brilha ao fundo, ao fim da manhã em luz clara: em primeiro plano e plano médio, as primeiras casas redondas de barro claro com telhado de palha dourada, umas prontas e outras com a parede ainda pela metade, gente do povo (algodão cru, terra e verde-folha) carregando barro, palha e troncos, uma mulher ajeitando o telhado, crianças correndo, um homem alisando a parede com as mãos; no centro-esquerda, Larô de pé numa pedra, de três quartos, um braço erguido apontando para o lugar alto e seco, o outro com o cajado, olhando para o povo com um sorriso calmo; algumas árvores de sombra deixadas no lugar; atrás, a mata verde e o rio. Larô entre y 450 e 900. Canto inferior direito: terra e capim calmos. [ESTILO]. Referências ligadas: Larô → C_laro.png; povo → variações de C_laro.png. Sem armas, sem coroa, sem oferenda, sem cerimônia.
Câmera (código): recua e abre, como um time-lapse: (0,35, 0,55, zoom 1,35) → (0,5, 0,5, zoom 1,0), ease in-out, 9,9 s; sem tremida.
Cel: opcional, 2 ou 3 cels do povo (carregando barro, subindo ao telhado) a 12 fps, pés em y 1000 a 1150.
Luz e efeitos: time-lapse em código: as casas "crescem" por máscara de revelação da base para o telhado em 5 s, uma depois da outra; legenda dourada "Oxogbô" em L10; poeira de obra dourada; fumaça fina de cozinha subindo das casas prontas; glints no rio ao fundo; sweep de luz de meio-dia.
Som: vozes de trabalho, barro sendo batido, riso de criança, galinhas e cabras ao longe, o rio ao fundo; música que cresce e se enche de gente.
Continuidade: a clareira alta do P4, agora com casas; o rio brilhante ao fundo é o mesmo; leva à cidade pronta do P6.
Corte: seco.
Regras: sem oferenda e sem cerimônia de fundação; só trabalho e vida; luminoso. Ok.

### P06, A cidade que cuida do rio   [L11, L12] · ~58,4 a 70,9 s (estimado)
Intenção: o pacto de cuidado entre cidade e rio, e a mata guardada com carinho até hoje.
Narração: L11 "Desde então, dizem os iorubás, Oxum cuida da cidade, e a cidade cuida do rio." L12 "Até hoje, a mata que fica junto da água é guardada com carinho."
Imagem: NOVA B6_cidade_rio.png
Prompt da imagem: Vista aérea inclinada, de cima e de lado, ao fim de tarde dourado e rosa: uma cidade de casas redondas e retangulares de barro claro e telhado de palha, com ruas de terra e praças com árvores grandes, a poucos passos de um rio largo, azul-petróleo claro e dourado, que a envolve em curva; entre a cidade e a água, uma faixa larga de mata verde-vivo preservada, com árvores altas e capim, onde pequenas pessoas caminham devagar por uma trilha (algodão cru, terra e verde-folha), e crianças e uma mulher idosa cuidam do lugar, tirando uma folha seca do caminho e regando uma muda com uma cuia (gestos de cuidado, sem rito); sobre o rio, um brilho dourado macio, como uma luz que abraça a cidade. Cidade entre y 500 e 1000, rio entre y 800 e 1400. Canto inferior direito: mata e rio calmos. [ESTILO]. Sem personagens em close, sem oferenda, sem cerimônia, sem flores na água. Referência de cenário ligada: B5_casas_nascem.png (a mesma colina e o mesmo rio).
Câmera (código): aérea que desliza sobre a água, da cidade para a mata e de volta: em L11 (0,45, 0,55, zoom 1,1) → (0,55, 0,7, zoom 1,2); em L12 sobe e volta para a cidade → (0,45, 0,45, zoom 1,05), ease in-out, 12,5 s; sem tremida.
Cel: opcional, pássaros e borboletas cruzando a mata (cels pequenos a 12 fps).
Luz e efeitos: o brilho dourado sobre o rio que "respira" (glow pulsando devagar), fumaça de casas, folhas em seno leve, sweep dourado, partículas verdes e douradas junto à mata.
Som: rio correndo calmo, vozes de cidade ao longe, crianças brincando, pássaros na mata; música quente e cheia.
Continuidade: a cidade do P5 pronta e crescida; o brilho dourado liga com o rio do P1 e com a luz de Oxum do P2; leva a Oxum sozinha no P7.
Corte: seco (a pausa longa vem antes de L13).
Regras: cuidado da mata mostrado como trabalho comum, não como rito; luminoso. Ok.

### P07, A que ficou de fora   [L13] · ~72,7 a 78,3 s (estimado)
Intenção: a assinatura de Origens: a heroína sozinha, olhando o horizonte, e o gancho: uma reunião em que ela não terá lugar.
Narração: L13 "Mas ainda havia uma reunião em que os orixás a deixariam de fora."
Imagem: NOVA B7_oxum_horizonte.png
Prompt da imagem: Margem de um rio ao pôr do sol dourado e rosa, plano geral vertical: no centro-esquerda, Oxum de pé e de costas, em três quartos, numa pedra lisa à beira da água, a cabeça erguida e os ombros calmos, olhando o horizonte e o céu à frente; mulher jovem de uns 24 anos, esbelta, coroa de latão dourado com chorão dourado fino e translúcido até o queixo, saia ampla amarelo-ouro #E8B422 ao vento, top creme, contas e pulseiras de latão, o abebé na mão direita à altura do peito; o rio azul-petróleo claro e dourado a seus pés refletindo o céu, e ao longe a cidade de casas de barro pequena na outra margem, com a mata verde; no céu alto e dourado, bem longe e bem pequenas, sobre uma grande nuvem luminosa, cinco silhuetas de cor chapada, sem rosto (marfim, azul-escuro, vermelho e branco, turquesa, verde e branco), sentadas em roda com um espaço vazio na roda. Cabeça de Oxum entre y 520 e 800; horizonte em y 800; roda de silhuetas entre y 300 e 560, x entre 300 e 700. Canto inferior direito: água e pedras calmas. [ESTILO]. Referências ligadas: Oxum → C_oxum.png (de costas); cenário ← B6_cidade_rio.png. Sem manto azul, sem rito, sem oferenda, sem expressão de raiva ou luto exagerado, sem escuridão.
Câmera (código): sobe devagar da água para o céu, como diz o roteiro: (0,42, 0,72, zoom 1,25) → (0,45, 0,32, zoom 1,0), ease in-out, 5,7 s; depois cartela.
Cel: nenhum.
Luz e efeitos: o brilho dourado do rio subindo em partículas até a nuvem; glow dourado no horizonte; a roda de silhuetas pisca de leve (glow fraco e lento) e o espaço vazio fica um pouco mais claro no fim; panos em seno leve; fade suave para dourado na cartela.
Som: rio calmo, vento leve, um sino distante e longo na roda de silhuetas; uma nota de espera que não resolve; silêncio na cartela.
Continuidade: a margem do P2, agora ao pôr do sol; o céu liga ao P1 do Ep. 28 (clareira com roda e um lugar vazio); a cartela abre a Parte 15.
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; silhuetas sem rosto e sem arma; luminoso. Ok.

## 5. Notas para o Vinicius
1. "O rio mostrou o lugar certo" é feito só com luz (uma faixa dourada que sai da água e sobe a colina); ninguém se ajoelha, ninguém faz oferenda e Oxum não aparece falando com Larô.
2. A grafia e a ligação Oxogbô, Larô e rio de Oxum vêm da tradição oral do roteiro, que avisa que as páginas de Prandi e Verger ainda são "a conferir". Larô não tem imagem de referência pública: a folha é decisão do canal (terra, algodão cru e verde-folha, longe do branco do Obatalá).
3. A roda de silhuetas do P7 já planta o espaço vazio que o Ep. 28 vai usar; se o Ep. 28 mudar a composição da roda, ajustar este plano para combinar.

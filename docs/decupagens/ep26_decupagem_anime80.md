# Decupagem anime80 · Ep. 26, A Criação, Parte 14: Oxum e o mel que trouxe Ogum de volta

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep26/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de pausa e de doçura, sem violência: "o mundo parou" é uma imagem congelada e luminosa (folhas, gotas e pássaros suspensos em luz pérola e dourada), nunca escuridão; a "luz escura azulada" e a "mata fechada" do roteiro viram mata densa mas atravessada por feixes de luz dourada de fim de tarde, com sombras só em lilás suave; o facão de Ogum só aparece em repouso (apoiado no tronco, ou na mão com a ponta para baixo) e só serve para abrir mato; os orixás que o chamam são silhuetas coloridas, sem rosto e sem arma; Oxum não dança e não canta: senta, fala baixo e reparte o mel, que é só um pote de barro com mel (comida da história, nunca oferenda arrumada, sem velas, flores ou arranjo).

## 1. Ficha do episódio
- Série: A Criação, Parte 14. Título: "Oxum e o mel que trouxe Ogum de volta". Duração estimada: ~73,5 s de fala + 7 s de cartela = ~80,5 s (alvo 1:10 a 1:30). 153 palavras, 13 falas.
- 8 planos, como no roteiro (P5 junta o close do pote e a Oxum sentada numa só imagem, com a câmera abrindo de um para o outro).
- Continuidade: segue o Ep. 24 (Parte 13), cujo P8 mostra Ogum de costas e pequeno entrando na mata de luz dourada (`ep24/.../B8_ogum_mata.png`): aqui ele já está lá dentro, sentado. Pareia com o Ep. 27 (Origens: Oxum) e abre o Ep. 28 (Parte 15, a reunião dos orixás), cuja cartela é a deste episódio. É a primeira vez em cena da Oxum "adulta" depois do Ep. 19 (Obá); a folha vem de lá. Olodumarê não aparece.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ogum (P2, P3, P5, P6, P7) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): ferreiro de uns 35 anos, forte, pele marrom-escura lisa e sem cicatrizes, cabeça raspada, calça curta azul-escuro `#1F3A68` com faixa larga na cintura, mariô de palha dourada no pescoço, na cintura e nos braços, 2 voltas de contas azul-escuras, braceletes de ferro, descalço; àdá (facão largo de ferro) na mão DIREITA, aqui só em repouso: apoiado no tronco ao lado dele (P2, P3, P5) ou na mão com a ponta para baixo (P7). Nunca armadura, nunca cavalo, nunca golpe |
| Oxum (P4, P5, P6 só mão e braço, P7) | `episodios/ep19/anime80/arte/cenarios/C_oxum.png` | CRIAR FOLHA no Ep. 19 (ficha 4.13): mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia ampla amarelo-ouro `#E8B422`, top creme `#FFF1B8`, faixa amarela na cintura, contas amarelas e douradas, pulseiras finas de latão nos dois punhos, descalça. Abebé na mão DIREITA, sempre baixo, junto ao quadril (nunca erguido como em rito); aqui o pote de mel na mão ESQUERDA. Nunca manto azul, nunca vilã nem caricata |
| Pote de mel (P4 pequeno, P5, P6, P7 ausente) | `episodios/ep26/anime80/arte/cenarios/P_pote_mel.png` | CRIAR FOLHA (objeto; ficha em `PERSONAGENS.md` seção 16): pote redondo e pequeno de barro cru com faixas amarelo-ouro pintadas à mão, boca larga, tampa de madeira solta ao lado, uma gota de mel dourado escorrendo na borda e uma colher pequena de madeira; sem velas, flores ou arranjo, sem oferenda arrumada. Fundo cinza liso, de frente |
| Orixás que chamam (P3, silhuetas pequenas e distantes) | sem folha, sem modelo | SILHUETA: 4 figuras minúsculas em cor chapada, sem rosto, sem traje detalhado e sem arma na mão (nenhum oxê, nenhuma lança): branco `#F8F6EF` (Oxalá), vermelho `#C1272D` e branco, turquesa `#1E9AA0`, lilás `#9B7DB8` (cores da bíblia). Só braços acenando e mãos em concha na boca (chamar de longe) |
Abelhas e folhas são cenário e partículas, sem folha. Sem Xangô, Obatalá ou povo em cena. Olodumarê não aparece.

## 3. Lista de imagens
Novas (7), em `episodios/ep26/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_mundo_parado.png | P1 |
| B2_ogum_troncos.png | P2 |
| B3_orixas_chamam.png | P3 |
| B4_oxum_trilha.png | P4 |
| B5_pote_mel.png | P5 |
| B6_ogum_rosto.png | P6 |
| B7_ogum_oxum_trilha.png | P7 |
Reaproveitada (1): P8 = `/mnt/project-files/canal-orixas/episodios/ep24/anime80/arte/cenarios/B6_rios_vida.png` (o rio azul-claro e prata entre pedras, capim, árvores e bichos tranquilos; o Ep. 24 gera primeiro; câmera em sentido contrário ao do Ep. 24, e a vida "volta a andar" por partículas e cels em código).
Referências de cenário ligadas: `ep24/.../B8_ogum_mata.png` e `ep10/.../B7_ogum_avanca.png` (a mata de luz dourada) em P1, P2, P3, P5, P6 e P7. Folhas a gerar antes das cenas: `C_ogum.png` (Ep. 10), `C_oxum.png` (Ep. 19) e `P_pote_mel.png`.

## 4. Cartelas
- Abertura: "PARTE 14" (dourado, 50) + "OXUM E O MEL" / "QUE TROUXE" / "OGUM DE VOLTA" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ogum" em L03, "Oxum" em L07.
- Final: "NA PARTE 15" / "OXUM E A REUNIÃO DOS ORIXÁS" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, O mundo parou   [L01, L02] · ~0,0 a 9,5 s (estimado)
Intenção: abrir com o susto de silêncio: tudo no ar, nada se mexe, e a pergunta de quem sente que falta alguém.
Narração: L01 "De repente, o mundo parou." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_mundo_parado.png
Prompt da imagem: Vista de cima, quase zenital e inclinada, de uma mata densa e verde em luz de fim de tarde pérola e dourada, tudo imóvel como num instante congelado: copas de árvores grandes de folhas verde-vivo, feixes de luz dourada atravessando, folhas soltas paradas no ar no meio da queda, um pássaro azul de asas abertas suspenso sobre as copas, uma borboleta amarela parada no ar, gotas de água de uma cachoeirinha suspensas como pérolas, uma fumaça fina de uma aldeia distante que sobe reta e fina e para; ao fundo, ao longe, uma clareira de capim dourado e colinas baixas. Sem pessoas. Mata entre y 350 e 1500. Canto inferior direito: copas calmas. [ESTILO]. Sem personagens. Sem escuridão, sem tempestade. Referência de cenário ligada: ep24/.../B8_ogum_mata.png (a mesma mata de luz dourada).
Câmera (código): desce em câmera bem lenta, quase parada: (0,5, 0,3, zoom 1,0) → (0,5, 0,55, zoom 1,2), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; partículas (folhas, gotas, poeira dourada) quase congeladas, a 3 ou 4 px por segundo, só um tremor mínimo de brilho; glow pérola no centro; rays_layer suave, fixo.
Som: um silêncio quase total (ar parado, um zumbido fino e distante, nenhum pássaro, nenhum vento); sino único quando o título entra; nota longa e suspensa de mistério.
Continuidade: é a mata em que Ogum entrou no Ep. 24 P8; o "tudo parado" é o mundo sem o ferro, que o P2 explica.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem pessoas; parado é luminoso, nunca sombrio. Ok.

### P02, O orixá que se recolheu   [L03, L04] · ~11,2 a 22,9 s (estimado)
Intenção: mostrar Ogum cansado do barulho, sentado e sozinho na mata, e o que o mundo perdeu com isso.
Narração: L03 "Na tradição, Ogum, o orixá do ferro, se cansou do barulho e se recolheu na mata." L04 "Sem ele, ninguém abria caminho, e as ferramentas ficaram paradas."
Imagem: NOVA B2_ogum_troncos.png
Prompt da imagem: Interior de uma mata densa e alta ao fim de tarde, plano médio vertical de luz dourada e pérola atravessando entre troncos grossos e cipós, folhas verdes brilhantes: no centro-esquerda, Ogum sentado no chão entre dois troncos largos, de lado em três quartos, as costas apoiadas em um tronco, os cotovelos nos joelhos, a cabeça levemente baixa, o olhar cansado e calmo (cansado do barulho, sem ira); homem forte de uns 35 anos, pele marrom-escura lisa e sem cicatrizes, cabeça raspada, torso nu, calça curta azul-escuro #1F3A68 com faixa larga, mariô de palha dourada no pescoço, na cintura e nos braços, duas voltas de contas azul-escuras, braceletes de ferro escuro, descalço; o àdá (facão largo de ferro) encostado no tronco ao lado dele, em repouso, ponta no chão. Ao fundo à direita, bem pequenos, uma clareira distante com enxadas e machados de roça encostados parados num toco e uma trilha coberta de capim, sem ninguém. Rosto de Ogum entre y 480 e 800. Canto inferior direito: chão e folhas calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; cenário ← ep10/.../B7_ogum_avanca.png. Sem violência, sem arma em uso, sem escuridão.
Câmera (código): em L03 fica em Ogum e empurra devagar: (0,4, 0,5, zoom 1,05) → (0,4, 0,45, zoom 1,3); em L04 desliza para a clareira com as ferramentas paradas à direita: → (0,68, 0,6, zoom 1,2), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Ogum" em L03; feixes de luz da mata em rays_layer lento; poeira dourada subindo; folhas em seno bem leve (quase paradas); glints no ferro do àdá e nos braceletes; brilho do mariô.
Som: mata quase muda (um inseto distante), respiração calma dele; um "tinc" de ferro bem baixo ao longe que não se repete (as ferramentas que não tocam); nota longa e quente de cansaço.
Continuidade: Ogum entra sentado, com o àdá encostado; a mesma mata do P1; a trilha coberta de capim leva ao P3.
Corte: seco.
Regras: facão em repouso, sem golpe; sem ira; luminoso. Ok.

### P03, Chamaram, e ele foi mais fundo   [L05, L06] · ~23,2 a 33,6 s (estimado)
Intenção: os outros orixás o chamam com tudo o que têm e ele nem se vira: a distância entre ele e o resto.
Narração: L05 "Os orixás foram chamá-lo, um por um, com força e com promessas." L06 "Ele não ouviu ninguém e foi para mais fundo na mata."
Imagem: NOVA B3_orixas_chamam.png
Prompt da imagem: Trilha larga numa mata densa, luz dourada de fim de tarde em feixes, vista de dentro da mata, plano geral vertical: em primeiro plano, à esquerda e embaixo, Ogum de costas e sentado no chão, ombros largos, cabeça raspada, mariô dourado, calça azul-escuro, o àdá encostado no tronco ao lado dele em repouso; ele olha para o fundo da mata, e à frente dele o verde se abre mais fundo e mais luminoso, com uma clareira dourada ao longe (para onde ele vai). Atrás dele, bem ao fundo na trilha e pequenas, quatro silhuetas de orixás em fila, cada uma de uma cor chapada, sem rosto e sem detalhe: marfim, vermelho e branco, turquesa e lilás; a mais próxima ergue um braço e a mão em concha ao lado da boca, chamando; outra acena com os dois braços; nenhuma segura arma. Ogum entre y 650 e 1250 e x abaixo de 600; silhuetas entre y 500 e 800. Canto inferior direito: capim e folhas calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (de costas). Sem violência, sem arma, sem pose de oração.
Câmera (código): em L05 recua mostrando a fila dos chamados: (0,45, 0,6, zoom 1,25) → (0,5, 0,5, zoom 1,0); em L06 passa por cima do ombro de Ogum e entra na mata funda à frente: → (0,35, 0,4, zoom 1,35), ease in-out, 10,4 s; sem tremida.
Cel: opcional, as silhuetas pequenas acenando a 12 fps, uma de cada vez (stagger de 1,2 s), pé em y ≈ 780.
Luz e efeitos: poeira dourada e feixes; ao fim de L06, glow dourado crescendo no fundo da mata, para onde a câmera vai; folhas em seno leve; os "chamados" como pequenos ecos de luz (anéis finos que sobem de cada silhueta e somem, sem som de voz).
Som: vozes minúsculas e distantes chamando ("Ogum!"), cada uma mais perto e depois mais baixa; Ogum respira e não responde; passos que se afastam em L06; vento fino nas folhas; nota que desce e se afasta.
Continuidade: o Ogum do P2, agora de costas; as silhuetas são as mesmas que o Ep. 28 usa na reunião; o fundo luminoso da mata leva ao P4.
Corte: seco.
Regras: silhuetas sem rosto e sem arma; Ogum só de costas; luminoso. Ok.

### P04, Oxum chega pela trilha   [L07] · ~33,9 a 38,3 s (estimado)
Intenção: a entrada da Oxum: leve, sem pressa, trazendo luz dourada.
Narração: L07 "Então veio Oxum, a senhora do rio, vestida de amarelo-ouro."
Imagem: NOVA B4_oxum_trilha.png
Prompt da imagem: Câmera baixa, quase na altura do chão, numa trilha de terra clara no meio de uma mata alta e verde, um corredor de luz dourada desce em feixes sobre o caminho e o faz brilhar; no centro-esquerda, Oxum caminha de frente em direção à câmera, corpo inteiro, passo leve e deslizante, o queixo levemente erguido e o sorriso suave, o olhar quente; mulher jovem de uns 24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia ampla e fluida amarelo-ouro #E8B422 voando de leve, top creme #FFF1B8, faixa amarela na cintura, fios de contas amarelas e douradas, pulseiras finas de latão nos dois punhos, descalça; o abebé de latão dourado na mão direita, à altura do peito; na mão esquerda, junto ao quadril, um pote pequeno de barro com faixas amarelo-ouro (pote de mel); atrás dela a trilha sobe e se perde na mata. Rosto entre y 420 e 700; pés em y 1400. Canto inferior direito: trilha e capim calmos. [ESTILO]. Referências ligadas: Oxum → C_oxum.png; pote → P_pote_mel.png. Sem manto azul, sem coroa europeia, sem dança.
Câmera (código): ligeira subida de câmera baixa para o rosto, enquanto ela se aproxima: (0,4, 0,72, zoom 1,05) → (0,4, 0,5, zoom 1,35), ease out, 4,3 s; sem tremida.
Cel: opcional, Oxum (cel de corpo inteiro, de frente) entrando devagar pela trilha, pé de y 1180 a y 1400, altura ~900 px, balanço de 12 fps.
Luz e efeitos: legenda dourada "Oxum" em L07; brilho de ouro correndo pela saia e pelas pulseiras (glints); poeira dourada na trilha; sweep de luz da esquerda para a direita; saia e franja em seno leve.
Som: passos descalços leves na terra, um tilintar de pulseiras, a mata voltando a ter um pássaro e vento; nota doce e clara que abre.
Continuidade: a trilha é a que o P3 mostrou ao fundo; o pote de mel é só uma peça pequena aqui e o centro do P5.
Corte: seco.
Regras: sem dança, sem rito; abebé à altura do peito, pote só objeto da história; luminoso. Ok.

### P05, O pote de mel e as abelhas   [L08, L09] · ~38,6 a 48,1 s (estimado)
Intenção: mostrar a doçura como o contrário da pressa: o pote aberto, as abelhas, e ela sentada ao lado dele sem dizer nada.
Narração: L08 "Ela não trouxe pressa nem ordem. Trouxe um pote de mel." L09 "Sentou-se perto dele, em silêncio, e as abelhas vieram rondar."
Imagem: NOVA B5_pote_mel.png
Prompt da imagem: Clareira pequena e luminosa dentro da mata ao fim de tarde dourada, plano médio-geral vertical: em primeiro plano, no centro-esquerda embaixo, o pote de mel de barro cru com faixas amarelo-ouro aberto sobre o chão de terra e capim, a tampa de madeira ao lado e a colher pequena de madeira encostada na borda, o mel dourado e brilhante escorrendo na boca do pote, e cinco ou seis abelhas pequenas e douradas rondando e brilhando no ar em volta (pote entre y 900 e 1300, x entre 120 e 520). Logo atrás do pote, Oxum sentada no chão de lado, as pernas dobradas e a saia amarelo-ouro aberta no capim, o abebé de latão na mão direita, à altura do peito, o corpo voltado para Ogum e o olhar calmo e acolhedor, sem falar; coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), top creme, contas e pulseiras de latão, pele marrom-escura com brilho dourado; a um passo dela à direita, Ogum sentado de lado, de costas para um tronco, o olhar baixo e fechado (ainda sem olhar para ela), o àdá encostado no tronco, calça azul-escuro e mariô dourado; os dois a uma distância de quem senta junto, sem se tocar. Rostos entre y 520 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oxum → C_oxum.png; Ogum → C_ogum.png; pote → P_pote_mel.png. Sem velas, sem flores, sem arranjo, sem oferenda arrumada, sem rito.
Câmera (código): começa no close do pote e das abelhas e abre para os dois: em L08 (0,3, 0,68, zoom 1,55) parada com um empurrão mínimo; em L09 afasta e sobe para Oxum e Ogum: → (0,5, 0,5, zoom 1,05), ease in-out, 9,5 s; sem tremida.
Cel: opcional, abelhas (3 a 5 cels pequenos) voando em órbitas lentas em volta do pote, a 12 fps.
Luz e efeitos: glow dourado quente saindo do mel; gotas de mel brilhando na borda (glint pulsando); abelhas e partículas douradas em órbitas lentas; rays_layer fino; capim e saia em seno leve.
Som: o zumbido de abelhas entrando suave em L08 e crescendo em L09; mata viva voltando um pouco; a respiração dos dois; uma nota doce e lenta.
Continuidade: o pote da mão esquerda do P4 agora no chão, aberto; Ogum no mesmo tronco do P2, com o àdá no mesmo lugar; liga com o rosto do P6.
Corte: seco.
Regras: sem rito nem oferenda; o mel é só comida da história; abelhas calmas e sem picada; luminoso. Ok.

### P06, A doçura que amoleceu o ferro   [L10, L11] · ~48,5 a 57,9 s (estimado)
Intenção: o momento-chave do enredo: o olhar duro de Ogum amolece com o mel e com a voz suave.
Narração: L10 "Com voz suave, ela o convidou a provar a doçura." L11 "Ogum provou, e a dureza dele amoleceu como ferro na forja."
Imagem: NOVA B6_ogum_rosto.png
Prompt da imagem: Close do rosto e dos ombros de Ogum de três quartos, na mata dourada de fim de tarde, no terço de cima: homem forte de uns 35 anos, pele marrom-escura lisa e sem cicatrizes, cabeça raspada, o olhar que era duro agora suave e surpreso, os olhos baixos para uma colher de madeira com mel dourado que ele leva à boca com a mão direita, o canto da boca quase num sorriso, a testa relaxada; mariô de palha dourada no pescoço, duas voltas de contas azul-escuras, braceletes de ferro escuro, ombros largos e soltos; um brilho dourado quente, como o do ferro na forja ao amolecer, passa de leve pelos braços e pelos ombros dele (só luz, sem fogo, sem brasa). Em primeiro plano, à esquerda, borrados, a mão e o antebraço de Oxum com pulseiras de latão, estendidos e abertos, convidando, e o pote de mel aberto no canto de baixo à esquerda. Fundo desfocado de mata em luz dourada, com duas abelhas brilhando. Rosto de Ogum entre y 400 e 760. Canto inferior direito: folhas desfocadas e calmas. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (rosto, mariô, contas); Oxum → C_oxum.png (mão e pulseiras); pote → P_pote_mel.png. Sem facão no quadro, sem violência, sem fogo.
Câmera (código): empurra devagar para o rosto: em L10 (0,45, 0,42, zoom 1,0), em L11 → (0,47, 0,36, zoom 1,45), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: em L11 um glow dourado quente (como ferro amolecendo) nasce nos ombros e sobe suave pelo rosto, em 2 s; glint no mel da colher; abelhas em órbita lenta; partículas douradas subindo; crossfade de 0,4 s do rosto fechado para o suave, se houver duas versões (opcional).
Som: a voz suave dela não é cantada (só a narração); abelhas baixas; um "fssss" macio e quente (ferro que esfria e amolece) ao fim de L11; nota que abre e relaxa.
Continuidade: o mesmo Ogum do P5, agora de frente; o pote e as abelhas voltam como ponte; leva à cena do P7, em que ele se levanta.
Corte: seco.
Regras: fogo e brasa só como luz dourada; sem ira; sem rito. Ok.

### P07, De pé, de volta ao caminho   [L12] · ~58,3 a 63,5 s (estimado)
Intenção: o gesto que muda o mundo: Ogum se levanta e segue com ela, o facão só em repouso.
Narração: L12 "Ele se levantou, pegou o facão e voltou com ela ao caminho."
Imagem: NOVA B7_ogum_oxum_trilha.png
Prompt da imagem: Trilha de terra clara descendo numa mata alta e verde ao fim de tarde dourada, câmera de trás e um pouco acima, plano geral vertical: no centro-esquerda, Ogum de pé, de costas e em três quartos, os ombros largos, a cabeça raspada erguida, o àdá na mão direita com a ponta para baixo junto à perna, em repouso, o mariô dourado e a calça azul-escuro; ao lado dele, um passo à direita e um pouco atrás, Oxum de costas e em três quartos, a saia amarelo-ouro e o chorão dourado fino da coroa ao vento, o abebé na mão direita à altura do peito, o pote de mel levado na esquerda; os dois caminham lado a lado em direção a uma abertura dourada no fim da trilha, onde se vê a luz de campos e de um rio ao longe; algumas abelhas douradas acompanham. Figuras entre y 560 e 1250 e x abaixo de 650. Canto inferior direito: trilha calma. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (de costas); Oxum → C_oxum.png (de costas); cenário ← B5_pote_mel.png (mesma mata). Sem violência, sem arma erguida, sem golpe.
Câmera (código): acompanha por trás e depois dos dois: (0,4, 0,6, zoom 1,2) → (0,5, 0,45, zoom 1,0), ease in-out, 5,2 s; tremida muito leve de passos a 1 px.
Cel: opcional, os dois (cel de costas) andando devagar da esquerda para a direita a 12 fps, pé em y ≈ 1230.
Luz e efeitos: poeira dourada levantando nos pés; panos em seno leve; sweep de luz do fim da trilha; abelhas acompanhando; o fundo da trilha vai ficando mais branco-dourado.
Som: passos de dois pares na terra, o tilintar do ferro do braçalete e das pulseiras dela, a mata com mais vida (pássaros voltando), música que cresce e se abre.
Continuidade: o mesmo àdá do P2 agora na mão; o fim da trilha leva ao mundo que volta a andar no P8.
Corte: seco (a pausa longa vem antes de L13).
Regras: facão em repouso, só serve para abrir mato; luminoso. Ok.

### P08, O mundo voltou a andar   [L13] · ~65,3 a 73,5 s (estimado)
Intenção: o mundo respira de novo, e o gancho: o valor de Oxum ainda está por ser reconhecido.
Narração: L13 "O mundo voltou a andar. Mas ninguém ainda sabia o valor de Oxum. Isso fica para a próxima Parte."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep24/anime80/arte/cenarios/B6_rios_vida.png` (o rio azul-claro e prata entre pedras claras, capim, árvores novas e bichos tranquilos; o Ep. 24 gera primeiro)
Câmera (código): desce pelo rio, em sentido contrário ao do Ep. 24: (0,5, 0,3, zoom 1,0) → (0,45, 0,78, zoom 1,3), ease in-out, 8,3 s; sem tremida.
Cel: pássaros e borboletas cruzando o céu e a margem (cels pequenos a 12 fps), uma gazela pequena que levanta a cabeça e anda, patos que se movem na água.
Luz e efeitos: o inverso do P1: partículas (folhas, gotas, poeira dourada) que estavam paradas voltam a correr, aceleradas em 2 s; brilho de prata correndo pelo rio; capim e folhas em seno leve; glints na água; sweep dourado; fade suave para dourado na cartela.
Som: o mundo que volta: água correndo, pássaros entrando um a um, vento no capim, um "martelo" distante de ferraria, firme e alegre (as ferramentas voltando); nota que resolve e depois uma suspensão de mistério em "ninguém ainda sabia"; silêncio na cartela.
Continuidade: o mundo vivo do Ep. 24 P6, agora em movimento; contraste direto com o P1 parado; a cartela abre a Parte 15 (Ep. 28), com a reunião dos orixás.
Corte: fade para a cartela final.
Regras: só natureza em movimento; luminoso. Ok.

## 5. Notas para o Vinicius
1. O roteiro diz "oferece o mel" e "ela senta, convida e oferece": aqui o mel é só um pote aberto no chão entre os dois, com uma colher de madeira, como comida repartida; sem velas, flores, arranjo ou gesto de entrega ritual. Se mesmo assim parecer oferenda, trocar o pote por um favo de mel na mão dela, sem mudar a narração.
2. "Luz escura azulada" (P2) e "mata fechada" viraram luz dourada e pérola entre troncos e folhas, para manter o visual luminoso; o tom de "recolhimento" fica na pose de Ogum (sentado, cabeça baixa), não na escuridão.
3. O P8 reaproveita o rio do Ep. 24 (Parte 13): como as Partes 13 e 14 são consecutivas na série, a repetição da mesma imagem pode ser notada; se preferir, gerar uma imagem nova "B8_mundo_anda.png" de rio e campos sem mudar o plano.
4. O pote de mel e as abelhas dependem de um bom resultado do GPT Image 2 em detalhe pequeno; se as abelhas saírem estranhas, apagar da imagem e fazer só em código (partículas).

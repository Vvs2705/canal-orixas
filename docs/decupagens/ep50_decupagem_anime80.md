# Decupagem anime80 · Ep. 50, A Criação, Parte 26: A escolha das cabeças

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep50/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas duas pausas longas do roteiro: depois da L02 e antes da última fala; marcados como estimados); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". É uma FÁBULA ("uma história para ensinar", L03), não rito: as cabeças são esculturas de barro lisas e serenas em prateleiras de olaria (mesmo estilo do Ep. 49: olhos fechados, linhas verticais finas, sem rosto grotesco, sempre inteiras), sem velas, tigelas, oferendas, contas em arranjo, altar, búzios ou Ifá em uso. Os três amigos são pessoas ainda não nascidas, sem nome, de pele marrom quente com luz dourada de recorte: AMIGO 1 (o apressado) com pano ocre `#B88A4E`; AMIGO 2 (o segundo apressado) com pano índigo desbotado `#3C5A6B`; AMIGO 3 (o calmo) com pano de algodão cru `#D8C7A3`. A "pressa" e o "tropeço" são só postura e trilhas tortas (ninguém cai com dor, ninguém se fere, sem sangue); a "vida que floresce" são flores e campo. O Orum é dourado, nunca escuro. Ajalá é o dono da casa, quase só em palavra (não aparece em quadro; só a casa e as cabeças dele).

## 1. Ficha do episódio
- Série: A Criação, Parte 26. Título: "A escolha das cabeças". Duração estimada: ~78,7 s de fala (incluídas as 2 pausas longas de 1,4 s) + 7 s de cartela = ~85,7 s (alvo 1:10 a 1:30), estimada. 165 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas depois da L02 (corte P1/P2) e antes da L13 (corte P7/P8). Fim de temporada (Parte 26): a cartela abre a próxima fase ("A saga continua").
- Continuidade: pareia com o Ep. 49 (Origens: Ajalá), que vem antes e traz a oficina, o corredor de cabeças e a folha do Ajalá; este reaproveita duas imagens dele (P2 e P8). Vem depois do Ep. 48 (Parte 25). Mesma série "A Criação" (título "PARTE 26"). O P8 fecha a temporada com a casa de Ajalá ao longe em luz dourada.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Amigo 1, o apressado (P1, P3, P6) | `episodios/ep44/anime80/arte/cenarios/C_amigo_ocre.png` | folha prevista no Ep. 44 (CRIAR FOLHA lá); aqui jovem, pano ocre `#B88A4E`, sem barba, sem enxada |
| Amigo 2, o segundo apressado (P1, P4, P6) | `episodios/ep44/anime80/arte/cenarios/C_amigo_indigo.png` | folha prevista no Ep. 44 (CRIAR FOLHA lá); aqui jovem, pano índigo desbotado `#3C5A6B`, sem balaio |
| Amigo 3, o calmo (P1, P5, P6, P7) | `episodios/ep06/anime80/arte/cenarios/C_homem_barro.png` | folha prevista no Ep. 6 (CRIAR FOLHA lá); pano cru `#D8C7A3`, cabelo curto crespo, rosto sereno; igual ao "humano de barro" (a escolha dele é a cabeça simples) |
| Ajalá (só em palavra, L04) | `episodios/ep49/anime80/arte/cenarios/C_ajala.png` | folha criada no Ep. 49; não aparece em quadro neste episódio |
| Cabeças de barro (P2 a P5, P8) | sem folha | as do Ep. 49: cabeça lisa de barro `#C98A5E` a `#E0B48A`, base redonda; uma brilhante dourada (P3), uma perto da porta (P4), uma simples, firme e inteira, sem brilho (P5) |
Sem Olodumarê, sem armas. Se os três amigos ficarem parecidos demais com os de roça do Ep. 44, gerar com o pano trocado e o cabelo diferente (ver dúvida 1).

## 3. Lista de imagens
Novas (6), em `episodios/ep50/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_tres_amigos_porta.png | P01 |
| B3_amigo1_agarra.png | P03 |
| B4_amigo2_porta.png | P04 |
| B5_amigo3_cabeca_simples.png | P05 |
| B6_tres_caminhos_aereo.png | P06 |
| B7_trilha_florida.png | P07 |
Reaproveitadas (2): P02 = REUSO `episodios/ep49/anime80/arte/cenarios/B4_corredor_cabecas.png` (corredor de cabeças, câmera avança); P08 = REUSO `episodios/ep49/anime80/arte/cenarios/B1_orum_dourado_oficina.png` (casa de Ajalá ao longe, luz dourada). Folhas a gerar antes das cenas: as pendentes dos Ep. 6, 44 e 49 (`C_homem_barro.png`, `C_amigo_ocre.png`, `C_amigo_indigo.png`, `C_ajala.png`).

## 4. Cartelas
- Abertura: "PARTE 26" (dourado, 50) + "A ESCOLHA" / "DAS CABEÇAS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: nenhuma nova (Ajalá, orí e Orum já constam).
- Final (do roteiro): "NA PARTE 27" / "A SAGA CONTINUA" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Três amigos no Orum   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: Abrir com o começo da fábula: três amigos, ainda por nascer, caminhando juntos em direção à casa do oleiro.
Narração: L01 "Antes de nascer, três amigos foram ao Orum escolher uma cabeça." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_tres_amigos_porta.png
Prompt da imagem: O Orum dourado ao amanhecer eterno, plano vertical, visto de trás e um pouco de cima: um mar de nuvens douradas, rosa e lilás, raios de luz atravessando, céu azul-claro; sobre um caminho de nuvem clara que sobe para o fundo, três amigos caminhando lado a lado, de costas, em direção a uma casa-oficina redonda de barro claro e telhado de palha dourada, com a porta alta arredondada aberta e acesa por dentro de luz quente: à esquerda o amigo de pano ocre `#B88A4E`, no centro o amigo de pano cru `#D8C7A3`, à direita o amigo de pano índigo desbotado `#3C5A6B`, todos de pele marrom quente com luz dourada de recorte, braços soltos, sem objetos; pássaros claros ao longe. Amigos entre y 800 e 1250, x 250 a 600; casa em y 450 a 750, centro. Canto inferior direito: nuvens calmas. [ESTILO]. Referências ligadas: amigo ocre → `C_amigo_ocre.png`; amigo índigo → `C_amigo_indigo.png`; amigo cru → `C_homem_barro.png` (todos de costas, só o corpo e as cores); casa ← ep49 `B1_orum_dourado_oficina.png`. Sem altar, sem rito, sem armas, sem preto.
Câmera (código): segue os três por trás, subindo ao caminho: (0,5, 0,70, zoom 1,2) → (0,5, 0,50, zoom 1,0), ease in-out, ~12,1 s; sem tremida.
Cel: opcional: os três amigos (recortes) andando de costas a 12 fps.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de luz dourada; poeira dourada; nuvens em lento deslize; glow quente na porta; pássaros em partículas.
Som: ar do Orum, vento leve e sininhos de nuvem; passos leves (um trio); um sino grave com o título; música de maravilha.
Continuidade: a casa é a do Ep. 49 (P1); o amigo ocre à esquerda e o índigo à direita são os mesmos de P3 e P4, o cru ao centro é o de P5; leva ao P2 após a pausa longa.
Corte: fusão curta, entrando pela porta.
Regras: sem rito; luminoso. Ok.

### P02, A casa das cabeças   [L03, L04] · ~13,8 a 23,8 s (estimado)
Intenção: Contar que é fábula e mostrar a sala: cabeças de todos os jeitos, em fila.
Narração: L03 "Aqui ela é contada como fábula, uma história para ensinar." L04 "Na casa do oleiro Ajalá, havia cabeças de todos os jeitos, enfileiradas."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep49/anime80/arte/cenarios/B4_corredor_cabecas.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: longo corredor de pedra clara e barro dourado com prateleiras baixas cheias de fileiras de cabeças de barro lisas e serenas sobre bases redondas, perspectiva de um ponto de fuga, grande porta arredondada de luz dourada ao fundo, sem pessoas.)
Câmera (código): avança pelo corredor: (0,5, 0,55, zoom 1,0) → (0,5, 0,50, zoom 1,5), ease in, ~9,9 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada; glints correndo pelas cabeças em onda; luz da porta pulsando; (opcional) três figuras minúsculas de contraluz entrando pela porta ao fundo.
Som: eco de sala grande, passos leves que entram, vento suave; sininhos de cerâmica; música curiosa; "uma história para ensinar" em tom de conto.
Continuidade: o corredor do Ep. 49 (P4); leva ao P3 (o primeiro amigo pega).
Corte: seco.
Regras: fileiras sem aparência de altar; luminoso. Ok.

### P03, O primeiro agarra   [L05] · ~24,1 a 29,8 s (estimado)
Intenção: A pressa do primeiro amigo: a cabeça que brilha primeiro chama a mão antes do olhar.
Narração: L05 "O primeiro amigo correu e agarrou a primeira que brilhou aos seus olhos."
Imagem: NOVA B3_amigo1_agarra.png
Prompt da imagem: Plano médio vertical, no corredor de cabeças de barro (prateleiras de pedra clara, luz dourada da porta ao fundo): em primeiro plano, de três quartos, o amigo de pano ocre `#B88A4E`, jovem, de pele marrom quente, rosto animado e apressado com os olhos grudados numa cabeça, o braço direito estendido agarrando, com a mão aberta e firme, uma cabeça de barro coberta de brilho dourado, a mais brilhante da prateleira, sem olhar as outras; corpo inclinado para frente, num passo largo; ao fundo, desfocadas, as fileiras de cabeças serenas; poeira e brilhos dourados. Rosto entre y 450 e 700; mão e cabeça entre y 650 e 950. Canto inferior direito: chão claro calmo. [ESTILO]. Referências ligadas: amigo ocre → `C_amigo_ocre.png`; cenário ← ep49 `B4_corredor_cabecas.png`. Sem violência, sem rito, sem preto.
Câmera (código): empurra rápido para a mão: (0,45, 0,55, zoom 1,1) → (0,50, 0,50, zoom 1,4), ease in, ~5,7 s; sem tremida.
Cel: opcional: amigo 1 (recorte) avançando 40 px para a prateleira em 0,4 s.
Luz e efeitos: flash dourado curto quando a mão agarra; faíscas douradas; glints na cabeça brilhante.
Som: um passo largo, um estalo leve de cerâmica na mão, um sininho agudo; música ligeira e apressada.
Continuidade: o amigo ocre; a cabeça brilhante dele reaparece nas trilhas tortas do P6; leva ao P4.
Corte: seco.
Regras: gesto de pressa, sem violência; luminoso. Ok.

### P04, O segundo, perto da porta   [L06] · ~30,1 a 36,2 s (estimado)
Intenção: A mesma pressa, de outro jeito: a escolha mais fácil, a que estava mais perto da porta.
Narração: L06 "O segundo também teve pressa e levou a que estava mais perto da porta."
Imagem: NOVA B4_amigo2_porta.png
Prompt da imagem: Plano médio vertical, perto da grande porta arredondada da casa de Ajalá, aberta para uma claridade dourada e pérola e nuvens do Orum: em primeiro plano, de perfil e um pouco de costas para o corredor, o amigo de pano índigo desbotado `#3C5A6B`, jovem, de pele marrom quente, rosto de pressa olhando para fora da porta, já com uma cabeça de barro comum, a mais próxima da porta, tomada de uma prateleira baixa ao lado e levada junto ao peito com um braço, sem tê-la olhado; ao fundo, atrás dele, o corredor com as fileiras de cabeças; luz dourada de recorte, poeira. Rosto entre y 450 e 700; cabeça de barro em y 750 a 950. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: amigo índigo → `C_amigo_indigo.png`; cenário ← ep49 `B4_corredor_cabecas.png` e `B7_cabeca_erguida_porta.png`. Sem violência, sem rito, sem preto.
Câmera (código): corte seco com leve empurrão: (0,55, 0,55, zoom 1,1) → (0,50, 0,50, zoom 1,3), ease out, ~6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: claridade da porta; poeira dourada; glints; faísca curta no gesto de pegar.
Som: um passo apressado, o estalo leve de cerâmica, vento da porta; música ligeira.
Continuidade: o amigo índigo; a casa e a porta do P1; leva ao P5 (o calmo).
Corte: seco.
Regras: ok; luminoso.

### P05, O terceiro olha, uma por uma   [L07, L08] · ~36,5 a 47,3 s (estimado)
Intenção: O contraste: o terceiro respira, anda devagar, olha cada cabeça, e escolhe a simples, inteira e firme.
Narração: L07 "O terceiro respirou fundo, andou devagar e olhou as cabeças uma por uma." L08 "Ele escolheu uma cabeça simples, mas inteira, firme e bem acabada."
Imagem: NOVA B5_amigo3_cabeca_simples.png
Prompt da imagem: Plano vertical na casa de Ajalá, na altura do olhar: o terceiro amigo, de pano de algodão cru `#D8C7A3`, jovem, de pele marrom quente, cabelo curto crespo, rosto sereno e atento, de perfil à esquerda e inclinado de leve, de pé entre as fileiras de cabeças de barro, olhando com calma e respeito uma cabeça simples, inteira, firme e bem acabada, sem brilho, lisa, de olhos serenos fechados e linhas finas, sobre uma base redonda à frente dele, no centro-direita; as outras cabeças das fileiras, variadas e luminosas, desfocadas ao fundo; luz dourada e pérola da porta distante; poeira dourada. Rosto entre y 450 e 700 (x 100 a 450); cabeça simples entre x 450 e 750, y 700 a 1050. Canto inferior direito: prateleira e chão calmos. [ESTILO]. Referências ligadas: amigo cru → `C_homem_barro.png`; cenário ← ep49 `B5_cabecas_variadas.png`. Sem rito, sem altar, sem preto.
Câmera (código): começa na altura do olhar dele e fecha na cabeça escolhida: (0,35, 0,50, zoom 1,0) → (0,60, 0,62, zoom 1,5), ease in-out, ~10,8 s; sem tremida.
Cel: opcional: amigo 3 (recorte) andando devagar de uma cabeça à próxima, a 12 fps, parando na simples.
Luz e efeitos: glints suaves nas cabeças que ele passa; a cabeça simples ganha só um brilho morno ao final (fade); poeira dourada.
Som: uma respiração funda, passos lentos e leves; sininho de cerâmica suave a cada cabeça olhada; música calma e atenta.
Continuidade: o amigo cru, o de P1; as cabeças do P5 do Ep. 49; leva ao P6.
Corte: seco.
Regras: sem rito; gesto de olhar (parado ou de passo calmo); luminoso. Ok.

### P06, Três caminhos na terra   [L09, L10] · ~47,7 a 59,8 s (estimado)
Intenção: A descida à terra: os três caminhos se separam; dois tortos e pedregosos, um firme.
Narração: L09 "Os três desceram à terra, e cada um viveu a vida que escolheu." L10 "Os dois apressados tropeçaram em muitos caminhos, porque nunca olharam bem o que levavam."
Imagem: NOVA B6_tres_caminhos_aereo.png
Prompt da imagem: Vista aérea de um grande campo na terra ao fim da manhã, plano vertical: colinas verdes e douradas, rios brilhantes e árvores; de um mesmo ponto de partida em cima, no centro, partem três caminhos de terra clara que se separam: dois à esquerda e ao centro, tortos, cheios de curvas e pedras e galhos atravessados, com um amigo de pano ocre `#B88A4E` e outro de pano índigo `#3C5A6B` bem pequenos, andando inclinados e desequilibrados, sem queda e sem dor; e um à direita, reto, limpo e firme, com um amigo de pano cru `#D8C7A3` bem pequeno, andando com passo calmo; céu azul-claro dourado com nuvens suaves e raios de sol. Caminhos entre y 450 e 1250, x 100 a 800. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: amigos (minúsculos) → `C_amigo_ocre.png`, `C_amigo_indigo.png`, `C_homem_barro.png`. Sem ferimento, sem sangue, sem armas, sem preto.
Câmera (código): desce da vista alta para os caminhos: (0,5, 0,30, zoom 1,0) → (0,5, 0,65, zoom 1,4), ease in-out, ~12,1 s; sem tremida.
Cel: opcional: três figuras minúsculas (recortes) andando nas trilhas a 12 fps; as duas tortas com leve balanço.
Luz e efeitos: poeira dourada nos caminhos; capim em seno; rios em glints; sweep de luz; pássaros em partículas.
Som: vento largo, passos miúdos, pedrinhas rolando, um tom de leve desequilíbrio nas trilhas tortas e um passo firme na reta; música de caminhos.
Continuidade: os mesmos três amigos, agora na terra; leva ao P7 (o terceiro).
Corte: seco.
Regras: tropeço leve e sem dor; sem violência; luminoso. Ok.

### P07, A vida que floresce   [L11, L12] · ~60,1 a 72,6 s (estimado)
Intenção: O resultado: passo a passo, a trilha firme chega a um campo florido; a lição que os mais velhos ensinam.
Narração: L11 "O que escolheu com calma foi seguindo, passo a passo, e a sua vida floresceu." L12 "Os mais velhos ensinam: quem escolhe com calma constrói melhor o seu destino."
Imagem: NOVA B7_trilha_florida.png
Prompt da imagem: Plano vertical ao fim da tarde dourada: o terceiro amigo, de pano de algodão cru `#D8C7A3`, de pele marrom quente e cabelo curto, de costas e um pouco de perfil, andando por uma trilha firme e limpa de terra clara que sobe suave e chega a um grande campo florido de flores amarelas, rosas e brancas, com uma casinha de barro e uma pequena plantação ao fundo, árvores de copa larga, um rio brilhando e pássaros; céu dourado, rosa e azul-claro. Amigo entre x 200 e 450, y 650 a 1150. Canto inferior direito: flores e capim calmos. [ESTILO]. Referências ligadas: amigo cru → `C_homem_barro.png`. Sem rito, sem preto.
Câmera (código): sobe do caminho ao campo florido e ao céu: (0,5, 0,75, zoom 1,3) → (0,5, 0,30, zoom 1,0), ease in-out, ~12,5 s; sem tremida.
Cel: opcional: amigo 3 (recorte) andando devagar a 12 fps.
Luz e efeitos: pétalas e poeira dourada em partículas subindo; flores em seno; sweep dourado do entardecer; pássaros em partículas; glow quente no campo.
Som: vento suave, passos firmes, pássaros, uma melodia simples e esperançosa que cresce; música ternamente alegre.
Continuidade: o amigo do P5 e P6; leva ao P8 (após a pausa longa, volta à casa de Ajalá).
Corte: fusão longa na pausa.
Regras: luminoso. Ok.

### P08, A casa de Ajalá, ao longe   [L13] · ~74,4 a 78,7 s (estimado)
Intenção: O fecho da temporada: a casa de Ajalá no Orum em luz dourada e a saga que continua.
Narração: L13 "A temporada termina aqui, mas a saga da criação continua."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep49/anime80/arte/cenarios/B1_orum_dourado_oficina.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: o Orum dourado ao amanhecer, mar de nuvens douradas, rosa e lilás, a casa-oficina redonda de barro claro com a porta acesa de luz quente num caminho de nuvem, sem gente, canto inferior direito calmo.)
Câmera (código): recua e abre para o céu: (0,40, 0,70, zoom 1,5) → (0,50, 0,30, zoom 1,0), ease in-out, ~4,3 s; depois cartela.
Cel: nenhum.
Luz e efeitos: luz dourada crescente; raios; poeira dourada; nuvens em lento deslize; fade suave para dourado na cartela.
Som: vento do Orum, uma nota longa, serena e esperançosa; silêncio na cartela.
Continuidade: a mesma casa do P1 e do Ep. 49; fecha a temporada e abre a Parte 27.
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Os três amigos usam, por economia de folhas, os dois lavradores do Ep. 44 (ocre e índigo) e o humano de barro do Ep. 6 (cru, o calmo). Se o dono não quiser os mesmos rostos de duas histórias diferentes, gerar três amigos novos (CRIAR FOLHA de um "amigo da fábula") com os mesmos panos.
2. O roteiro pede "silhuetas de barro" no P1; aqui são figuras de costas, de pele marrom quente com luz dourada de recorte (sem cor de barro cru em corpo inteiro, para não virar "boneco").
3. P2 e P8 reaproveitam imagens do Ep. 49 (B4 e B1); gerar o Ep. 49 antes.
4. Cuidado de conteúdo: fábula, sem Ifá em uso; a "lição" é dita pela narração e não mostrada como rito; nenhum personagem "tropeça" com dor (L10).

# Fichas técnicas dos personagens

## Regra de separação (vale para todos)

| Onde | O quê | Por quê |
|---|---|---|
| **Tripo: corpo base** (1 modelo, com rig) | Corpo "nu técnico": pele, rosto, cabelo curto ou preso, short liso e justo da cor da pele, descalço, T-pose, mãos abertas, sem acessório | Malha limpa deforma bem no rig. Tudo que balança ou é segurado atrapalha a animação |
| **Tripo: itens** (1 modelo por item, sem rig) | Ferramentas, coroas, colares rígidos, braceletes, objetos de cena, animais | No Blender o item vira filho do osso da mão ou da cabeça: troca de mão, cai, brilha |
| **Blender: tecido** | Panos, saias, capas, faixas | Simulação de tecido dá o movimento natural |
| **Blender: fios** | Palha, franjas, mariô, véu de contas, cabelo longo | Hair curves e geometry nodes balançam com o corpo |
| **Blender: pele** | Marcas, escarificações, pinturas | Camada de textura (decal) sobre a pele: ajusta sem gerar o modelo de novo |
| **Blender: efeitos** | Luz, raio, fogo, água, poeira, brilho dos itens | Partículas e shader |

**No Tripo**
- Prompt em inglês, vista frontal, fundo liso. Para mais fidelidade, gerar também lateral e costas e usar multiview.
- Pedir retopologia low-poly e textura 2K (a RAM agradece).
- "Nu técnico" é short justo da cor da pele, não nudez: o modelo fica limpo e o filtro do gerador não bloqueia.
- Itens com o ponto de pega bem visível. No Blender a origem do item vai para esse ponto e ele vira filho do osso.
- **Estilo base, colar no fim de todo prompt:** `stylized 3D animation character, hand-painted textures, soft painterly shading, slightly elongated elegant proportions, clean readable silhouette, plain light grey background`
- **Corpo base, acrescentar:** `T-pose, arms straight out to the sides at shoulder height, palms down, legs slightly apart, neutral expression, front view, no jewelry, no accessories, no clothing except plain fitted skin-tone shorts, barefoot`
- **Como gerar o corpo base (testado com o Obatalá):** abrir a imagem conceitual no editor de imagem do Tripo (ícone de lápis), escolher o modelo **GPT Image 2.5**, ligar o botão de **T-pose** e pedir o corpo base. O Nano Banana preserva a pose original e não abre os braços.
- **Como gerar o 3D (testado com o Obatalá):**
  1. Na imagem do corpo base, ícone de cubo → **Gerar multivisões** (frente, lado, costas, lado).
  2. **Multivista para 3D** → Modelo HD, modelo de IA **H3.1 Máx. qualidade**; em Geometria e textura: malha Ultra, textura 8K, PBR, remover iluminação, topologia **Quad**, 50.000 polígonos; "Gerar em Partes" desligado.
  3. **Rig** → Humanoide, esqueleto **Mixamo** (20 créditos).
  4. **Exportar** → FBX, preset Blender, textura 4K, com esqueleto (vem em .zip com as texturas). Exportar com 8K pede assinatura; GLB sai triangulado.
  - O modelo sai com ~1 m de altura: escalar no Blender. Não renomear o .fbx sem renomear a pasta .fbm junto (as texturas são buscadas por ela).
- **Itens (testado com os do Obatalá):** imagem do item no GPT Image 2.5 (prompt começando com "Single isolated prop, front view, centered", terminando com "No hands, no person, no text" + estilo base; 9:16 para objeto alto, 1:1 para o resto) → ícone de cubo **Gerar multivisões** → **Multivista para 3D** com as mesmas opções do corpo (sem o rig) → Exportar FBX, Blender, 4K. 70 créditos por item; leva ~3 min. As opções ficam salvas entre gerações.
- **Navegador embutido:** a janela é estreita para o layout do Tripo; emular 1366×900 antes de clicar. O link do .zip exportado se pega interceptando `HTMLAnchorElement.prototype.click` antes de clicar em Exportar.

**Shader do canal (Blender, Eevee):** Diffuse → Shader to RGB → rampa de 3 faixas com borda macia (sombra lilás `#66607F`, meio-tom, luz quente) × textura do Tripo; recorte quente pela borda (Layer Weight); itens de metal ganham brilho em faixa (Glossy → Shader to RGB); contorno marrom-escuro por casca invertida (Solidify com normais invertidas + backface culling). Saída por Emission. Vista "Standard". Código em `personagens/scripts/montar_obatala.py` (`material_canal`).

## Bíblia de cor
As cores vêm da tradição do candomblé ketu; o hex é a nossa paleta. Escolhida uma vez, vale para todos os episódios.

| Orixá | Cores | Hex principal | Hex secundário | Metal |
|---|---|---|---|---|
| Olodumarê | luz dourada e branca | `#FFE6A3` | `#FFFFFF` | – |
| Obatalá / Oxalá | branco marfim | `#F3EEE3` | `#C9CED6` | metal branco, prata |
| Oduduwa | terracota e branco (proposta: não há cor fixa no candomblé brasileiro) | `#B5643C` | `#EFE6D8` | bronze |
| Exu | vermelho e preto | `#B3121B` | `#141414` | ferro escuro |
| Ogum | azul-escuro | `#1F3A68` | `#6E7B8B` | ferro |
| Nanã | lilás e branco | `#9B7DB8` | `#F2EEF5` | – |
| Xangô | vermelho e branco | `#C1272D` | `#F5F1EA` | cobre, bronze |
| Oyá / Iansã | vermelho-coral e marrom | `#C8442F` | `#6B3A2A` | cobre |
| Oxum | amarelo-ouro | `#E8B422` | `#FFF1B8` | ouro, latão |
| Iemanjá | azul-claro, branco e prata | `#8FC3E6` | `#FFFFFF` | prata |
| Oxóssi | azul-turquesa e verde | `#1E9AA0` | `#2F6B3A` | – |
| Omolu / Obaluaê | palha, preto e vermelho | `#C9A66B` | `#1B1B1B` / `#A3242A` | – |
| Oxumaré | verde e amarelo (arco-íris) | `#2E8B57` | `#F2C230` | – |

Cenários: Orum (céu) em dourado; Aiyê (terra) em tons de terra; águas primordiais em azul-petróleo escuro.

---

## Temporada 1: fichas completas

### 0. Olodumarê (Olódùmarè)
- **Papel:** o Ser Supremo; envia os orixás. Ep. 1 a 3.
- **Sem corpo e sem rosto.** Na tradição iorubá não recebe imagem.
- **Visual:** luz dourada no alto do Orum que pulsa quando a narração fala dele.
- **Tripo:** nada. **Blender:** esfera de luz volumétrica, raios, partículas douradas.

### 1. Obatalá / Oxalá (Ọbàtálá, Òrìṣà Ńlá)
- **Papel:** recebe a missão de criar a terra, adormece com vinho de palma e depois molda os humanos de barro. Ep. 2 a 5.
- **Fontes:** Johnson (1921), origens; Ellis (1894), capítulo de Obatala. Anotar páginas ao roteirizar.
- **Corpo base para o Tripo:** GPT Image 2.5 com T-pose ligado (o Nano Banana deixou o corpo magro demais e os braços colados).
- **Modelo 3D com rig:** `personagens/obatala/modelo/tripo_convert_ce88a23f-...fbx` (45.290 quads, 65 ossos Mixamo, texturas 4K).
- **Aparência:** homem alto e mais velho, pele escura, magro e ereto (é o primeiro orixá: tem grandeza, não é frágil). Cabelo e barba curtos e brancos. Rosto sereno com linhas finas verticais, discretas, como nas cabeças de bronze de Ifé. Mãos grandes de oleiro.
- **Cores:** branco marfim e prata. Nenhuma outra cor no figurino.
- **Corpo base (Tripo):** `full body, tall elderly West African man, dark brown skin, slender and upright, dignified, short white hair, short white beard, serene wise face with faint fine vertical lines like Ife bronze heads, large hands` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Òpáṣóró (opaxorô):** cajado alto de metal branco com discos empilhados, sininhos pendurados e um pássaro no topo. Pega: mão direita, terço superior. `tall ceremonial staff of white metal, stacked discs with small hanging bells, small bird figure on top`
  - **Concha com terra** (Ep. 2 e 3): `large spiral snail shell filled with dark soil`
  - **Cabaça de vinho de palma** (Ep. 3): `round calabash gourd with carved stopper`
- **Itens 3D (Tripo, 2026-11-06):** `personagens/obatala/itens/opaxoro/`, `concha/` e `cabaca/` (FBX preset Blender, 4K, sem rig). No `personagens/obatala/blend/obatala.blend`: opaxorô com 2,05 m, pega a 55% da altura (o cabo liso do modelo vai de 15% a 58%; acima disso são os discos), afinado 72% no XY; concha com 22 cm de altura; cabaça com 30 cm.
- **Montagem no Blender:** `personagens/obatala/blend/obatala.blend`, gerado por `personagens/scripts/montar_obatala.py` (escala 1,80 m, pose em pé com o cajado, Child Of no `mixamorig:RightHand`, shader do canal).
- **Blender (feito em 2026-11-06, função `vestir` de `personagens/scripts/montar_obatala.py`):** blusa branca com manga curta, uma cópia do torso afastada 1,2 cm e presa ao rig. Saia longa com pregas e manto nas costas, os dois com simulação de tecido, colidindo com o corpo e presos na cintura e no Spine2. Fio de contas brancas em U no peito. Tudo em marfim `#F3EEE3`, com o shader do canal. Falta o decal das linhas de Ifé no rosto.
- **Atuação:** movimentos lentos e firmes; em pé com o cajado; caminhar com peso; beber e adormecer sentado (Ep. 3); ajoelhado modelando barro (Ep. 5).
- **Evitar:** figurino colorido; elementos de iniciação; postura curvada demais.

### 2. Oduduwa (Odùduwà)
- **Papel:** na versão de Ifé, desce no lugar de Obatalá adormecido, espalha a terra e funda Ilé-Ifẹ̀; depois disputa com Obatalá. Ep. 3 e 4. Na T2, ancestral dos reis iorubás.
- **Fontes:** Johnson (1921) o trata como rei e ancestral (homem). Ellis (1894) o descreve como deusa, esposa de Obatalá. **Usamos Johnson** e dizemos que há outra versão.
- **Aparência:** homem adulto forte, porte de rei-guerreiro, pele escura, cabeça raspada, rosto como os bronzes de Ifé, com as linhas verticais mais marcadas que as de Obatalá.
- **Cores:** terracota e branco (proposta).
- **Corpo base (Tripo):** `full body, strong adult West African king, dark brown skin, broad shoulders, shaved head, regal face with fine vertical lines like Ife bronze heads, determined look` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Adé:** coroa alta e cônica de contas com pequenos pássaros no topo. Pega: osso da cabeça. `tall conical Yoruba beaded crown, terracotta and white beads, small bird figures on top`
  - **Concha com terra:** a mesma do Obatalá.
- **Blender:** véu de contas da coroa cobrindo o rosto (curvas com contas); pano terracota na cintura; a **corrente de ouro** que desce do Orum (elos em array sobre uma curva).
- **Atuação:** decidido, gestos amplos; descer a corrente; espalhar a terra com o braço aberto; encarar Obatalá.

### 3. Galinha de cinco dedos
- **Papel:** cisca e espalha a terra sobre as águas. Ep. 3. Conferir na fonte se é galinha comum ou d'angola.
- **Tripo:** `stylized hen with five toes on each foot, speckled grey and white feathers` (item sem rig).
- **Blender:** rig simples de ave feito no Blender (o rig automático do Tripo é para humanoide); terra que se espalha em partículas a cada ciscada.

### 4. Camaleão (agẹmọ), opcional
- **Papel:** em algumas versões, é enviado para testar se a terra já está firme. Só entra se a fonte usada no roteiro trouxer.
- **Tripo:** `stylized chameleon, slow careful posture`.

### 5. Exu (Èṣù)
- **Papel:** o mensageiro entre o Orum e o Aiyê, dono das encruzilhadas. Ep. 6; pode aparecer de relance ao longo da saga como fio condutor.
- **Aparência:** homem jovem, magro e ágil, sorriso enviesado, olhos vivos. Cabelo trançado numa ponta longa curvada para trás, como nas esculturas iorubás de Exu.
- **Cores:** vermelho e preto.
- **Corpo base (Tripo):** `full body, young slim agile West African man, dark brown skin, mischievous half smile, lively eyes, hair braided into one long curved point sweeping backwards like Yoruba Eshu sculptures` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Ogó:** bastão de madeira curvo com cabacinhas penduradas. Pega: mão direita. `curved wooden club with small gourds hanging from it, carved details`
  - **Chapéu de duas cores** (itã dos dois amigos): `round cap split in two colors` (as cores conforme a fonte usada).
- **Blender:** pano vermelho e preto na cintura; colares de búzios (curvas com contas).
- **Atuação:** rápido e imprevisível; aparece e some em corte seco ou redemoinho de poeira; anda rápido entre os mundos.
- **Evitar:** chifres, tridente, rabo, pele vermelha, fogo de inferno; cartola e capa do Exu de Umbanda (o canal segue o mito iorubá).

### 6. Ogum (Ògún)
- **Papel:** o ferreiro e guerreiro que abre com o ferro o caminho no mato fechado. Ep. 7; na T2, rival de Xangô.
- **Fontes:** Ellis (1894), capítulo de Ogun; Johnson (1921).
- **Aparência:** homem forte, ombros largos, braços de ferreiro, cicatrizes de batalha, cabeça raspada, olhar duro.
- **Cores:** azul-escuro e ferro.
- **Corpo base (Tripo):** `full body, powerful West African blacksmith warrior, dark brown skin, broad shoulders, muscular arms, battle scars, shaved head, stern gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Àdá:** facão largo de ferro. Pega: mão direita. `broad heavy iron machete, hand-forged, dark metal`
  - **Martelo de ferreiro** e **bigorna** (objeto de cena). `blacksmith hammer, hand-forged iron` / `old iron anvil`
- **Blender:** mariô (franja de folha de palmeira desfiada) na cintura e nos ombros, com hair curves; faíscas da forja.
- **Atuação:** golpes de facão abrindo a mata; martelar o ferro com faíscas; avançar à frente dos outros orixás.
- **Evitar:** armadura medieval e cavalo de São Jorge (é sincretismo, não o Ogum iorubá); as "ferramentas de Ogum" de assentamento (é objeto ritual).

### 7. Nanã (Nàná Bùkú)
- **Papel:** na versão brasileira, cede a lama do fundo do lago para Obatalá moldar os humanos. Ep. 5. Versão registrada por Prandi (só recontar).
- **Aparência:** mulher muito idosa, pequena, pele escura enrugada, cabelo branco curto, olhar profundo e calmo.
- **Cores:** lilás e branco.
- **Corpo base (Tripo):** `full body, very old small West African woman, dark wrinkled skin, short white hair, deep calm gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Ìbìrì (ibiri):** feixe curvo de nervuras de palmeira, enfeitado com búzios e contas. Pega: mão direita. `curved bundle of palm leaf ribs bound together, decorated with cowrie shells and lilac beads`
- **Blender:** pano lilás; lama e água parada (shader); bruma baixa.
- **Atuação:** lenta; mãos na lama; olhar que pesa.

### 8. Humanos de barro
- **Papel:** a humanidade moldada por Obatalá. Ep. 5.
- **Tripo:** 2 corpos base neutros (homem e mulher) reaproveitados como multidão.
- **Blender:** material de barro cru que vira pele (shader animado) quando recebem o sopro da vida.

---

## Temporadas 2 e 3: resumo (completar antes de cada temporada)

| Personagem | Cores | Itens separados (Tripo) | Blender | Observação |
|---|---|---|---|---|
| Xangô (Ṣàngó) | vermelho e branco | oṣé (oxê, machado de duas lâminas), ẹdùn àrá (pedras de raio), coroa | raios, fogo, pano | Rei de Ọ̀yọ́ em Johnson; conferir no livro as marcas faciais de Ọ̀yọ́ |
| Oyá / Iansã (Ọya) | vermelho-coral e marrom | alfanje, eruexim (espanta-mosca de rabo de cavalo) | vento, raios, búfalo | evitar Santa Bárbara |
| Obá (Ọbà) | a confirmar | a confirmar | – | itã da orelha, com Oxum |
| Oxum (Ọ̀ṣun) | amarelo-ouro | abẹ̀bẹ̀ (abebé) dourado, pulseiras de latão | rio, água doce, franja do adê | – |
| Iemanjá (Yemọja) | azul-claro, branco e prata | abẹ̀bẹ̀ prateado | mar, ondas, véu | evitar a imagem de sereia (sincretismo popular) |
| Oxóssi (Ọ̀ṣọ́ọ̀sì) | azul-turquesa e verde | ofá (arco e flecha de metal), eruquerê, capanga | mata, couro | – |
| Omolu / Obaluaê (Ọbalúayé) | palha, preto e vermelho | ṣàṣàrà (xaxará, vassoura de palha com búzios) | azê de palha cobrindo o corpo (hair curves) | o mais difícil do elenco; rosto oculto |
| Oxumaré (Ọ̀ṣùmàrè) | verde e amarelo | a confirmar | arco-íris, serpente | – |

---

## Temporadas 2 e 3: fichas completas (2026-11-06)

Complementa `docs/PERSONAGENS.md` (regra de separação Tripo/Blender, estilo base, corpo base, fluxo de geração e shader do canal valem para tudo aqui). Numeração das fichas continua a da Temporada 1 (0 a 8). Episódios conforme `PAUTA.md` (Ep. 2 a 51).

## Ordem de criação no Tripo

Custo: 70 créditos por modelo (corpo ou animal), 20 por rig (só humanoide), 70 por item. Saldo anotado no CANAL.md: 15.310 (antes disto). Total desta lista: **4.090 créditos** (3.930 das fichas 9 a 33 + 160 das fichas 34 a 36).

| # | Personagem / elemento | 1º episódio | Modelo | Rig | Itens novos (70 cada) | Total |
|---|---|---|---|---|---|---|
| 1 | Oxaguiã (9) | 13 | 70 | 20 | 3 (pilão, mão de pilão, inhame) | 300 |
| 2 | Xangô (10) | 14 | 70 | 20 | 3 (oxê, coroa, pedras de raio) | 300 |
| 3 | Povo de Oyó e figurantes (11) | 14 | 0 (reaproveita os 2 corpos dos humanos de barro) | 0 | 1 (lança curta) | 70 |
| 4 | Oraniã (12) | 15 (só citado; aparece no 47) | 70 | 20 | 1 (espada) | 160 |
| 5 | Oyá / Iansã (13) | 16 | 70 | 20 | 2 (alfanje, eruexim) | 230 |
| 6 | Búfalo (14) | 17 | 70 | 0 (rig no Blender) | 0 | 70 |
| 7 | Obá (15) | 19 | 70 | 20 | 1 (escudo) | 160 |
| 8 | Oxum (16) | 19 | 70 | 20 | 4 (abebé, pulseiras, adé, pote de mel) | 370 |
| 9 | Oxalufã (17) | 21 | 0 (reaproveita o Obatalá) | 0 | 0 | 0 |
| 10 | Iemanjá (18) | 24 | 70 | 20 | 2 (abebé prateado, pote de barro) | 230 |
| 11 | Oxóssi (19) | 28 (de relance; principal no 32) | 70 | 20 | 4 (arco, flecha, eruquerê, capanga) | 370 |
| 12 | Logunedé (20) | 29 | 70 | 20 | 1 (peixe) | 160 |
| 13 | Oxumaré (21) | 30 | 70 | 20 | 0 | 90 |
| 14 | Serpente do Oxumaré (22) | 30 | 70 | 0 (rig no Blender) | 0 | 70 |
| 15 | Pássaro gigante (23) | 32 | 70 | 0 (rig no Blender) | 0 | 70 |
| 16 | Ossaim (24) | 34 | 70 | 20 | 2 (cajado, cesto de folhas) | 230 |
| 17 | Euá (25) | 37 (pode aparecer no 36) | 70 | 20 | 0 | 90 |
| 18 | Omolu / Obaluaê (26) | 38 | 70 | 20 | 1 (xaxará) | 160 |
| 19 | Iroko (27) | 41 | 70 | 0 | 0 | 70 |
| 20 | Ibejis (28) | 42 | 70 (1 corpo de criança, duplicado) | 20 | 1 (tambor) | 160 |
| 21 | Iku (29) | 42 | 70 | 20 | 0 | 90 |
| 22 | Olokun (30) | 45 | 70 | 20 | 1 (coroa de conchas) | 160 |
| 23 | Camaleão (31) | 46 (opcional no 3) | 70 | 0 (rig no Blender) | 0 | 70 |
| 24 | Ajalá (32) | 49 | 70 | 20 | 1 (orí, cabeça de barro) | 160 |
| 25 | Aganju (33) | 51 | 70 | 20 | 0 | 90 |
| 26 | Larô (34) | 27 | 70 | 20 | 0 | 90 |
| 27 | Mãe de Xangô (35) | 15 | 0 (reaproveita o corpo feminino dos humanos de barro) | 0 | 0 | 0 |
| 28 | Cavalo de Xangô (36) | 21 | 70 | 0 (rig no Blender) | 0 | 70 |

Observações de gasto:
- Gastar o corpo e o rig quando o personagem entra no roteiro; os itens só quando a cena pede (Oxóssi: corpo no 28, itens no 32).
- Oraniã: se o Ep. 15 só citar o nome na narração, criar no Ep. 47.
- Reaproveitamentos que valem créditos: Oxalufã = Obatalá (0); Ibejis e infância de Xangô = mesmo corpo de criança; Logunedé reusa o arco do Oxóssi e o abebé da Oxum, reduzidos no Blender; Obá usa a coroa do Xangô; Ajalá reusa o pote da Iemanjá recolorido; Oxalufã reusa opaxorô e cabaça do Obatalá.
- Animais e a árvore não entram no rig automático do Tripo (é só para humanoide): rig simples no Blender.
- Quando a imagem inicial do GPT Image 2.5 sair grátis (promoção), a geração do corpo não gasta créditos extras de imagem.

## Convenções destas fichas

- **Prompt do corpo base:** `descrição` + corpo base + estilo base (as duas frases fixas de `PERSONAGENS.md`, coladas no fim, como nas fichas da T1).
- **Prompt de item:** a descrição abaixo, precedida de "Single isolated prop, front view, centered", terminada em "No hands, no person, no text" + estilo base (9:16 para objeto alto, 1:1 para o resto).
- **Fontes:** só cito livro e capítulo quando tenho certeza do assunto; páginas ficam "a conferir". Prandi e Verger só como referência de enredo: recontar com palavras próprias.
- **Ossos:** `mixamorig:RightHand`, `mixamorig:LeftHand`, `mixamorig:Head`, `mixamorig:Spine2`.
- **Regras de respeito que valem para todas as fichas:** sem imagem de santo católico; sem caricatura; Exu nunca como diabo; nenhum objeto de assentamento ou ritual em uso (nada de arranjo de peças, oferenda, vasilha de fundamento, pano amarrado em árvore, pintura de efun, jogo de búzios ou de Ifá); nada de dança ritual (movimento de ação sim, coreografia de rito não); violência sem sangue e sem detalhe gráfico.

---

## Temporada 2: fichas

### 9. Oxaguiã (Ọ̀ṣọ́ọ̀guiyán / Òṣàgiyán)
- **Papel:** o Oxalá jovem e guerreiro, inventor do pilão para amassar o inhame. Ep. 13 (Origens). Pode aparecer de relance em cenas de disputa da saga.
- **Fontes:** a invenção do pilão é itã recolhido por Prandi e Verger (só referência, a conferir). Em Ellis (1894) e Johnson (1921) o nome Orisala/Obatala aparece como figura única, sem esta separação: dizer "na tradição, Oxalá tem formas jovem e velha". Páginas a conferir.
- **Aparência:** homem jovem, porte de guerreiro, mais ágil e vivo que o Obatalá. Cabelo curto preto, rosto sereno e decidido, com as mesmas linhas verticais finas de Ifé, discretas. É o mesmo orixá em outra idade: o branco é igual, a postura é de quem corre.
- **Cores:** branco marfim, com um toque de azul-claro (proposta). Metal: prata.
- **Corpo base (Tripo):** `full body, young strong West African warrior man, dark brown skin, athletic and agile build, short black hair, serene determined face with faint fine vertical lines like Ife bronze heads` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Pilão:** tronco grosso de madeira escavado em cima, peça de cena (chão). `tall wooden mortar carved from a thick tree trunk, hollow top, worn smooth` (sem ponto de pega; fica no chão).
  - **Mão de pilão:** haste longa de madeira com extremidades arredondadas. Pega: as duas mãos, centro da haste (origem no meio; no Blender, Child Of na mão direita e IK na esquerda, ou só na direita). `long wooden pestle, thick rounded ends, smooth hand-worn wood`
  - **Inhame:** tubérculo grande, casca marrom áspera. Um modelo, duplicado no Blender. `large yam tuber, rough brown skin, elongated shape`
- **Blender:** tecido: saia curta e faixa no ombro, marfim; fios: nenhum; pele: decal das linhas de Ifé (mesmo do Obatalá); efeitos: poeira branca do inhame esmagado, brilho de prata leve.
- **Atuação:** rápido, braços fortes; golpe vertical com a mão de pilão; ergue o inhame; sorriso de quem descobriu algo.
- **Evitar:** barba e cabelo brancos (isso é o Obatalá velho); túnica de Jesus; auréola; espada medieval; cena de "preparar comida" como rito.

### 10. Xangô (Ṣàngó)
- **Papel:** alafim (rei) de Oyó, senhor da justiça e do trovão. Ep. 14 (Parte 8), 15 (Origens), 16, 18, 19, 20, 22; rival de Ogum. Na Parte 20 testa o raio e o fogo atinge o palácio.
- **Fontes:** Johnson (1921): Xangô filho de Oraniã, rei de Oyó (a conferir se a mãe é Torosi, de origem nupe, e as páginas). Ellis (1894), capítulo de Shango (a conferir páginas). "Obá Kossô" (o rei não se enforcou) é leitura corrente: contar só a frase, sem descrever. Marcas faciais de Oyó: a conferir em Johnson antes de fazer o decal.
- **Aparência:** homem adulto, uns 35 anos, forte, peito largo, olhar intenso de quem decide e não treme. Cabelo trançado em tranças curtas presas para trás (a conferir; no corpo base fica curto). Marcas faciais de Oyó em decal.
- **Cores:** vermelho e branco, cobre e bronze.
- **Corpo base (Tripo):** `full body, adult West African king in his thirties, dark brown skin, powerful athletic build, broad chest, short cropped hair, strong jaw, intense proud gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Oṣé (oxê):** machado de duas lâminas espelhadas em haste curta. Pega: mão direita, no cabo, abaixo das lâminas. `double-headed ax with two mirrored wedge-shaped blades on a short carved wooden shaft, copper-bronze blades`
  - **Adé (coroa):** coroa cônica de contas vermelhas e brancas com detalhes de cobre (a franja de contas é no Blender). Pega: osso `mixamorig:Head`. `conical Yoruba beaded crown, red and white beads, copper details, no fringe`
  - **Pedras de raio (edùn àrá):** três pedras escuras e polidas, em forma de cunha. Só como pedra que o raio deixa no chão depois de cair, nunca em arranjo, vasilha ou altar. `three smooth dark polished wedge-shaped stones, glossy black, single group`
- **Blender:** tecido: pano vermelho e branco na cintura, capa curta nas costas; fios: franja de contas da coroa, tranças (hair curves); pele: marcas de Oyó e pequenos cortes de guerra; efeitos: raio (curva emissiva com ruído), faísca, fogo no palácio (partículas, sem neblina volumétrica), brilho do cobre.
- **Atuação:** postura de rei, queixo erguido; gestos de decisão; ergue o oxê e o raio responde; olha o palácio queimar e baixa o machado. Duelo com Ogum: golpes secos, sem sangue.
- **Evitar:** São Jerônimo (túnica, leão, livro); fogo saindo da boca como monstro; cara de vilão; sangue; trono ocidental com almofada.

### 11. Povo de Oyó e figurantes
- **Papel:** gente do reino de Oyó e figurantes de outras cenas: Ep. 12 (humanos que tocam o céu), 14 e 16 a 22 (corte e povo de Oyó), 28 (reunião), 44 (os dois amigos), 48 (filhos de Oduduwa) e 50 (amigos que escolhem a cabeça).
- **Fontes:** nada específico; vestimenta pela tradição geral iorubá (Johnson descreve trajes de forma esparsa, a conferir).
- **Aparência:** variar idade e porte. Homens, mulheres, idosos, guardas. Dignos, nunca "tribais" de filme antigo.
- **Cores (proposta):** algodão cru `#D8C7A3`, ocre `#B88A4E`, índigo desbotado `#3C5A6B` (diferente do azul-escuro do Ogum), terra `#7A5A3A`. Nada de vermelho puro, que é do Xangô.
- **Corpo base (Tripo):** reaproveitar os 2 corpos dos humanos de barro (homem e mulher). Para criança, usar o corpo do Ibeji. Nenhum modelo novo, para poupar créditos e RAM.
- **Itens separados (Tripo):**
  - **Lança curta de guarda:** haste de madeira, ponta de ferro simples. Pega: mão direita, a um terço da haste. `short spear, plain wooden shaft, simple iron leaf-shaped head`
- **Blender:** variação por cena: escala do corpo (0,92 a 1,08), cor e dobra do pano (tecido), cabelo e tranças (hair curves), tom de pele no shader. Panos em tecido com simulação só nos figurantes de primeiro plano; ao fundo, malha parada com vento no shader.
- **Atuação:** multidão que olha para cima, recua, reage ao raio; grupos de 3 a 5 por plano; cabeças viradas para o mesmo ponto.
- **Evitar:** aparência de multidão idêntica; cocares e adereços de outras culturas; roupas coloridas demais que roubem a cor do orixá do plano.

### 12. Oraniã (Ọ̀rànmíyàn / Oranyan)
- **Papel:** príncipe guerreiro, filho de Oduduwa, fundador de Oyó e pai de Xangô. Ep. 47 (Origens), 48; citado no Ep. 15.
- **Fontes:** Johnson (1921): Oranyan, filho de Oduduwa, funda Oyó (a conferir páginas e detalhes do episódio da serpente/estaca, que não usaremos). Ellis (1894): a conferir.
- **Aparência:** homem jovem, magro e forte, porte de príncipe viajante. Cabeça raspada, rosto com linhas de Ifé como o pai, mais suaves que as do Oduduwa.
- **Cores (proposta):** terracota escurecida `#8E4A2F` e branco `#EFE6D8` (herança do Oduduwa); metal bronze.
- **Corpo base (Tripo):** `full body, young adult West African prince-warrior, dark brown skin, lean strong build, shaved head, regal calm face with fine vertical lines like Ife bronze heads` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Espada curta:** lâmina larga de ferro, bainha separada no Blender. Pega: mão direita, empunhadura. `short broad iron sword, hand-forged blade, wooden grip with brass pommel` (a conferir se a fonte dá uma arma específica).
  - **Adé:** reaproveitar a coroa do Oduduwa, menor, sem véu.
- **Blender:** tecido: capa de viagem terracota, faixa na cintura; fios: franja curta da coroa; pele: decal de linhas de Ifé; efeitos: poeira de estrada, luz baixa de fim de tarde.
- **Atuação:** passo de viajante; para e olha o horizonte antes de fundar a cidade; gesto de apontar o chão.
- **Evitar:** armadura medieval; duelo sangrento; cena de enterro; tratá-lo como o próprio Oduduwa (é o filho, mais jovem).

### 13. Oyá / Iansã (Ọya)
- **Papel:** senhora do vento e do raio, mulher-búfalo, esposa de Ogum e depois de Xangô, dona do rio Níger. Ep. 16 (Parte 9), 17 (Origens), 18, 36 (Parte 19, o vento que espalha as folhas), 40 (Parte 21, o vento que revela Omolu).
- **Fontes:** Johnson (1921) trata Oya como esposa de Xangô e como rio (a conferir páginas); Ellis (1894), capítulo de Oya (a conferir). A mulher-búfalo que tira a pele e o filho de nove (Iansã) são enredo de Prandi/Verger: só recontar, a conferir.
- **Aparência:** mulher alta, forte, olhar decidido, queixo firme. Cabelo curto no corpo base; ojá (pano de cabeça) em tecido.
- **Cores:** vermelho-coral `#C8442F` e marrom `#6B3A2A`; cobre.
- **Corpo base (Tripo):** `full body, tall powerful adult West African woman, dark brown skin, athletic build, short hair, fierce determined gaze, strong jaw` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Alfanje:** espada curva de lâmina larga. Pega: mão direita, punho. `curved single-edged scimitar, copper-colored blade, dark wooden grip`
  - **Eruexim (espanta-mosca):** só o cabo ornado; o rabo de cavalo é do Blender. Pega: mão esquerda, na base do cabo. `short ornamental handle of dark wood wrapped with copper wire and brown leather, flared top`
- **Blender:** tecido: saia coral e marrom, ojá, capa que o vento levanta; fios: rabo do eruexim e franja (hair curves); pele: decal de textura; efeitos: vento (partículas de folha e poeira em espiral), raios em curva emissiva, mãos com faíscas. O vento é o personagem: uma pitada de movimento em tudo ao redor.
- **Atuação:** passos largos, giro com o pano; sopra e o mundo se mexe; Ep. 17: sai da pele de búfalo (ver Búfalo) e fica de pé, em silêncio.
- **Evitar:** Santa Bárbara (coroa de torre, taça, palma do martírio, vestido europeu); roupa sexualizada; cara de fúria permanente; chifres de demônio (o búfalo tem chifres, a mulher não).

### 14. Búfalo (efọ́n)
- **Papel:** a forma animal de Oyá. Ep. 17 (Origens), com Oyá; Ep. 16 opcional.
- **Fontes:** Prandi/Verger, itã da mulher-búfalo (a conferir). Johnson e Ellis: a conferir.
- **Aparência:** búfalo-da-floresta africano, mais compacto e avermelhado que o búfalo-cafre. Corpo pesado, chifres curtos e curvados para trás, olhar calmo (é uma mulher, não uma fera).
- **Cores:** pelagem marrom-avermelhada, puxando ao `#6B3A2A`; reflexos coral `#C8442F` no pelo ao sol.
- **Tripo (sem rig):** `stylized African forest buffalo, reddish-brown coat, short curved horns sweeping back, heavy compact body, calm powerful posture, standing on four legs, front three-quarter view` + estilo base
- **Pele (Ep. 17):** feita no Blender: duplicar a malha do búfalo, esvaziar e achatar sobre o chão, simular como tecido (se não ficar bom, gerar item extra "pele de búfalo estendida", +70).
- **Blender:** rig de quadrúpede simples (ossos de espinha, 4 patas, cabeça, cauda); pelo: hair curves curtos só na cabeça e no dorso, o resto textura; efeitos: poeira de passo e vento; olhos com brilho pequeno.
- **Atuação:** caminhar pesado e lento; erguer a cabeça ao vento; deitar a pele no chão (Ep. 17).
- **Evitar:** boi de rodeio, olhos vermelhos, aparência de monstro; tourada.

### 15. Obá (Ọbà)
- **Papel:** guerreira, uma das esposas de Xangô; vira o rio Obá. Ep. 19 (Origens, "Obá e a coroa de Xangô"), 22.
- **Fontes:** Johnson (1921) cita Oba entre as esposas de Xangô (a conferir). O itã da orelha com Oxum é de Prandi/Verger (recontar, a conferir). Contar sem crueldade gráfica: nunca mostrar corte nem o prato; mostrar só o ojá cobrindo a lateral da cabeça e o olhar de decepção.
- **Aparência:** mulher forte, ombros de guerreira, cabelo curto, olhar firme e orgulhoso. Ojá cobre a orelha em todo o episódio.
- **Cores:** a confirmar na fonte; proposta vinho-rosado `#A8324A` e creme `#F1D9C4`; metal cobre.
- **Corpo base (Tripo):** `full body, strong adult West African woman warrior, dark brown skin, muscular shoulders and arms, short cropped hair, steady stern gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Escudo redondo de couro** (a conferir se a fonte dá escudo): `round leather war shield, wooden rim, iron boss in the center, no emblems`. Pega: mão esquerda, alça interna (origem na alça).
  - **Coroa do Xangô:** reaproveitar a adé do Xangô (Ep. 19).
- **Blender:** tecido: ojá, saia vinho com faixa; fios: nenhum; pele: decal de cicatrizes leves; efeitos: no fim, o corpo se desfaz em água corrente (shader de água no chão, sem simulação de fluido por causa da RAM).
- **Atuação:** postura reta, tom de dignidade; vira o rosto sem mostrar a orelha; caminha até o rio e a água a recebe.
- **Evitar:** qualquer enquadramento da orelha, faca, sangue, panela; retratar como ingênua ou boba; figurino europeu.

### 16. Oxum (Ọ̀ṣun)
- **Papel:** senhora do rio e do ouro, mãe das águas doces. Ep. 19 (itã da orelha), 26 (Parte 14, o mel que traz Ogum de volta), 27 (Origens), 28 (Parte 15, a reunião), 29, 43; fundação de Oxogbô (Larô).
- **Fontes:** Johnson (1921) e Ellis (1894), capítulo de Oshun (a conferir páginas). O mel e a reunião dos orixás são enredo de Prandi/Verger (só recontar, a conferir).
- **Aparência:** mulher jovem, graciosa, esbelta, sorriso suave, olhar quente. Cabelo preso rente à cabeça no corpo base; tranças no Blender.
- **Cores:** amarelo-ouro `#E8B422` e creme `#FFF1B8`; ouro e latão.
- **Corpo base (Tripo):** `full body, graceful young adult West African woman, dark brown skin, slender and elegant, soft smile, bright warm eyes, hair tied back close to the head` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Abẹ̀bẹ̀ (abebé) dourado:** leque-espelho redondo de latão com moldura trabalhada. Pega: mão direita, cabo. `round golden brass hand mirror fan with ornate rim and short handle`
  - **Pulseiras de latão:** pilha de aros finos lisos, um modelo espelhado nos dois punhos. Pega: osso `mixamorig:LeftHand`/`RightHand` (punho). `stack of thin brass bangles, smooth, joined as one piece`
  - **Adé (coroa):** coroa baixa dourada; a franja de contas é no Blender. Pega: osso `mixamorig:Head`. `small golden crown with beaded tassels removed, polished brass`
  - **Pote de mel** (Ep. 26): `small round clay honey pot with a wooden lid, drip of honey on the rim`. Pega: mão esquerda. Só como objeto de história, nunca como oferenda arrumada.
- **Blender:** tecido: saia e pano amarelo-ouro; fios: franja de contas da coroa, tranças; pele: brilho dourado leve (decal de brilho); efeitos: rio (plano de água com shader), reflexos do abebé, mel escorrendo (shape keys, sem fluido).
- **Atuação:** gestos suaves e firmes; ela convida, canta e oferece com a mão estendida; olha-se no abebé e sorri; nos conflitos (Ep. 28) não levanta a voz, apenas não se move.
- **Evitar:** sensualização; vaidade como caricatura; Nossa Senhora (coroa de estrelas, manto azul); banhos, flores e oferendas no rio; dança de rito.

### 17. Oxalufã (Òṣàlúfọ́n)
- **Papel:** o Oxalá velho que viaja a Oyó, é confundido com ladrão e preso por Xangô; sete anos de seca e doença até a libertação. Ep. 21 (Parte 1), 23 (Parte 2).
- **Fontes:** o itã aparece em Prandi/Verger (a conferir). Johnson e Ellis tratam Orisala como figura única (a conferir páginas).
- **Reaproveitar do Obatalá:** o modelo e o rig inteiros (nada de créditos), o opaxorô, a cabaça (para a água), a função `vestir` do `montar_obatala.py` (blusa, saia, manto, fio de contas), o decal das linhas de Ifé.
- **O que muda (Blender, sem Tripo):** postura mais curvada que a do Obatalá (pose, ombros caídos, passo curto, apoio no cajado), barba e cabelo mais longos (hair curves sobre o modelo), pano com poeira e remendos limpos (textura mais gasta, sem rasgos), rosto mais cansado e suave.
- **Cores:** marfim `#F3EEE3` e prata `#C9CED6`, como o Obatalá (mesma linha da bíblia). Na prisão, a luz fica cinza-azulada; ele continua branco.
- **Itens separados:** nenhum novo. Cenário (Blender): cela de pau e barro, corrente (curva com elos), porta de madeira; nada de tronco de castigo.
- **Atuação:** passos lentos, apoio no cajado; ao ser preso, não reage com raiva, apenas sustenta o olhar; quando Xangô o liberta, ele ergue a mão aberta, sem pressa.
- **Evitar:** parecer Jesus (cabelo repartido, barba bipartida, coroa de espinhos, halo, pregos, cruz); violência; imagem de castigo corporal; aspecto miserável ou humilhado demais; pose de oração.

### 18. Iemanjá (Yemọja)
- **Papel:** mãe das águas, de cujo corpo nascem os rios; cria Omolu. Ep. 24 (Parte 13), 25 (Origens), 39, 45 (ligação com Olokun).
- **Fontes:** Ellis (1894), capítulo de Yemoja (a conferir páginas); omitir tudo que for sexual ou violento da versão dele. Rio Ogum e o pote: Prandi/Verger (recontar, a conferir). Johnson: a conferir.
- **Aparência:** mulher madura, forte e acolhedora, corpo cheio e firme, olhar profundo e calmo. Cabelo preso no corpo base.
- **Cores:** azul-claro `#8FC3E6`, branco `#FFFFFF`; prata.
- **Corpo base (Tripo):** `full body, dignified mature West African woman, dark brown skin, full motherly figure, strong and calm, hair tied back, serene deep gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Abẹ̀bẹ̀ prateado:** leque-espelho redondo de prata com moldura de ondas e peixes estilizados. Pega: mão direita, cabo. `round silver hand mirror fan with wave pattern rim and short handle`
  - **Pote de barro** (Ep. 25): `large round clay water pot with narrow neck and two small handles, hand-painted blue bands`. Pega: mão esquerda ou abraçado ao peito; no Blender, se quebra em pedaços (Cell Fracture) e a água corre (plano animado).
- **Blender:** tecido: vestido azul-claro e branco com pano amplo; véu de água (plano com shader, translúcido); fios: cabelo longo preso (tranças); efeitos: ondas, espuma, luar na água, gotas; rio nascendo do pote (plano com deslocamento animado, sem simulação de fluido).
- **Atuação:** movimentos amplos e lentos, como a maré; abraço de mãe; corrida decidida com o pote no Ep. 25.
- **Evitar:** sereia (cauda de peixe); Nossa Senhora dos Navegantes (manto azul, coroa de estrelas, criança no colo); rosa branca e barquinho de oferenda; pele clara; cena sexual ou violenta de Ellis.

### 19. Oxóssi (Ọ̀ṣọ́ọ̀sì / Odé)
- **Papel:** o caçador de uma flecha só; irmão de Ogum; rei de Ketu; pai de Logunedé. Ep. 28 (de relance), 29, 32 (Parte 17, o pássaro gigante), 33 (Origens).
- **Fontes:** Ellis (1894), capítulo de Oshosi (a conferir páginas). O pássaro gigante e a flecha única são enredo de Prandi/Verger (recontar sem a parte das feiticeiras Iyami; a conferir). Johnson: a conferir.
- **Aparência:** homem esguio, alto, olhar atento; músculos de corredor. Cabelo curto no corpo base.
- **Cores:** azul-turquesa `#1E9AA0` e verde `#2F6B3A`; couro marrom (proposta `#7A5230`).
- **Corpo base (Tripo):** `full body, tall lean agile West African hunter man, dark brown skin, wiry athletic build, short hair, alert focused gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Arco (ofá de caça):** arco de madeira com reforços de metal, como arma de caça em uso, não o ofá estilizado de assentamento. Pega: mão esquerda, no centro. `hunting bow of dark wood with metal reinforcements at the tips, string drawn straight, no ornament sculpture`
  - **Flecha:** uma flecha longa de ponta de ferro, pena na ponta traseira. Pega: mão direita, na haste, perto da cauda (nock). `single long arrow, iron head, feathered tail, front view`
  - **Eruquerê:** cabo de couro e contas azuis; o rabo é do Blender. Pega: mão direita. `short ornamental leather-wrapped handle with turquoise beads, flared top for a horsetail`
  - **Capanga:** bolsa de couro de ombro. Pega: osso `mixamorig:Spine2` (a tira no ombro). `small shoulder leather bag with flap, stitched, cowrie-free`
- **Blender:** tecido: faixa e saia curta de couro e pano verde; fios: rabo do eruquerê, franjas; pele: decal de tinta clara no rosto só se a fonte confirmar (a conferir, não usar por ora); efeitos: mata (cartões de folha com alpha, sem neblina volumétrica), flecha com rastro, folhas que caem.
- **Atuação:** imóvel, olhar, respira, solta; o corpo acompanha a flecha; trote silencioso; para e escuta.
- **Evitar:** São Sebastião (corpo atravessado de flechas, amarrado); caçada cruel (animal ferido); pelo e couro de animal em quantidade; caçador de safári colonial.

### 20. Logunedé (Logunẹ̀dẹ̀)
- **Papel:** filho de Oxum e Oxóssi (Erinlé); vive metade do ano no rio, metade na mata. Ep. 29 (Origens).
- **Fontes:** o mito é de Prandi/Verger (recontar, a conferir). Em Johnson e Ellis o nome não aparece com este enredo (a conferir).
- **Aparência:** jovem adulto de traços suaves e porte ágil, com a elegância da mãe e o passo silencioso do pai. Sem acentuar gênero: nada de figurino que torne isso piada.
- **Cores (proposta):** azul-turquesa suave `#3BB3A8` e dourado `#E8B422`, a mistura das duas linhas (Oxóssi `#1E9AA0` e Oxum `#E8B422`).
- **Corpo base (Tripo):** `full body, graceful young adult West African person, dark brown skin, slender agile build, delicate soft features, short hair, gentle curious expression` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Peixe:** peixe de rio ornamentado, escamas douradas e azuis. `stylized freshwater river fish, golden and turquoise scales, graceful curved body`. Pega: mão direita (segurado pela cauda).
  - **Arco curto:** reaproveitar o arco do Oxóssi, 70% da escala.
  - **Abebé pequeno:** reaproveitar o abebé da Oxum, 70% da escala, dourado.
- **Blender:** tecido: túnica curta em duas faixas (turquesa e ouro); fios: franja nas pulseiras; pele: brilho dourado leve; efeitos: um lado do plano é rio (reflexo de água) e o outro é mata (folhas): ele atravessa a linha.
- **Atuação:** movimentos leves, saltos curtos; cruza a linha entre rio e mata sem hesitar; olha para os dois lados.
- **Evitar:** caricatura de gênero; santo católico associado; sexualização; fantasia de fada.

### 21. Oxumaré (Ọ̀ṣùmàrè)
- **Papel:** o arco-íris e a serpente que leva a água da terra ao Orum e sustenta o mundo. Ep. 30 (Parte 16), 31 (Origens); liga-se a Nanã.
- **Fontes:** Ellis (1894) cita a serpente arco-íris (a conferir); Prandi/Verger para a ligação com Nanã e o transporte da água (a conferir). Johnson: a conferir.
- **Aparência:** pessoa alta, esbelta, serena, postura calma e fluida, olhar luminoso. Cabelo preso no corpo base. Não explicar nem mostrar a alternância de gênero da tradição; deixar o personagem sem rótulo.
- **Cores:** verde `#2E8B57` e amarelo `#F2C230`. **Arco-íris (cenário e efeitos, proposta):** vermelho `#D93A3A`, laranja `#F08A24`, amarelo `#F2C230`, verde `#2E8B57`, azul `#2F7FC1`, anil `#4B4BA8`, violeta `#8B55B8`.
- **Corpo base (Tripo):** `full body, tall slender serene West African person, dark brown skin, calm graceful posture, hair tied up, gentle luminous gaze` + corpo base + estilo base
- **Itens separados (Tripo):** nenhum. A serpente é ficha própria (próxima).
- **Blender:** tecido: pano verde e amarelo em camadas, longo, com movimento de água; fios: cabelo preso; pele: luz de arco-íris leve na pele; efeitos: arco-íris (arco de gradiente emissivo, em curva, atravessando o céu), bruma de gotas (cartões com alpha), gotas de chuva em partículas.
- **Atuação:** movimento sempre contínuo, sem cortes bruscos; transforma-se em serpente em dissolve; sobe e dá a volta ao mundo.
- **Evitar:** serpente como símbolo do mal ou da Bíblia (Éden); bandeira do orgulho como referência de figurino; tom de transformação cômica.

### 22. Serpente do Oxumaré
- **Papel:** forma de serpente do Oxumaré, enrolada, que sustenta o mundo e leva a água ao Orum. Ep. 30, 31.
- **Fontes:** as mesmas do Oxumaré (a conferir).
- **Aparência:** serpente grande, nobre, de escamas lisas em faixas verdes e amarelas, olhar tranquilo, sem presas à mostra.
- **Cores:** verde `#2E8B57` e amarelo `#F2C230`; reflexos do arco-íris nas escamas (shader).
- **Tripo (sem rig):** `stylized large serpent coiled in loose loops, smooth scales with green and golden yellow bands, calm noble head, no visible fangs, front three-quarter view` + estilo base
- **Blender:** rig de curva (spline IK ou Bezier com ossos em cadeia); escala enorme; escamas por textura (sem geometria); brilho em faixa no shader; água subindo em cartões com alpha; arco-íris saindo da cauda.
- **Atuação:** desliza em ondas lentas; enrola-se em círculo ao redor do mundo; sobe ao céu.
- **Evitar:** presas e língua dupla agressiva; olhos vermelhos; ar de cobra do mal; escala pequena demais (precisa parecer cósmica).

### 23. Pássaro gigante
- **Papel:** ave gigante que ameaça a festa do rei; Oxóssi a derruba com uma flecha. Ep. 32 (Parte 17).
- **Fontes:** Prandi/Verger (a conferir). Nunca usar a parte das feiticeiras Iyami; o pássaro é só um perigo da natureza.
- **Aparência:** ave de envergadura imensa, plumagem cinza-azulada escura com reflexos, bico forte e curvo, olhar que mede. Sinistra por escala e sombra, não por monstruosidade. Silhueta clara, de longe parece uma grande ave de rapina.
- **Cores (proposta):** cinza-azulado `#4A5568`, reflexo `#8EA6B8`, bico `#C9A66B`.
- **Tripo (sem rig):** `stylized giant bird of prey with enormous wings spread, dark blue-grey feathers, strong curved beak, sharp watchful eyes, front three-quarter view` + estilo base
- **Blender:** rig simples de ave (asa em 3 ossos de cada lado, cauda em leque, pescoço em 3); penas em textura com cartões nas bordas das asas; efeitos: sombra enorme no chão, vento nas folhas e na poeira, poeira no pouso; cai com queda leve, sem sangue.
- **Atuação:** voo circular, mergulho de ameaça, bater de asas pesado; queda lenta no fim.
- **Evitar:** olhos vermelhos brilhando; garras de demônio; morte gráfica; ligação visual com bruxaria.

### 24. Ossaim (Ọ̀sanyìn)
- **Papel:** guardião das folhas e do poder de cada uma; os orixás reclamam e o vento de Oyá as espalha. Ep. 34 (Parte 18), 35 (Origens), 36.
- **Fontes:** Ellis (1894), capítulo de Osanyin (a conferir); a ideia de que não cortava as folhas e a história da cabaça aberta são de Prandi/Verger (recontar, sem receita de uso). Johnson: a conferir.
- **Aparência:** homem esguio de meia-idade, sereno, olhar atento. Uma perna só e um olho só na tradição: tratar com dignidade, nunca como piada. No Blender: uma perna dobrada e escondida sob o pano, apoio no cajado; um olho fechado em repouso (decal de pálpebra).
- **Cores (proposta):** verde-mata `#5A9A3C` e creme `#EDE8D6`; madeira escura nos objetos. A bíblia do canal já tem verde para o Oxóssi (`#2F6B3A`); aqui o verde é mais claro, de folha viva.
- **Corpo base (Tripo):** `full body, lean middle-aged West African man, dark brown skin, wiry build, long thick locs tied back, calm attentive gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Cajado de madeira:** bastão simples e alto, de galho torto, com um pássaro pequeno de madeira no topo (como figura natural, não o ferro de assentamento). Pega: mão direita, metade da altura. `tall rough wooden staff from a crooked branch, small carved bird figure on top`
  - **Cesto de folhas:** cesto trançado de palha com alça. Pega: mão esquerda, alça. `woven palm-fiber basket with a handle, empty`
  - **Folhas:** feitas no Blender (cartões com alpha e partículas), não no Tripo.
- **Blender:** tecido: pano verde e creme por cima do ombro; fios: cabelo longo preso, tiras de folha; pele: decal de pálpebra fechada num olho; efeitos: folhas flutuando em torno das mãos, brilho verde suave, vento (sopro de Oyá) que dispersa as folhas.
- **Atuação:** movimentos pequenos e precisos; apoia-se no cajado; olha cada folha antes de tocar; no vento, abre os braços e deixa ir.
- **Evitar:** transformar a deficiência em caricatura ou assustar; receitas de erva ou "fundamento"; ferro de assentamento com lanças; São Benedito/Roque.

### 25. Euá (Ewá)
- **Papel:** senhora da névoa, do horizonte e das transformações. Ep. 37 (Origens); pode aparecer no Ep. 36.
- **Fontes:** Prandi/Verger (a conferir). Johnson e Ellis: a conferir (Ellis cita Ewá com pouca extensão, a conferir).
- **Aparência:** mulher alta, esguia, de pescoço longo e olhar distante, como quem enxerga além do horizonte. Cabelo preso no corpo base.
- **Cores (proposta):** rosa-avermelhado `#C9566F` e névoa `#E8E4EE`; metal prata fosco. A confirmar na tradição (o candomblé costuma dar vermelho, rosa e amarelo).
- **Corpo base (Tripo):** `full body, tall slender graceful West African woman, dark brown skin, long neck, dreamy distant gaze, hair tied up` + corpo base + estilo base
- **Itens separados (Tripo):** nenhum. Névoa e véu no Blender.
- **Blender:** tecido: véu longo e translúcido rosado com saia em camadas; fios: cabelo longo solto na névoa; pele: brilho de aquarela leve; efeitos: névoa em cartões com alpha (não usar neblina volumétrica do Eevee, que apaga o céu), horizonte em gradiente, transformação por dissolve de material (muda de cor e forma).
- **Atuação:** parada, quase sem mover; o corpo se dissolve e reaparece em outro ponto; olhar ao longe.
- **Evitar:** fantasma ou assombração; Nossa Senhora das Neves; sexualização; véu de noiva europeu.

### 26. Omolu / Obaluaê (Ọbalúayé)
- **Papel:** orixá da cura, coberto de palha; criado por Iemanjá; o sol aparece sob a palha. Ep. 38 (Parte 20), 39 (Origens), 40 (Parte 21).
- **Fontes:** Prandi/Verger para o abandono por Nanã, a criação por Iemanjá e a festa (recontar, a conferir); Ellis (1894) trata Obaluaiye brevemente (a conferir). Johnson: a conferir.
- **Aparência:** homem adulto de ombros caídos, passo de quem carrega um peso. O **rosto nunca aparece**: o azê (palha) o cobre do alto da cabeça ao peito. As marcas na pele são discretas, em manchas escuras e pequenos pontos, **sem pus, sem feridas abertas e sem close**. A vergonha vem do olhar baixo e do corpo recolhido, não do repulsivo.
- **Cores:** palha `#C9A66B`, preto `#1B1B1B` e vermelho `#A3242A`.
- **Corpo base (Tripo):** `full body, adult West African man, dark brown skin, medium lean build, slightly bowed shoulders, gentle tired eyes, short hair` + corpo base + estilo base (o rosto fica sob a palha; mesmo assim vale gerar um rosto neutro).
- **Itens separados (Tripo):**
  - **Xaxará (ṣàṣàrà):** feixe de nervuras de palmeira em forma de vassoura curta, enfeitado com contas pretas e vermelhas (búzios só se a cena pedir; sem arranjo). Pega: mão direita, centro do cabo. `short palm-rib broom bundle bound together, small black and red beads tied on, hand-made`
- **Blender:** tecido: saia de palha por baixo do azê e pano preto na cintura; fios: o **azê** (franja de palha densa em hair curves, do topo da cabeça aos pés, com simulação de vento, é o maior desafio do elenco); pele: decal de manchas leves nos braços e no peito, só visíveis quando a palha se abre; efeitos: o brilho de sol sob a palha (Ep. 40: luz emissiva dourada saindo por baixo, raios de luz em cartões), poeira quente.
- **Atuação:** entra devagar, hesita na porta, cabeça baixa; o vento levanta a palha e a luz sai; ao fim, ergue a cabeça, ainda coberta, e a festa para para olhar.
- **Evitar:** São Lázaro (cachorros, muletas, feridas); mostrar o rosto; feridas, pus, close em pele; imagem de doença como castigo ou nojo; pipoca ou cena de rito; fantasia de monstro de palha.

### 27. Iroko (Ìrókò)
- **Papel:** a árvore do tempo, por onde os orixás desceram. Ep. 41 (Origens).
- **Fontes:** Prandi/Verger (a conferir); Johnson e Ellis tratam o Iroko como árvore sagrada (a conferir). Evitar a parte do rito (pano branco amarrado, oferenda).
- **Aparência:** árvore imensa de tronco largo e raízes tabulares, copa alta e densa, casca clara e sulcada, folhas largas verdes. É a espécie Milicia excelsa, a "teca africana". Não tem rosto nem olhos.
- **Cores (proposta):** tronco `#8A7A64` (casca clara acinzentada), folhas `#4F7F3A`, luz dourada `#FFE6A3`. No Orum, a copa pega o dourado de Olodumarê.
- **Tripo (sem rig):** `stylized giant tropical hardwood tree, massive buttress roots, wide light-grey fissured trunk, tall dense dark-green canopy, front view` + estilo base
- **Blender:** tronco do Tripo; folhagem extra em cartões com alpha e partículas de folha (geometry nodes), balanço no shader; luz do alto em raios, vaga-lumes dourados, anéis de tronco em corte numa cena de "tempo"; linhas de luz descendo do céu pelo tronco (os orixás descendo).
- **Atuação:** quase imóvel; balança nas rajadas; as folhas mudam de estação (verde, dourado, verde) para sugerir o tempo.
- **Evitar:** pano branco amarrado no tronco; casa mal-assombrada, rosto na casca; oferenda ou vela ao pé; árvore de filme de terror.

### 28. Ibejis (Ìbejì)
- **Papel:** os gêmeos sagrados; enganam a Morte com o tambor que nunca para; protetores das crianças. Ep. 42 (Parte 22), 43 (Origens).
- **Fontes:** Ellis (1894) tem seção sobre Ibeji (a conferir páginas); Johnson fala dos gêmeos na vida iorubá (a conferir); o itã com Iku é de Prandi/Verger (a conferir). A paternidade (Xangô com Oxum ou Oyá) muda conforme a versão: escolher uma e dizer que há outras.
- **Aparência:** duas crianças de uns 8 anos, mesmo rosto e corpo (são gêmeos), olhos vivos, sorriso aberto. Um modelo duplicado; no Blender diferem em cor do pano e no jeito de cortar o cabelo.
- **Cores (proposta, a conferir):** rosa `#EDA6BF` e azul `#4F86C6`. O azul é mais forte que o da Iemanjá (`#8FC3E6`) para não confundir.
- **Corpo base (Tripo):** `full body, West African child about eight years old, dark brown skin, slim, short hair, cheerful bright eyes` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Tambor pequeno:** tambor de mão em forma de ampulheta, pele esticada e cordas laterais. Pega: sob o braço esquerdo (origem na alça, osso `mixamorig:LeftArm`), toca com a mão direita; não é tambor de rito. `small hourglass-shaped hand drum with stretched skin and side cords, plain carved wood`
- **Blender:** tecido: calção e pano de ombro, rosa e azul; fios: tranças curtas; pele: pintura de criança só em textura; efeitos: som do tambor em círculos de luz que se expandem, notas douradas; sombra fria de Iku diante deles.
- **Atuação:** pulinhos, riso, olham um para o outro e voltam a tocar; um cansa e o outro assume; sem medo da Morte, só jogo.
- **Evitar:** Cosme e Damião (aura, vestes europeias, bandeja de doces/caruru); infantilização grotesca; vestir como adulto; susto.

### 29. Iku (Ikú, a Morte)
- **Papel:** a Morte; leva as pessoas antes da hora e é enganada pelos gêmeos. Ep. 42 (Parte 22).
- **Fontes:** Prandi/Verger (a conferir); Ellis e Johnson mencionam Iku (a conferir). Sem tom mórbido: ela é uma força do mundo, não uma vilã.
- **Aparência:** silhueta alta e fina de sombra fria. Cabeça oval lisa, sem rosto, sem olhos, sem boca, sem capuz. O corpo é uma sombra azul-acinzentada translúcida que se desfaz em névoa nas pontas dos dedos, da barra do manto e dos ombros. Silenciosa.
- **Cores (proposta):** sombra `#2B3140` e brilho de gelo `#8AA0B8`; pequenos pontos de luz fria `#DDE6F0`.
- **Corpo base (Tripo):** `full body, very tall slender humanoid silhouette, smooth featureless oval head without face, long thin limbs, dark slate-grey smooth skin, calm still posture, no skull, no skeleton, no hood` + corpo base + estilo base (sem camada de roupa: o manto de névoa é no Blender).
- **Itens separados (Tripo):** nenhum (sem foice, sem ampulheta, sem sineta).
- **Blender:** tecido: manto longo de tecido muito leve em simulação com vento forte e translúcido; fios: nenhum; pele: material de sombra (Fresnel azulado, transparência por borda, pontos de luz fria); efeitos: pegadas que congelam o chão em cristal de gelo fino, bruma baixa com cartões e alpha (não usar neblina volumétrica); luz fria vinda de baixo. O tambor derrete a geada ao redor.
- **Atuação:** desliza sem som, passos lentos; para diante do tambor, inclina a cabeça sem rosto, tenta de novo, desiste; sai sem raiva.
- **Evitar:** caveira, esqueleto, foice, capuz de ceifador, olhos vermelhos, sangue, sustos, risada, corvos; qualquer cena de morte graficamente mostrada; tom de vilão.

### 30. Olokun (Olókun)
- **Papel:** a senhora do fundo do mar; desafia Olodumarê na beleza dos panos e desiste ao ver o camaleão copiar cada um. Ep. 45 (Origens), 46 (Parte 24).
- **Fontes:** Ellis (1894) tem seção sobre Olokun como deus do mar, esposo de Olosa (a conferir); Johnson: a conferir; o itã dos panos e do camaleão é de Prandi/Verger (a conferir). **Gênero (decidido em 2026-11-06, depois de pesquisa): mulher.** Na tradição de Ifé, que o canal segue, Olokun é feminina (Wikipedia "Olokun", que cita McKenzie 1997 e Akintoye 2010), e o mito dos panos e do camaleão usa "ela" (Wikipedia "Agemo", que cita Lynch 2010, Abarry 1996 e Duane 2001). No reino de Benin (Edo), Olokun é homem, filho de Osanobua; no Brasil e em Cuba as casas divergem (mãe, esposa ou caminho de Iemanjá). A narração diz que em Benin é um senhor.
- **Aparência:** mulher madura e majestosa, alta, pele escura, tranças longas presas, olhar profundo e calmo. Porte de rainha que comanda um mundo de águas. Mais velha e mais grave que Iemanjá, para não confundir as duas.
- **Cores (proposta):** azul-petróleo `#0F4C5C`, pérola-areia `#E9DCC8`, coral `#E07A5F` nos detalhes; metal ouro velho. É a cor das "águas primordiais" já prevista em Cenários, agora fixada.
- **Corpo base (Tripo):** `full body, majestic tall mature West African woman, dark brown skin, regal posture, long braided hair tied back, deep calm powerful gaze` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Coroa de conchas e coral:** coroa baixa de concha espiralada, coral e pérolas, pontas voltadas para cima. Pega: osso `mixamorig:Head`. `low crown made of spiral shells, red coral branches and pearls, ornate but compact`
- **Blender:** tecido: os **panos da disputa** (vários panos com texturas diferentes em simulação de tecido, desfilando), manto azul-petróleo pesado; fios: colares de búzios e pérolas (curvas com contas), tranças; pele: brilho molhado; efeitos: bolhas, raios de luz que descem da superfície, águas escuras, partículas de plâncton.
- **Atuação:** presença lenta e pesada; abre um pano, mostra, lança ao ar; rosto fecha quando percebe a cópia perfeita; recua para o fundo.
- **Evitar:** Poseidon/Netuno (tridente); sereia ou cauda de peixe; aparência de monstro marinho; confundir com Iemanjá (é outro orixá, ligado a ela); polvo e tentáculos.

### 31. Camaleão (agẹmọ), completo
- **Papel:** mensageiro de Olodumarê que copia cada pano de Olokun e o derrota sem uma palavra. Ep. 46 (Parte 24). Opcional no Ep. 3, se a fonte trouxer o camaleão que testa a terra.
- **Fontes:** Prandi/Verger (a conferir); Ellis (1894) cita o camaleão em mitos de Ifé (a conferir).
- **Aparência:** camaleão pequeno e ágil, olhos que giram, cauda enrolada, cabeça com crista discreta. Pele que muda de cor em suave transição, sem aspecto repulsivo.
- **Cores:** base verde `#7DB86A`, cinza-oliva `#8A8F6A`; as cores mudam para cada pano (usar as dos panos do Olokun).
- **Tripo (sem rig):** `stylized chameleon, slow careful posture, curled tail, large turning eyes, smooth pale-green skin, side view` + estilo base
- **Blender:** rig simples de réptil (espinha em 6 ossos, 4 patas, cauda em espiral, olhos independentes); material mutável: texturas de panos projetadas na pele em sequência (nó de mix animado); efeitos: pequenas ondas de cor, brilho nos olhos.
- **Atuação:** passos lentos de quem balança de um lado para o outro; olhos que seguem o pano; muda a cor para cada pano; fica parado, orgulhoso.
- **Evitar:** olhos vermelhos; fazer dele um truque barato; mostrar língua longa e pegajosa no close; mimetizar o corpo de Olokun.

### 32. Ajalá (Àjàlá)
- **Papel:** o oleiro que molda os orí (cabeças) no Orum. Ep. 49 (Origens), 50 (Parte 26: a escolha das cabeças).
- **Fontes:** Prandi/Verger, itã de Orí (recontar; a conferir). Johnson e Ellis: a conferir. Contar como fábula, sem Ifá em uso.
- **Aparência:** artesão idoso, forte, de antebraços grossos e mãos enormes cobertas de barro. Cabeça rapada com restos de barba branca, olhos pacientes. Fala pouco, trabalha muito.
- **Cores (proposta):** barro cru `#C98A5E` e branco `#EFE6D8` (ligação com Obatalá, de quem é próximo); barro vermelho nas mãos.
- **Corpo base (Tripo):** `full body, elderly West African craftsman potter, dark brown skin, strong broad shoulders, thick forearms, bald head with short white stubble, patient focused eyes, large hands` + corpo base + estilo base
- **Itens separados (Tripo):**
  - **Orí (cabeça de barro):** cabeça humana de barro cru, lisa, sem rosto detalhado, sobre base. Um modelo, duplicado em dezenas no Blender (cada uma com tom de barro diferente). `unfired raw clay head sculpture, smooth surface, minimal facial features, on a small round base`. Pega: mão direita (por baixo, na base).
  - **Pote grande:** reaproveitar o pote da Iemanjá, recolorido em barro cru.
- **Blender:** tecido: avental de pano cru e faixa na cabeça; fios: nenhum; pele: manchas de barro nas mãos e nos antebraços (decal); efeitos: casa de oleiro (prateleiras com orís em fila no cenário), poeira de argila, roda de oleiro (cilindro girando).
- **Atuação:** mãos que moldam devagar; gira a cabeça diante dos olhos, corrige um detalhe; assopra o pó; entrega o orí com as duas mãos.
- **Evitar:** cena de iniciação, de ritual de Orí ou Ifá em uso; olhar de bruxo; casa tenebrosa; orís com rostos grotescos.

### 33. Aganju (Agan̄jú)
- **Papel:** orixá do fogo da terra (o vulcão), rei de Oyó em Johnson, ligado a Xangô. Ep. 51 (Origens).
- **Fontes:** Johnson (1921) lista Aganju entre os reis de Oyó; a relação exata com Xangô (pai, irmão ou filho) varia, a conferir (Ajaka/Aganju). Ellis (1894): a conferir. Prandi/Verger: a conferir.
- **Aparência:** gigante de ombros largos, corpo pesado e firme, cabeça rapada, olhar grave. A pele tem veios de brasa em textura emissiva quando ele fica irritado.
- **Cores (proposta):** brasa escura `#8A2E1F` e laranja de lava `#E07B2A`; metal ferro-negro.
- **Corpo base (Tripo):** `full body, giant-built West African man, dark brown skin, very broad shoulders, heavy muscular build, shaved head, grave steady gaze` + corpo base + estilo base (escalar a 2,4 m no Blender).
- **Itens separados (Tripo):** nenhum. Reaproveitar o oxê do Xangô, recolorido em ferro escuro, se a cena pedir. Cenário: rochas vulcânicas em Blender (displace em malha, sem item).
- **Blender:** tecido: saia curta de pano pesado marrom-vermelho; fios: cinza e brasa em partículas; pele: veios de brasa (textura emissiva animada); efeitos: lava (material emissivo em plano e tubos), cinzas, faíscas, tremor de câmera (sem fluido).
- **Atuação:** passos lentos de peso enorme; quando pisa, o chão racha em linhas de brasa; respira fundo e a lava sobe; acalma-se e a brasa apaga.
- **Evitar:** demônio do fogo (chifres, tridente, pele vermelha); fantasia de gigante bruto; inferno; desastre real mostrado com vítimas.

### 34. Larô (Lárọ̀)
- **Papel:** chefe do grupo de viajantes que se fixa à margem do rio de Oxum e funda Oxogbô na tradição oral; o rio mostra o lugar certo, um pouco mais longe da água. Ep. 27 (Origens). O mesmo corpo serve para o grupo de viajantes em plano aberto.
- **Fontes:** tradição de Oxogbô (Ọ̀ṣogbo), oral, recontada com palavras próprias. Prandi e Verger só como referência de versão; Johnson e Ellis: a conferir. Páginas: a conferir.
- **Aparência:** homem adulto maduro, uns 45 anos, ombros firmes, corpo de quem caminha longe. Cabeça raspada, barba curta e grisalha rente ao queixo, olhar atento e paciente de quem escuta o lugar antes de decidir. É um líder que ouve, não um guerreiro. Um dos poucos humanos com protagonismo: precisa se destacar do povo só pela postura e pelo plano (à frente, de pé um passo antes dos outros).
- **Cores (proposta):** terra `#7A5A3A` e algodão cru `#D8C7A3`, com um toque de verde-folha `#4F7F3A` na faixa de viagem. Nada de amarelo-ouro (é da Oxum) nem de vermelho (é do Xangô). Metal: nenhum.
- **Corpo base (Tripo):** `full body, mature West African man in his forties, dark brown skin, sturdy lean traveler's build, shaved head, short greying beard, calm attentive eyes` + corpo base + estilo base. 70 créditos + 20 de rig.
- **Grupo de viajantes:** instâncias do modelo de Larô (escala 0,92 a 1,08, tom de pele no shader, pano de cor diferente) e, se faltar variedade, os 2 corpos dos humanos de barro (ficha 8). Plano aberto: 6 a 10 figuras pequenas em fila na mata. Nenhum modelo extra.
- **Itens separados (Tripo):** nenhum. Trouxa de viagem e cajado simples de caminhante são feitos no Blender (cilindro e tecido), sem relação com o opaxorô: o cajado é liso, sem discos, sem pássaro.
- **Blender:** tecido: pano de algodão cru na cintura, faixa verde-folha atravessada no peito, trouxa nas costas (simulação leve); fios: nenhum (barba em textura); pele: poeira de estrada nas pernas (decal); efeitos: poeira baixa, folhas no caminho, depois o brilho da água desenhando o caminho (o rio mostra o lugar).
- **Atuação:** caminha à frente do grupo; para na margem, olha a correnteza, apoia a mão no chão e na terra; vira o rosto e segue o brilho para a mata; levanta o braço apontando o lugar mais alto e seco; reúne o povo com um gesto largo e calmo. Casas de barro nascem atrás dele (cenário).
- **Evitar:** cocar, pintura de guerra e figurino "tribal" de filme antigo; coroa ou postura de rei; ajoelhar-se diante do rio como rito; oferenda, quarto de flores ou arranjo na margem; confundir com o Obatalá (sem branco, sem barba comprida); cena de dança.

### 35. Mãe de Xangô
- **Papel:** mulher de Tapa, mãe do menino que depois reina em Oyó; leva o menino pela estrada até a terra distante onde ele cresce. Ep. 15 (Origens). Aparece de relance em P3; sem fala.
- **Fontes:** Johnson (1921): a conferir se a mãe é de Tapa (Nupe) e o nome. O nome muda conforme a versão: em algumas, **Torosi** (a conferir); em outras, só "a mãe". **A narração do Ep. 15 não diz o nome**: manter assim, e usar Torosi só na legenda se a fonte for conferida. Páginas: a conferir.
- **Aparência:** mulher adulta, uns 30 anos, de porte reto e digno, olhar firme e terno. Cabelo preso rente à cabeça no corpo base; ojá (pano de cabeça) em tecido. Caminha ao lado do menino (Xangô em escala menor), de mãos dadas ou com a mão no ombro dele.
- **Cores (proposta):** índigo desbotado `#3C5A6B` e algodão cru `#D8C7A3`, com ocre `#B88A4E` na barra do pano. Sem vermelho puro (é do Xangô); o filho é quem carrega o vermelho depois.
- **Corpo base (Tripo):** nenhum modelo novo. Reaproveitar o **corpo feminino neutro dos humanos de barro** (ficha 8, mesmo corpo usado em Povo de Oyó). **0 créditos**, rig já existente. Se o corpo de barro ainda não existir quando o Ep. 15 for montado, gerar 1 corpo feminino (a ficha 8 já o prevê) com `full body, adult West African woman in her thirties, dark brown skin, dignified upright posture, gentle firm gaze, hair tied back close to the head` + corpo base + estilo base; é o mesmo corpo que passa a servir de figurante.
- **Itens separados (Tripo):** nenhum. Trouxa de viagem e cabaça de água simples no Blender, só se o plano pedir.
- **Blender:** tecido: pano longo índigo amarrado na cintura, outro cruzado no peito, ojá (simulação leve, vento da estrada); fios: nenhum; pele: variação de tom no shader (para não parecer a mesma figurante); efeitos: poeira de estrada, luz baixa de fim de tarde. Variar rosto e pano em relação às figurantes do povo de Oyó.
- **Atuação:** caminhar calmo, passo medido para acompanhar o menino; olha para trás uma vez, depois para a frente; a mão no ombro dele quando o céu escurece.
- **Evitar:** madona com criança no colo (nada de manto azul, halo, pose de Nossa Senhora); coroa ou ouro de realeza (ela não é rainha na cena); sofrimento dramático; roupa europeia; igualar à Oyá ou à Oxum (outras mulheres de Xangô).

### 36. Cavalo de Xangô
- **Papel:** o cavalo do rei de Oyó, achado solto perto do muro; Oxalufã o leva de volta e os guardas o acusam de ladrão. Ep. 21 (Parte 1). Pode voltar no Ep. 23 (Parte 2) e em cenas de corte.
- **Fontes:** tradição oral iorubá/brasileira (referência de versão: Prandi e Verger, só como enredo; páginas a conferir). Johnson e Ellis tratam do cavalo na vida de Oyó (cavalaria), a conferir. Aqui o cavalo é só o animal do rei, sem cavaleiro.
- **Aparência:** cavalo pequeno e robusto, de savana (porte de cavalo de Oyó, mais compacto que o cavalo de corrida europeu), pescoço forte, cabeça calma, crina curta e eriçada. Corda frouxa no pescoço: o cavalo está solto, sereno, deixa o velho se aproximar. Sem sela de cavaleiro: só manta de pano simples e cabresto.
- **Cores (proposta):** pelagem castanha `#6B4A32`, crina e cauda `#2A1E17`, patas escuras; cabresto de couro `#7A5230` com um detalhe vermelho `#C1272D` e branco `#F5F1EA` na manta, para ligar ao rei. **Nunca branco nem cinza claro.**
- **Tripo (sem rig, 70 créditos):** `stylized West African savanna horse, chestnut brown coat, dark short mane and tail, compact sturdy body, calm head, standing on four legs, simple leather halter, no saddle, no rider, side view slightly three-quarter` + estilo base. Item sem rig, como os outros animais.
- **Blender:** rig de quadrúpede simples (espinha em 5 ossos, 4 patas com 3 segmentos, pescoço em 3, cabeça, cauda em 3, orelhas); a corda é curva com elos de tecido, presa ao osso da cabeça, depois puxada pela mão de Oxalufã (Child Of/IK `mixamorig:RightHand` do Obatalá); pelo: hair curves só na crina e na cauda, o resto textura; manta e cabresto em tecido com simulação leve; efeitos: poeira dos cascos, respiração em vapor leve ao entardecer, brilho no olho.
- **Atuação:** parado junto ao muro, pasta; ergue a cabeça ao ouvir passos; deixa-se tocar e vem andando, passo calmo, de lado ao velho; assusta-se de leve com os gritos dos guardas (recuo curto), sem pânico.
- **Evitar:** **qualquer imagem de São Jorge**: cavaleiro de armadura, lança, dragão, cavalo branco ou cinza, manto vermelho com cruz; também cavalo alado ou unicórnio; sela e estribo europeus; cena de cavalgada; maus-tratos, chicote, sangue; cavalo de aparência selvagem ou furioso; sacrifício de animal.

---

## Linhas novas para a bíblia de cor (todas "proposta", exceto o que já existe)

Acrescentar na tabela de `PERSONAGENS.md`, abaixo de Oxumaré.

| Orixá | Cores | Hex principal | Hex secundário | Metal |
|---|---|---|---|---|
| Oxaguiã (proposta) | branco marfim e azul-claro | `#F3EEE3` | `#8FA9C7` | prata |
| Oxalufã | igual ao Obatalá | `#F3EEE3` | `#C9CED6` | prata |
| Oraniã (proposta) | terracota escurecida e branco | `#8E4A2F` | `#EFE6D8` | bronze |
| Obá (proposta, a conferir) | vinho-rosado e creme | `#A8324A` | `#F1D9C4` | cobre |
| Logunedé (proposta) | azul-turquesa suave e dourado | `#3BB3A8` | `#E8B422` | ouro |
| Ossaim (proposta) | verde-mata e creme | `#5A9A3C` | `#EDE8D6` | – |
| Euá (proposta, a conferir) | rosa-avermelhado e névoa | `#C9566F` | `#E8E4EE` | prata fosco |
| Ibejis (proposta, a conferir) | rosa e azul | `#EDA6BF` | `#4F86C6` | – |
| Iku (proposta) | sombra fria e gelo | `#2B3140` | `#8AA0B8` | – |
| Olokun (proposta) | azul-petróleo e pérola | `#0F4C5C` | `#E9DCC8` | ouro velho |
| Ajalá (proposta) | barro cru e branco | `#C98A5E` | `#EFE6D8` | – |
| Aganju (proposta) | brasa escura e lava | `#8A2E1F` | `#E07B2A` | ferro-negro |
| Iroko (cenário, proposta) | casca clara e folhagem | `#8A7A64` | `#4F7F3A` | – |
| Povo de Oyó (proposta) | algodão cru, ocre, índigo desbotado | `#D8C7A3` | `#B88A4E` / `#3C5A6B` | – |
| Arco-íris do Oxumaré (proposta, 7 faixas) | vermelho a violeta | `#D93A3A`, `#F08A24`, `#F2C230`, `#2E8B57`, `#2F7FC1`, `#4B4BA8`, `#8B55B8` | – | – |

Cenário (proposta): águas primordiais de Olokun em azul-petróleo `#0F4C5C`, que fixa o "azul-petróleo escuro" da bíblia.

## A conferir antes de gerar no Tripo

1. ~~**Gênero de Olokun**~~ resolvido em 2026-11-06: mulher (ver ficha 30).
2. **Cores de Obá, Euá, Ibejis e Oxaguiã:** propostas, a confirmar na tradição ketu antes de fixar.
3. **Oraniã:** aparece no Ep. 15? Se não, criar só no 47.
4. **Xangô:** tranças e marcas faciais de Oyó (Johnson, a conferir páginas).
5. **Aganju:** parentesco com Xangô (Johnson, a conferir).
6. **Obá:** se a fonte dá escudo e espada; se não, trocar por lança curta do povo de Oyó (já existe, 0 créditos).
7. **Ossaim e Omolu:** tratamento de rosto e deficiência; sugiro revisar com alguém do candomblé antes de postar.
8. **Edùn àrá do Xangô** e **ofá do Oxóssi:** a ficha usa a versão de história/caça, não a de assentamento; manter assim.
9. **Rig de criança, de Iku (sem rosto) e de Omolu (palha):** testar o rig Mixamo do Tripo; se falhar, rigar no Blender.
10. **Páginas de fonte:** nenhuma foi conferida nesta ficha.

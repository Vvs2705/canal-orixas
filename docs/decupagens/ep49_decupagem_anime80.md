# Decupagem anime80 · Ep. 49, Origens: Ajalá, o oleiro das cabeças

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep49/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas duas pausas longas do roteiro: depois da L02 e antes da última fala; marcados como estimados); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". O Orum é DOURADO: mar de nuvens douradas, rosa e lilás, luz de manhã eterna, nunca escuro. A oficina de Ajalá é uma olaria clara e acolhedora de barro dourado e pedra clara, sem roda de oleiro (a olaria iorubá é modelada à mão: bancada baixa de pedra, pás de madeira lisas, blocos de argila) e SEM nada que lembre altar: nada de velas, tigelas, potes de fundamento, oferendas, contas em arranjo, búzios ou "casa do orí" em culto; as cabeças são esculturas de barro lisas (como as cabeças serenas de Ifé: olhos fechados, linhas verticais finas, sem rosto grotesco) sobre bases redondas, em prateleiras de oficina, sempre inteiras, luminosas e dignas (nunca "cabeça cortada", nunca macabro). O "orí" é só a cabeça de barro, falada na narração; nenhum rito de orí nem Ifá em uso. Obatalá aparece só em palavra (L05); o "corpo moldado" é uma figura de barro inteira e lisa na prateleira.

## 1. Ficha do episódio
- Série: Origens: Ajalá. Título: "Ajalá, o oleiro das cabeças". Duração estimada: ~77,4 s de fala (incluídas as 2 pausas longas de 1,4 s) + 7 s de cartela = ~84,4 s (alvo 1:10 a 1:30), estimada. 162 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas depois da L02 (corte P1/P2) e antes da L13 (corte P7/P8).
- Continuidade: Origens ímpar, depois do Ep. 48 (Parte 25, os filhos de Oduduwa, que termina na pergunta "como cada pessoa recebe o seu destino?") e antes do Ep. 50 (Parte 26, A escolha das cabeças), que pareia com este e reaproveita a folha do Ajalá e as imagens B1 (Orum dourado com a oficina) e B4 (corredor de cabeças). Mesma assinatura da série (título "ORIGENS"; fim com a oficina vazia e a luz atravessando a porta, no lugar do herói de costas, porque a história é a escolha ainda por vir). A cartela final fala da Parte 26.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ajalá (P2, P3, P7) | `episodios/ep49/anime80/arte/cenarios/C_ajala.png` | **CRIAR FOLHA** (ficha abaixo); reaproveitada no Ep. 50 (nas cabeças e na casa; Ajalá quase não aparece lá) |
| Obatalá (P3, só em palavra) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1); não aparece em quadro (figura de barro inteira na prateleira, sem traços, no lugar) |
| Cabeças de barro (P2 a P8) | sem folha | objeto de cenário: escultura de cabeça humana de barro cru lisa, olhos serenos fechados, linhas verticais finas como as cabeças de Ifé, base redonda, tons de barro de `#C98A5E` a `#E0B48A` e algumas com brilho dourado |
| Figura de barro (P3) | sem folha | figura humana inteira, lisa, sem traços, cor de barro cru, de pé numa prateleira ao fundo |
Sem Olodumarê. Sem armas.

**Ajalá (Àjàlá)** (ficha 4.33 do `PERSONAGENS_ANIME80.md`; base: `PERSONAGENS.md` ficha 32 e `REFERENCIAS_VISUAIS.md` Ajalá; sem iconografia pública de paramenta, criação do canal em cima do itã de Orí; cores da proposta): artesão idoso e forte, de uns 70 anos, ombros largos, antebraços grossos, mãos enormes manchadas de barro `#C98A5E`; pele marrom-escura quente; cabeça raspada com barba curta branca; olhos pacientes e atentos, boca calma; faixa de pano cru branco `#EFE6D8` amarrada na testa (não é ojá nem adê); avental longo de pano cru `#EFE6D8` com manchas de barro e pano de cintura cor de barro `#C98A5E`; sem contas, sem coroa, sem metal; descalço; sem roda de oleiro; sem objeto na mão além do barro (uma pá de modelar de madeira lisa pode estar na cintura). Postura: sentado ou curvado sobre a peça, ou de pé calmo, tronco firme. Nunca olhar de bruxo, casa tenebrosa, cenário de iniciação, Ifá. Prompt da folha: bloco de folha de modelo de `PERSONAGENS_ANIME80.md` seção 1, com: "Ajalá, o oleiro do Orum: homem idoso e forte de cerca de 70 anos, ombros largos, antebraços grossos, mãos grandes manchadas de barro marrom-avermelhado, pele marrom-escura quente, cabeça raspada, barba curta branca, olhos pacientes e serenos, faixa de pano cru branco amarrada na testa, avental longo de pano cru #EFE6D8 com manchas de barro, pano de cintura cor de barro #C98A5E, descalço, braços soltos ao lado do corpo, sem joias, sem contas, sem objetos nas mãos" + bloco de estilo base.

## 3. Lista de imagens
Novas (8), em `episodios/ep49/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_orum_dourado_oficina.png | P01 (reaproveitada no Ep. 50 P8) |
| B2_ajala_bancada_maos.png | P02 |
| B3_ajala_molda_cabeca.png | P03 |
| B4_corredor_cabecas.png | P04 (reaproveitada no Ep. 50 P2) |
| B5_cabecas_variadas.png | P05 |
| B6_cabeca_luz_dourada.png | P06 |
| B7_cabeca_erguida_porta.png | P07 |
| B8_oficina_vazia_luz.png | P08 |
Reaproveitadas (0). Folha a gerar antes das cenas: `C_ajala.png`. Se o custo apertar, P06 pode reaproveitar a B5 com zoom (fica em 7 novas).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "AJALÁ, O OLEIRO" / "DAS CABEÇAS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ajalá" em L03, "orí" em L04 (Orum e Obatalá já constam).
- Final (do roteiro): "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 26" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, No céu existe um oleiro   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: Abrir com a maravilha do Orum dourado e o convite a atravessar a luz até a oficina de quem faz as cabeças.
Narração: L01 "No céu, existe um oleiro que molda as cabeças de todas as pessoas." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_orum_dourado_oficina.png
Prompt da imagem: O Orum ao amanhecer eterno, plano geral vertical: um mar de nuvens douradas, rosa e lilás, com raios de luz dourada atravessando e céu azul-claro luminoso no alto; no centro-esquerda, sobre uma ilha de nuvem firme e clara, uma casa-oficina redonda de barro claro e pedra com telhado de palha dourada, porta alta arredondada aberta e acesa por dentro de luz quente, janelas redondas, uma bancada de pedra baixa do lado de fora e um caminho de nuvem clara levando até a porta; fios de luz e pássaros claros ao longe. Casa entre y 700 e 1150, x 150 a 600; porta em y 900 a 1100. Canto inferior direito: nuvens calmas. [ESTILO]. Referências ligadas: nenhuma (cenário); nuvens e luz ← ep01 `B1_orum_mar.png`. Sem gente, sem Olodumarê em corpo, sem altar, sem preto.
Câmera (código): atravessa a luz e se aproxima da porta: (0,5, 0,30, zoom 1,0) → (0,40, 0,70, zoom 1,5), ease in-out, ~13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de luz dourada e faixa de luz; poeira dourada; nuvens em lento deslize; pássaros claros em partículas; glow quente na porta.
Som: ar do Orum: vento largo e leve, sininhos de nuvem, um sino grave com o título; música de maravilha e mistério.
Continuidade: abre o episódio; a casa e a porta voltam no P8 (de dentro) e no Ep. 50 (P1 e P8); leva ao P2 após a pausa longa.
Corte: fusão curta, atravessando a luz.
Regras: sem Olodumarê em corpo; sem rito; luminoso. Ok.

### P02, As mãos no barro   [L03, L04] · ~14,7 a 26,8 s (estimado)
Intenção: Conhecer o oleiro pelas mãos: Ajalá, sereno, modelando o barro; o nome e o orí.
Narração: L03 "Esse oleiro se chama Ajalá, e a sua oficina fica no Orum." L04 "Na tradição iorubá, a cabeça se chama orí, e carrega o destino de cada um."
Imagem: NOVA B2_ajala_bancada_maos.png
Prompt da imagem: Plano médio-próximo vertical, dentro da oficina de barro claro e pedra com luz dourada entrando por uma janela redonda: Ajalá (artesão idoso e forte, cabeça raspada, barba curta branca, faixa de pano cru branco na testa, avental cru com manchas de barro, pele marrom-escura quente) sentado num banco baixo de pedra diante de uma bancada de pedra, de três quartos, o rosto paciente e sereno olhando as próprias mãos (rosto entre y 450 e 750); em primeiro plano, as duas mãos enormes manchadas de barro marrom-avermelhado `#C98A5E` modelando um bloco de argila que já é o começo de uma cabeça sem traços; sobre a bancada, pás de modelar de madeira lisa e blocos de argila; ao fundo, difuso, prateleiras de pedra com formas de barro; luz dourada e poeira de argila. Mãos entre y 850 e 1150; Ajalá em x 100 a 650. Canto inferior direito: chão de pedra calmo. [ESTILO]. Referências ligadas: Ajalá → `C_ajala.png`. Sem roda de oleiro, sem pote, sem tigela, sem vela, sem altar, sem preto.
Câmera (código): começa nas mãos e abre para ele: (0,40, 0,62, zoom 1,5) → (0,45, 0,45, zoom 1,1), ease in-out, ~12,1 s; sem tremida.
Cel: opcional: Ajalá (recorte `C_ajala.png`) respirando; mãos mexendo o barro em loop a 12 fps.
Luz e efeitos: raio de luz dourada da janela; poeira de argila dourada flutuando; glints nas pás; legendas douradas "Ajalá" (L03) e "orí" (L04).
Som: oficina: barro úmido sendo apertado, respiração calma, vento leve na janela; música calorosa e curiosa.
Continuidade: o oleiro da folha; o bloco de barro vira a cabeça do P3; leva ao P3.
Corte: seco.
Regras: sem rito; sem Ifá; luminoso. Ok.

### P03, Ele molda a cabeça   [L05, L06] · ~27,1 a 37,5 s (estimado)
Intenção: O ofício: sem pressa, girando cada peça entre as mãos; a cabeça nasce, e o corpo é de outro.
Narração: L05 "Obatalá molda o corpo, mas é Ajalá quem molda a cabeça." L06 "Ele trabalha com barro, sem pressa, girando cada peça entre as mãos."
Imagem: NOVA B3_ajala_molda_cabeca.png
Prompt da imagem: Plano vertical médio na oficina clara: no centro, sobre uma base redonda de barro em cima da bancada de pedra, uma grande cabeça humana de barro cru, lisa, de olhos serenos fechados e linhas verticais finas no rosto, quase pronta (como as cabeças serenas de Ifé), brilhando de leve; à esquerda e de perfil, Ajalá (idoso e forte, cabeça raspada, barba curta branca, faixa cru na testa, avental cru) com as duas mãos manchadas de barro dos dois lados da cabeça, girando-a e alisando-a, rosto concentrado e terno; ao fundo, em prateleira de pedra, uma figura humana inteira de barro cru, lisa e sem traços (o corpo moldado por outro), de pé; janela redonda com luz dourada, poeira de argila. Cabeça de barro entre x 350 e 650, y 650 a 1050; rosto de Ajalá y 450 a 700. Canto inferior direito: bancada e chão calmos. [ESTILO]. Referências ligadas: Ajalá → `C_ajala.png`. Sem roda de oleiro, sem pote, sem vela, sem altar, sem corpo decapitado, sem preto.
Câmera (código): gira ao redor da peça (pan curvo, de um lado ao outro): (0,30, 0,55, zoom 1,2) → (0,65, 0,52, zoom 1,4), ease in-out, ~10,3 s; sem tremida.
Cel: opcional: Ajalá (recorte) com as mãos em volta da cabeça a 12 fps.
Luz e efeitos: feixe dourado da janela deslizando pela cabeça; poeira de argila; glints no barro; leve brilho dourado na testa da cabeça.
Som: o barro sendo alisado, um fio de som da pá na argila, respiração calma; música paciente, com cordas suaves.
Continuidade: a cabeça do bloco do P2; a figura de barro ao fundo é a "obra de Obatalá"; leva ao P4 (as fileiras).
Corte: seco.
Regras: sem rito, sem Ifá; a cabeça é escultura inteira e digna; luminoso. Ok.

### P04, As longas fileiras   [L07] · ~37,8 a 44,4 s (estimado)
Intenção: O tamanho do trabalho: um corredor luminoso de cabeças prontas, esperando.
Narração: L07 "Numa das versões, ele guarda as cabeças prontas em longas fileiras, esperando quem venha escolher."
Imagem: NOVA B4_corredor_cabecas.png
Prompt da imagem: Plano vertical com perspectiva de um ponto de fuga no centro: um longo corredor de pedra clara e barro dourado, com prateleiras baixas de pedra dos dois lados, cheias de fileiras de cabeças de barro lisas sobre bases redondas, todas de olhos serenos fechados e linhas verticais finas, em tons de barro, sem rostos grotescos, perdendo-se em fila até o fundo; no fim do corredor, uma grande porta arredondada aberta com luz dourada e pérola entrando e formando um retângulo de luz no chão polido de barro; poeira dourada no ar. Fileiras entre y 450 e 1300; porta em y 700 a 900. Ninguém no corredor. Canto inferior direito: chão polido calmo. [ESTILO]. Referências ligadas: nenhuma (cenário). Sem pessoas, sem velas, sem altar, sem oferenda, sem preto.
Câmera (código): avança em linha reta pelo corredor: (0,5, 0,55, zoom 1,0) → (0,5, 0,5, zoom 1,5), ease in, ~6,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada em partículas; glints nas cabeças em onda, da frente para o fundo; a luz da porta pulsa devagar.
Som: o eco calmo de uma sala grande, passos leves de ninguém (silêncio sereno), vento suave; música de maravilha e espera.
Continuidade: as cabeças do P3 agora em fileiras; reaproveitada no Ep. 50 (P2); leva ao P5.
Corte: seco.
Regras: fileiras sem aparência de altar; luminoso. Ok.

### P05, Nenhuma igual a outra   [L08, L09] · ~44,7 a 56,8 s (estimado)
Intenção: A diversidade: cabeças grandes, pequenas, redondas, alongadas, firmes, delicadas, brilhantes; ninguém será igual a ninguém.
Narração: L08 "Há cabeças grandes e pequenas, redondas e alongadas, firmes, delicadas e cheias de brilho." L09 "Nenhuma é igual a outra, porque ninguém no mundo será igual a ninguém."
Imagem: NOVA B5_cabecas_variadas.png
Prompt da imagem: Close vertical em uma prateleira de pedra clara com sete cabeças de barro, cada uma de forma diferente e lisa, de olhos serenos fechados e linhas finas: uma grande e larga, uma pequena e delicada, uma redonda, uma alongada, uma de queixo firme e largo, uma de traços finos e delicados, uma coberta de brilho dourado; tons de barro de `#C98A5E` a `#E0B48A`, cada uma numa base redonda; luz dourada e pérola vinda da esquerda; fundo desfocado do corredor. Cabeças entre y 450 e 1150, da esquerda (x 60) à direita (x 900). Canto inferior direito: prateleira calma. [ESTILO]. Referências ligadas: nenhuma (cenário; cabeça ← B3_ajala_molda_cabeca.png). Sem rostos grotescos, sem pessoas, sem vela, sem altar, sem preto.
Câmera (código): passa pela fila da esquerda para a direita: (0,22, 0,50, zoom 1,4) → (0,78, 0,50, zoom 1,4), ease in-out, ~12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: glints correndo de uma cabeça à outra no ritmo da câmera; brilho dourado pulsando na cabeça brilhante; poeira dourada.
Som: um som de sino de cerâmica suave a cada cabeça que passa (notas diferentes, uma por cabeça); música delicada.
Continuidade: as cabeças do corredor do P4, mais de perto; leva ao P6.
Corte: seco.
Regras: luminoso. Ok.

### P06, Única desde antes de nascer   [L10] · ~57,2 a 63,2 s (estimado)
Intenção: A mensagem: uma cabeça brilha sozinha, única, como cada pessoa.
Narração: L10 "Por isso, dizem os mais velhos, cada pessoa é única desde antes de nascer."
Imagem: NOVA B6_cabeca_luz_dourada.png
Prompt da imagem: Plano vertical, uma única cabeça de barro lisa e serena, de olhos fechados e linhas finas, sobre uma base redonda no centro-esquerda de uma sala clara de pedra e barro dourado, banhada por uma coluna suave de luz dourada `#FFE6A3` que sobe dela em fios e partículas até o alto; ao fundo, bem desfocadas, as fileiras de cabeças e a porta luminosa; poeira dourada e glints. Cabeça entre x 250 e 600, y 650 a 1050. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: nenhuma (cenário; cabeça ← B5_cabecas_variadas.png). Sem mãos, sem pessoas, sem vela, sem altar, sem rito, sem preto.
Câmera (código): empurra devagar e gira um pouco: (0,45, 0,55, zoom 1,1) → (0,50, 0,50, zoom 1,4), ease in-out, ~6,1 s; sem tremida.
Cel: nenhum; a cabeça "gira" por shimmer horizontal de luz sobre a superfície, em código.
Luz e efeitos: coluna de luz dourada subindo da cabeça (partículas); shimmer correndo pela cabeça; glints; poeira dourada.
Som: uma nota clara e longa que sobe; sininhos de cerâmica; música emocionada e simples.
Continuidade: a cabeça brilhante do P5; leva ao P7 (a escolha).
Corte: seco.
Regras: luz dourada em coluna não é rito (sem gesto, sem mãos); luminoso. Ok.

### P07, Pronta para descer   [L11, L12] · ~63,6 a 72,2 s (estimado)
Intenção: A saída: a cabeça escolhida pronta para a terra, e a pergunta que fica: como saber qual escolher?
Narração: L11 "Com a cabeça escolhida, a pessoa está pronta para descer à terra." L12 "Mas como alguém sabe qual cabeça escolher?"
Imagem: NOVA B7_cabeca_erguida_porta.png
Prompt da imagem: Plano vertical médio: em primeiro plano, de perfil à esquerda, Ajalá (idoso e forte, cabeça raspada, barba curta branca, faixa cru na testa, avental cru manchado de barro) segurando com as duas mãos uma cabeça de barro lisa e serena à frente do peito, olhando para ela com ternura, postura parada e calma; ao fundo, atrás dele, a grande porta arredondada da oficina aberta para uma claridade dourada e pérola e para um céu de nuvens douradas, com um caminho de nuvem saindo dela; luz dourada de recorte nele e na cabeça; poeira dourada. Ajalá entre x 80 e 550, y 450 a 1300, rosto y 450 a 750; porta em x 450 a 850, y 500 a 1100. Canto inferior direito: chão e nuvem calmos. [ESTILO]. Referências ligadas: Ajalá → `C_ajala.png`. Sem altar, sem oferenda, sem rito, sem preto.
Câmera (código): aproxima devagar de Ajalá e da cabeça: (0,40, 0,60, zoom 1,1) → (0,45, 0,48, zoom 1,4), ease in-out, ~8,6 s; sem tremida.
Cel: opcional: Ajalá (recorte) respirando, a cabeça parada.
Luz e efeitos: claridade da porta crescendo (glow dourado e pérola); poeira dourada; glints; sweep de luz.
Som: o vento do Orum entrando pela porta; uma nota que fica em suspense em L12 (a pergunta); música suave e interrogativa.
Continuidade: Ajalá do P2 e P3; a porta é a do P1 (agora vista de dentro); leva ao P8.
Corte: fusão longa na pausa.
Regras: sem rito (segura a cabeça, olhando para ela); luminoso. Ok.

### P08, A luz atravessa a porta   [L13] · ~74,0 a 77,4 s (estimado)
Intenção: O fecho: a oficina vazia e o retângulo de luz no chão; a escolha ainda está por vir.
Narração: L13 "A saga da criação continua na Parte 26."
Imagem: NOVA B8_oficina_vazia_luz.png
Prompt da imagem: Plano vertical da oficina vazia vista de dentro, sem personagens: bancada de pedra limpa com pás de madeira lisas e um bloco de argila, prateleiras ao fundo com algumas cabeças de barro serenas, luz dourada e pérola atravessando a grande porta arredondada em primeiro plano e formando um grande retângulo de luz no chão de barro polido com poeira dourada flutuando nos feixes; do lado de fora da porta, nuvens douradas e rosa no céu do Orum. Porta e retângulo de luz em x 250 a 800, y 600 a 1300. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: nenhuma (cenário; oficina ← B2_ajala_bancada_maos.png e B7_cabeca_erguida_porta.png). Sem pessoas, sem vela, sem altar, sem preto.
Câmera (código): recua devagar pela oficina vazia: (0,5, 0,55, zoom 1,3) → (0,5, 0,60, zoom 1,0), ease in-out, ~3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: retângulo de luz respirando; poeira dourada em partículas; sweep dourado; fade suave para dourado na cartela.
Som: vento do Orum, uma nota longa e serena; silêncio na cartela.
Continuidade: a oficina do P2 e a porta do P7, sem Ajalá; abre a Parte 26 (os três amigos que escolhem a cabeça).
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Roda de oleiro: o roteiro pede "ao torno", mas `REFERENCIAS_VISUAIS.md` recomenda evitar a roda (olaria iorubá é modelada à mão); usei bancada baixa de pedra e pás de madeira, e "girando entre as mãos" fica no gesto (L06).
2. Risco de leitura de altar: fileiras de cabeças podem lembrar a "casa do orí" (ile ori, objeto de culto). Cuidados: prateleiras de olaria, sem velas, sem tigelas, sem oferendas, sem contas em arranjo; cabeças lisas, inteiras e serenas (estilo das cabeças de Ifé).
3. A figura de barro do P3 (corpo de Obatalá) é uma estátua inteira ao fundo; nunca um corpo sem cabeça.
4. A ficha do Ajalá é criação do canal (sem iconografia pública conhecida); grafia iorubá Àjàlá a conferir.

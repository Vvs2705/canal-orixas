# Decupagem anime80, Ep. 6: A Criação, Parte 4: Os humanos de barro

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep06/texto/roteiro.md` (narração intacta). Equipe de filme anime80, 25/11/2026.

## 1. Ficha do episódio
- Série: A Criação, Parte 4. Título: **Os humanos de barro**.
- Duração: **~77 s de fala + 7 s de cartela = ~84 s (ESTIMADA)**. Cálculo: palavras / 2,3 por segundo + 1,4 s de pausa a cada troca de plano (o roteiro pede pausas de 1,3 a 1,5 s). Os tempos reais vêm do `tempos.json` quando a voz existir; `cuts_from` corrige os cortes.
- Planos: **8**.
- Palavras: 154 (12 falas). Estimativa por fala (palavras): L01 9, L02 11, L03 13, L04 14, L05 15, L06 14, L07 12, L08 14, L09 12, L10 10, L11 14, L12 16.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12']]
```

| Plano | Falas | Palavras | Janela estimada (s) |
|---|---|---|---|
| P1 | L01 L02 | 20 | 0,0 a 8,7 |
| P2 | L03 L04 | 27 | 8,7 a 21,8 |
| P3 | L05 L06 | 29 | 21,8 a 35,8 |
| P4 | L07 L08 | 26 | 35,8 a 48,5 |
| P5 | L09 | 12 | 48,5 a 55,2 |
| P6 | L10 | 10 | 55,2 a 60,9 |
| P7 | L11 | 14 | 60,9 a 68,4 |
| P8 | L12 | 16 | 68,4 a 76,8, depois cartela até ~84 |

(Todas as janelas são ESTIMADAS.)

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Obatalá | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1 do `PERSONAGENS_ANIME80.md`, 25/11): ancião alto e ereto, barba curta branca, todo branco `#F8F6EF` e prata, adê alto de contas brancas com pomba no topo e chorão fino, espaçado e translúcido de contas brancas e de cristal até a altura do nariz (olhos legíveis), 3 voltas de contas brancas, braceletes de prata, opaxorô com pomba na mão direita |
| Nanã | `C_nana.png` (futuro `episodios/ep06/anime80/arte/cenarios/C_nana.png`) | CRIAR FOLHA. Folha e prompt em `docs/PERSONAGENS_ANIME80.md` seção 4.1 (arquivo `episodios/ep06/anime80/arte/cenarios/C_nana.png`). Resumo fixo: anciã muito idosa e pequena, pele escura enrugada, cabelo branco curto, olhar profundo e calmo; lilás `#9B7DB8` e branco `#F2EEF5`, detalhes azul-escuro `#2C3E6B`; adê baixo de pano lilás-roxo `#9B7DB8` com borda de ráfia clara e chorão de contas lilás e brancas, fino, espaçado e translúcido, caindo sobre o rosto até a altura do nariz (olhos e expressão legíveis), fios longos de contas brancas rajadas de azul-escuro `#2C3E6B`, pano branco cruzado no peito, saia lilás ampla, faixas de pano branco e lilás nos punhos, ibiri na mão direita; curvada, mas digna |
| Humanos de barro (homem e mulher) | `C_homem_barro.png`, `C_mulher_barro.png` | CRIAR FOLHA. Ver `docs/PERSONAGENS_ANIME80.md`. Fixo: folhas 4.2 e 4.3 de `PERSONAGENS_ANIME80.md`: pano cru `#D8C7A3` na cintura (homem) e panos de algodão cru (mulher), cabelo curto, pele marrom quente; variante "barro cru" `#A5653F` fosca para a modelagem (P4 a P6), que vira pele viva com o sopro (dois cels/crossfade) |
| Olodumarê | nenhuma | Só luz dourada (P6). Sem corpo, rosto, mãos ou voz |

## 3. Lista de imagens
Novas (8 cenários; mais as 3 folhas de modelo, que são referência e não entram no corte):
1. `B1_maos_vazias.png` (P1)
2. `B2_terras.png` (P2, fundo sem personagem; o Obatalá entra como cel)
3. `B3_nana_lago.png` (P3; **reaproveitada no Ep. 7 P4**)
4. `B4_moldando.png` (P4)
5. `B5_corpos.png` (P5)
6. `B6_sopro.png` (P6)
7. `B7_vida_rosto.png` (P7)
8. `B8_final.png` (P8)

Cel do P2 (Obatalá andando): REFAZER cel a partir de C_obatala.png (o cel antigo `episodios/ep01/anime80/arte/cenarios/C2_caminhando.png`, sem adê e marfim, não vale mais). Possível `ep01/.../B3_luz.png` como camada de luz no P6 (opcional, ver ficha).

Sufixo de estilo (colar em todo prompt de imagem nova): *estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas, luz dourada suave.*
Sufixo de quadro: *composição vertical 9:16; o sujeito no centro ou centro-esquerda; o canto inferior direito (cerca de um quarto da largura por um quinto da altura) deixado calmo, só chão, água ou céu, sem rosto, mãos ou objeto.*

## 4. Cartelas
- Abertura (capa): "PARTE 4" + "OS HUMANOS DE BARRO" (até 3 linhas), sobre o P1.
- Final (7 s, sobre o P8): "NA PARTE 5 / EXU, O MENSAGEIRO / SIGA O CANAL".
- Legenda dourada de nome novo: "Nanã" (no P3, quando L05 diz o nome).

## 5. Intenção geral e história visual
Diretor: o episódio é sobre paciência e cuidado. Obatalá, o criador, descobre que sozinho não basta: precisa pedir ajuda a quem é mais antiga. A imagem conta isso em três movimentos: terra seca e mãos vazias, o encontro luminoso com Nanã no lago, o barro que ganha vida pela luz. Tudo permanece claro e quente; o lago é de bruma lilás e dourada, nunca de escuridão. O "dark" do canal não aparece: a penumbra do roteiro vira fim de tarde dourado.

Continuidade geral: Obatalá sempre todo de branco e prata, com o adê de chorão fino (ficha 3.1), opaxorô na mão direita fora dos planos de mãos ocupadas (no P4 o cajado fica deitado ao lado dele, na terra). Humanos de barro: ocre-terracota. Hora do dia: manhã clara (P1, P2), amanhecer com bruma no lago (P3), meio da manhã (P4), fim de tarde dourado (P5 a P8).

---

### P01, Mãos vazias   [falas L01, L02] · ~0,0 a 8,7 s (estimado)
Intenção: sentir o peso da tarefa: as mãos grandes de oleiro de Obatalá, vazias sobre a terra seca, prontas para criar.
Narração: "Obatalá tinha uma tarefa só dele: moldar os corpos." / "Na tradição iorubá, foi ele quem fez os primeiros seres humanos."
Imagem: NOVA `B1_maos_vazias.png`
Prompt da imagem: Close baixo de duas mãos grandes, marrom-escuras e calejadas de oleiro, de um homem idoso, palmas abertas para cima, vazias, pairando sobre um chão de terra seca e clara, de rachaduras finas e suaves, ao amanhecer. Braceletes lisos de metal branco nos pulsos, mangas curtas de tecido branco entrando pelo alto do quadro; fio de contas brancas pendendo ao fundo, desfocado. Ao fundo desfocado, planície de terra recém-criada sob céu dourado e rosado. Luz do sol baixa, quente, brilho suave nos dedos. As mãos ocupam o centro e o terço de cima do quadro (y 400 a 1100); o canto inferior direito é só terra lisa e desfocada. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referência ligada: Obatalá → `C_obatala.png` (mãos, pele, braceletes de prata, contas, tecido branco).
Câmera (código): `pan(img, u, (0.50, 0.60), (0.50, 0.46), 1.15, 1.30)`; empurra devagar e sobe um pouco; easing suave (ease in-out).
Cel: nenhum.
Luz e efeitos: `glow_at` nas palmas (dourado, fraco, cresce de 0,2 a 0,5); `particles` de poeira dourada subindo devagar; sem tremida. Cartela de abertura "PARTE 4 / OS HUMANOS DE BARRO" no começo.
Som: ambiente de vento leve de manhã; trilha de abertura suave; um sopro de terra seca no corte.
Continuidade: sai com poeira dourada no ar; entra no P2 com a mesma luz de manhã.
Corte: seco.
Regras: ok. Mãos só de oleiro, sem rito.

### P02, Busca do barro   [falas L03, L04] · ~8,7 a 21,8 s (estimado)
Intenção: tentar e não conseguir: terra de cores diferentes, nenhuma serve; depois a notícia de uma senhora antiga junto a um lago.
Narração: "Mas tentou barro daqui e dali, e nada servia, nada ficava de pé." / "Então ouviu falar de uma senhora muito antiga, que vivia perto de um lago."
Imagem: NOVA `B2_terras.png` + CEL do Obatalá andando (REFAZER cel a partir de C_obatala.png; o `C2_caminhando.png` antigo não vale)
Prompt da imagem: Paisagem larga e vertical de terra recém-criada, vista de lado: faixas horizontais de terras de cores diferentes que descem em planos (ocre-claro, terracota, cinza-prata, areia branca, marrom-chocolate), cada faixa com pequenos montes soltos de barro que desmoronam suavemente; ao longe, sobre uma colina baixa, uma bruma lilás-clara indicando um lago. Céu de manhã alta, dourado e azul-claro, poucas nuvens rosadas. Faixa livre e plana para o personagem caminhar no terço de baixo-esquerda (pé em y ~1640), sem ninguém desenhado. Horizonte alto (y ~900), lago de bruma pequeno e luminoso no centro-direita do horizonte. Canto inferior direito: só terra lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas. Sem personagem (o Obatalá entra como cel).
Câmera (código): `pan(img, u, (0.30, 0.55), (0.62, 0.55), 1.0, 1.15)`; deslize lateral lento (ease in-out), acompanhando a caminhada; sem tremida.
Cel: Obatalá andando (REFAZER cel a partir de C_obatala.png: de perfil, todo branco, adê com chorão fino, opaxorô na mão direita); pé em x 360 → 620, y 1640 (acompanha a câmera, parece andar contra o fundo); altura ~1150 px; balanço a 12 fps (sobe e desce 8 px); vira de costas no fim? Não: continua de lado, vai à direita.
Luz e efeitos: `particles` de poeira baixa nos pés; no fim de L03 (cerca de 55% do plano) um montinho de barro "desmancha" (partículas marrons caem), depois no início de L04 a bruma lilás do horizonte ganha `glow_at` lilás-claro `(190,160,225)`.
Som: passos leves em terra; barro que cai (foley curto); vento.
Continuidade: Obatalá com opaxorô na mão direita, olhando para frente, caminhando para a direita; a bruma lilás do fim do plano é o lago do P3.
Corte: fusão curta (cerca de 0,4 s), porque o espaço vai da terra para o lago.
Regras: ok.

### P03, Nanã   [falas L05, L06] · ~21,8 a 35,8 s (estimado)
Intenção: um encontro de calma e luz. Nanã, pequena e antiga, é a guardiã de algo precioso: ela não se apressa, e cede.
Narração: "Na versão brasileira, ela se chama Nanã, e guarda a lama do fundo das águas." / "Nanã olhou para ele, com calma, e cedeu a lama do fundo do lago."
Imagem: NOVA `B3_nana_lago.png` (**mestre; o Ep. 7 reaproveita**)
Prompt da imagem: Margem de um lago de água parada ao amanhecer, bruma lilás e branca baixa sobre a superfície espelhada, céu dourado e rosado refletido. Em pé na margem, no centro-esquerda do quadro, uma anciã muito idosa e pequena, corpo inteiro, ligeiramente curvada mas digna: pele escura enrugada, cabelo branco curto, olhar profundo e calmo, rosto levemente voltado para a esquerda (para quem chega), rosto visível e nítido no terço de cima (y 450 a 700). Veste adê baixo de pano lilás-roxo #9B7DB8 com borda de ráfia clara, e da borda do adê cai um chorão de fios de contas lilás e brancas, finos, espaçados e translúcidos, até a altura do nariz, deixando os olhos, a expressão e a boca bem legíveis através dele; fios longos de contas brancas rajadas de azul-escuro `#2C3E6B` até o quadril, pano branco cruzado no peito, saia lilás ampla em camadas com faixa lilás na cintura, faixas de pano branco e lilás nos punhos; na mão direita o ibiri (feixe curvo de nervuras de palmeira com listras de contas lilás e azul-escuro `#2C3E6B`, sem búzios); a mão esquerda estendida e aberta, gesto de ceder. Lama marrom-escura e macia na margem, com brilho úmido. Canto inferior direito livre: só água e bruma. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas, mas com a bruma lilás dominando. Referência ligada: Nanã → `C_nana.png` (conferir adê, contas, cores e ibiri na mão direita).
Câmera (código): `pan(img, u, (0.45, 0.70), (0.45, 0.42), 1.0, 1.35)`; sobe devagar do chão (lama) até o rosto de Nanã, ease in-out, bem lento.
Cel: nenhum.
Luz e efeitos: `fog`/camada de bruma lilás sobre a água, deslizando devagar para a direita; `glints` na água; `glow_at` lilás-claro atrás de Nanã (fraco). Legenda dourada "Nanã" no início de L05.
Som: água parada (quase silêncio), pássaro distante, sino suave quando o nome aparece.
Continuidade: o lago lilás já aparecia como bruma no fim do P2; Nanã olha para a esquerda, de onde Obatalá veio; no P4 Obatalá aparece ajoelhado junto à lama dessa margem.
Corte: seco.
Regras: ok. Ibiri só como adereço de personagem, sem uso ritual; sem búzios.

### P04, Moldando   [falas L07, L08] · ~35,8 a 48,5 s (estimado)
Intenção: carinho e ofício: grandes mãos de oleiro formando um corpo, depois outro, e outro.
Narração: "Obatalá ajoelhou e começou a moldar, com suas mãos grandes de oleiro." / "Uma cabeça, dois braços, duas pernas. Um corpo, e depois outro, e outro mais."
Imagem: NOVA `B4_moldando.png`
Prompt da imagem: Visto por cima do ombro direito de um homem idoso ajoelhado, de costas três quartos: todo de branco, o adê alto de contas brancas com o chorão fino visto de trás, o manto caindo atrás; o opaxorô de metal branco deitado na terra ao lado dele. À frente dele, sobre uma esteira de lama macia na margem de um lago (bruma lilás ao fundo), as mãos grandes e escuras moldam uma pequena figura humana de barro: uma cabeça redonda e dois braços já formados; ao lado, duas figurinhas já prontas, de um palmo, em fileira. Luz de manhã clara e dourada vinda da esquerda, brilho úmido no barro. As mãos e as figuras estão no centro-esquerda, no terço do meio (y 700 a 1100); canto inferior direito é só lama lisa e água. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referência ligada: Obatalá → `C_obatala.png` (mãos, braceletes de prata, tecido, adê); lago → `B3_nana_lago.png`.
Câmera (código): `pan(img, u, (0.40, 0.58), (0.52, 0.50), 1.15, 1.40)`; empurra devagar sobre o ombro até as mãos; em L08 (cerca de 55%) pequena pausa e "pulso" de zoom a cada figura (3 pulsos de 3%).
Cel: nenhum.
Luz e efeitos: `particles` de gotinhas douradas subindo do barro; `glints` no barro úmido; cada figura do fundo aparece com fade rápido (0,2 s) em L08, uma a uma (3 sprites recortados da própria imagem ou `glow_at` marcando).
Som: lama sendo apertada (foley macio), respiração calma, trilha terna.
Continuidade: lago e margem do P3 (mesma bruma lilás ao fundo); o cajado deitado na terra.
Corte: seco.
Regras: ok. Moldar barro é ofício, não rito; sem gesto de oração.

### P05, Corpos parados   [fala L09] · ~48,5 a 55,2 s (estimado)
Intenção: a espera. Os corpos estão completos, dignos, mas sem calor.
Narração: "Estavam prontos, mas parados, como estátuas de barro, esperando o último gesto."
Imagem: NOVA `B5_corpos.png`
Prompt da imagem: Fileira de seis a oito figuras humanas adultas de barro cru, em pé lado a lado e de frente, homens e mulheres, braços ao longo do corpo, cabeça ligeiramente erguida, olhos fechados, cor de barro cru `#A5653F` fosca com pequenas fissuras suaves, panos crus na cintura como nas folhas, no chão plano de terra clara junto ao lago; Obatalá aparece ao fundo, pequeno e longe, de pé, todo de branco, com o adê e o opaxorô, olhando para cima. Hora do fim de tarde: céu dourado e lilás, longas sombras suaves, tudo claro e quente (nada sombrio). As figuras em perspectiva, as mais próximas no centro-esquerda com o rosto no terço de cima (y 500 a 800); o canto inferior direito é só terra lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referências ligadas: humanos → `C_homem_barro.png` e `C_mulher_barro.png`; Obatalá → `C_obatala.png`.
Câmera (código): `pan(img, u, (0.30, 0.52), (0.62, 0.52), 1.1, 1.2)`; travelling lateral lento ao longo da fileira (ease in-out).
Cel: nenhum.
Luz e efeitos: quase estático de propósito; `particles` raras e lentas (poeira); leve `glow_at` dourado atrás das cabeças que aumenta no fim (prepara o sopro).
Som: silêncio com vento fino; uma pausa longa (1,3 a 1,5 s) antes do corte, como pede o roteiro.
Continuidade: o fim de tarde continua até o P8; as figuras são as mesmas do P4, agora grandes.
Corte: seco (a pausa longa cai aqui).
Regras: ok. Figuras com pano cru na cintura conforme as folhas, sem nudez explícita.

### P06, Sopro   [fala L10] · ~55,2 a 60,9 s (estimado)
Intenção: o momento sagrado, em silêncio e em luz: Olodumarê, sem rosto, só luz.
Narração: "Do alto, Olodumarê, a luz sem rosto, soprou sobre eles."
Imagem: NOVA `B6_sopro.png`
Prompt da imagem: As mesmas figuras de barro em fileira, vistas um pouco de baixo, e do alto do quadro um feixe largo e suave de luz dourada que desce em diagonal do céu até elas, sem forma, sem rosto, sem mãos, apenas luz e raios finos com partículas douradas; nuvens rosadas e lilás em volta do ponto de luz. Pequenos fios de luz tocam o peito e a testa das figuras mais próximas. Céu brilhante, claro. O ponto de luz no terço de cima (y 250 a 600) e as figuras no centro-esquerda; canto inferior direito é só terra e luz suave, sem objeto. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referências ligadas: humanos → `C_homem_barro.png`, `C_mulher_barro.png`; luz → `episodios/ep01/anime80/arte/cenarios/B3_luz.png` como modelo de raios e nuvens.
Câmera (código): `pan(img, u, (0.50, 0.70), (0.50, 0.40), 1.1, 1.25)`; sobe seguindo o feixe, de baixo para o ponto de luz.
Cel: nenhum.
Luz e efeitos: `god_rays(fr, t, W*0.5, H*0.15, 0.6)` crescendo; `particles` douradas descendo ao longo do feixe; `sweep` de luz no meio do plano; flash branco curto (0,3 s) no corte para o P7.
Som: uma nota longa e suave (pad), brilho agudo sutil; sopro de ar muito leve, sem voz de Olodumarê.
Continuidade: figuras e fim de tarde iguais ao P5; no próximo plano a luz já está sobre um rosto.
Corte: flash branco (0,3 s).
Regras: Olodumarê só luz, sem corpo, sem rosto, sem mãos, sem voz.

### P07, Vida   [fala L11] · ~60,9 a 68,4 s (estimado)
Intenção: a emoção do primeiro respiro, de perto.
Narração: "E o barro ganhou calor, os olhos se abriram, e o primeiro humano respirou!"
Imagem: NOVA `B7_vida_rosto.png`
Prompt da imagem: Close do rosto e ombros de uma pessoa adulta recém-viva, de frente ligeiramente de três quartos, olhos se abrindo, expressão de espanto sereno e primeiro fôlego; a pele marrom-escura quente já viva e luminosa no rosto e no peito, e o barro ocre-terracota ainda aparecendo em manchas nos ombros e nos braços, com fissuras que se fecham; reflexos de luz dourada caindo do alto sobre a testa; fundo desfocado dourado e lilás com bruma do lago. Rosto no terço de cima (y 400 a 800); canto inferior direito só ombro desfocado ou fundo dourado, sem rosto. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referência ligada: humano → `C_homem_barro.png` (ou `C_mulher_barro.png`; escolher um e manter).
Câmera (código): `pan(img, u, (0.50, 0.46), (0.50, 0.40), 1.0, 1.25)`; empurra lento até os olhos; no instante da palavra "respirou!" (cerca de 85%) pulso de zoom de 3%.
Cel: nenhum. Se desejado, crossfade com `B5_corpos.png` no início do plano (barro cru dissolve em pele), em 0,6 s.
Luz e efeitos: `glow_at` dourado no peito (cresce, pulsa duas vezes como respiração); `particles` douradas subindo do rosto; flash suave no "respirou".
Som: a nota do P6 se resolve em acorde quente; primeiro som de respiração (foley leve), batida de coração suave.
Continuidade: luz do P6 desce no rosto; a bruma lilás do lago ao fundo.
Corte: fusão de 0,5 s para o P8.
Regras: ok.

### P08, Final   [fala L12] · ~68,4 a 76,8 s (estimado) + cartela
Intenção: serenidade; a vida e a terra como parte do mesmo ciclo, sem morbidez.
Narração: "Dizem que, quando a vida termina, o corpo volta à terra, em paz, de onde veio."
Imagem: NOVA `B8_final.png`
Prompt da imagem: Plano aberto de uma planície de terra clara ao fim da tarde, junto ao lago de bruma lilás; ao longe, no centro, um grupo pequeno de humanos caminhando juntos, de costas ou de lado, em fila tranquila, silhuetas minúsculas e quentes (marrom-escuro) em direção ao horizonte dourado; do chão, no centro-esquerda, um fio fino de poeira dourada sobe em espiral para o céu e outro fio desce suavemente de volta à terra, formando um laço de luz; céu amplo dourado, rosado e lilás. Rosto nenhum visível; a base é terra e lago. Canto inferior direito livre (só terra e água). Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referências ligadas: humanos → `C_homem_barro.png`, `C_mulher_barro.png` (silhuetas, só proporção e cor).
Câmera (código): `pan(img, u, (0.50, 0.65), (0.50, 0.42), 1.0, 1.15)`; sobe devagar do chão ao céu, ease in-out, com afastamento leve.
Cel: nenhum. Se os humanos precisarem de vida, 3 mini-cels (altura 90 px) em fila, y do pé ~1100, andando a 12 fps.
Luz e efeitos: `particles` douradas em espiral subindo e depois descendo (modo `rise` negativo no fim); `glints` no lago; `glow_at` no horizonte.
Cartela final (7 s): "NA PARTE 5 / EXU, O MENSAGEIRO / SIGA O CANAL" via `endcard(...)` com escurecimento suave para dourado-escuro, nunca preto total.
Som: trilha se abre e se resolve; vento e pássaro distante; silêncio de 1,3 a 1,5 s antes da última fala, como pede o roteiro.
Continuidade: mesma luz do fim de tarde dos P5 a P7; fim da Parte 4.
Corte: cartela com fade.
Regras: ok. A fala fala de morte sem imagem de morte: só ciclo, luz e terra.

## 6. Dúvidas e riscos de produção
- Folhas de modelo (Nanã 4.1, homem 4.2, mulher 4.3 de `PERSONAGENS_ANIME80.md`) precisam estar aprovadas antes do P3 a P8.
- Cel do Obatalá andando (P2): REFAZER cel a partir de C_obatala.png (o `C2_caminhando.png` antigo, sem adê, não vale mais).
- O roteiro pede "penumbra" nos corpos parados (P5); foi trocada por fim de tarde dourado para respeitar "nunca sombrio".

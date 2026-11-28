# Decupagem anime80, Ep. 7: Origens: Nanã, a senhora da lama

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep07/texto/roteiro.md` (narração intacta). Equipe de filme anime80, 25/11/2026. Compartilha Nanã e o lago com o Ep. 6 (`episodios/ep06/texto/decupagem_anime80.md`).

## 1. Ficha do episódio
- Série: Origens: Nanã. Título: **Nanã, a senhora da lama**.
- Duração: **~83 s de fala + 7 s de cartela = ~90 s (ESTIMADA)**. Cálculo: palavras / 2,3 por segundo + 1,4 s de pausa a cada troca de plano. Os tempos reais vêm do `tempos.json`.
- Planos: **9** (a fala dupla L10 e L11 do roteiro, P7 único, foi aberta em dois planos: Obatalá olha, depois a lama).
- Palavras: 165 (12 falas). Por fala: L01 12, L02 16, L03 15, L04 19, L05 10, L06 16, L07 15, L08 16, L09 16, L10 14, L11 8, L12 8.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10'], ['L11'], ['L12']]
```

| Plano | Falas | Palavras | Janela estimada (s) |
|---|---|---|---|
| P1 | L01 L02 | 28 | 0,0 a 12,2 |
| P2 | L03 L04 | 34 | 12,2 a 28,4 |
| P3 | L05 | 10 | 28,4 a 34,1 |
| P4 | L06 L07 | 31 | 34,1 a 49,0 |
| P5 | L08 | 16 | 49,0 a 57,3 |
| P6 | L09 | 16 | 57,3 a 65,7 |
| P7 | L10 | 14 | 65,7 a 73,2 |
| P8 | L11 | 8 | 73,2 a 78,1 |
| P9 | L12 | 8 | 78,1 a 82,9, depois cartela até ~90 |

(Todas as janelas são ESTIMADAS. A pausa longa depois de L02 cai no corte P1 para P2, e a outra antes de L12, no corte P8 para P9.)

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Nanã | `C_nana.png` (criada no Ep. 6: `episodios/ep06/anime80/arte/cenarios/C_nana.png`) | CRIAR FOLHA no Ep. 6; ver `docs/PERSONAGENS_ANIME80.md` seção 4.1. Fixo: anciã muito idosa e pequena, pele escura enrugada, cabelo branco curto, olhar profundo e calmo; lilás `#9B7DB8`, branco `#F2EEF5`, azul-escuro `#2C3E6B` só em detalhes; adê baixo de pano lilás-roxo `#9B7DB8` com borda de ráfia clara e chorão de contas lilás e brancas, fino, espaçado e translúcido, caindo sobre o rosto até a altura do nariz (olhos e expressão legíveis), fios longos de contas brancas rajadas de azul-escuro `#2C3E6B`, pano branco no peito, saia lilás ampla, faixas de pano branco e lilás nos punhos; ibiri na mão direita; curvada, mas digna |
| Ibiri (objeto) | descrito na folha 4.1 de `PERSONAGENS_ANIME80.md` (sem búzios) | CRIAR junto da folha da Nanã. Feixe curvo de nervuras de palmeira em palha, contas lilás e azul-escuro |
| Obatalá (de relance, P7) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1 do `PERSONAGENS_ANIME80.md`, 25/11): ancião alto e ereto, barba curta branca, todo branco `#F8F6EF` e prata, adê alto de contas brancas com pomba no topo e chorão fino, espaçado e translúcido de contas brancas e de cristal até a altura do nariz (olhos legíveis), 3 voltas de contas brancas, braceletes de prata, opaxorô com pomba na mão direita |
| Humanos de barro | só aparecem como ideia (lama), não em corpo | sem folha necessária neste episódio |

## 3. Lista de imagens
Novas (8):
1. `B1_lago_amanhecer.png` (P1)
2. `B2_margem_costas.png` (P2)
3. `B3_fundo_lago.png` (P3)
4. `B5_ibiri_maos.png` (P5)
5. `B6_bruma_dourada.png` (P6)
6. `B7_obatala_longe.png` (P7)
7. `B8_lama_torroes.png` (P8)
8. `B9_lago_fim_dia.png` (P9)

Reaproveitadas:
- `episodios/ep06/anime80/arte/cenarios/B3_nana_lago.png` (P4, Nanã em pé na margem; o Ep. 6 gera primeiro)
- Obatalá como referência (`C_obatala.png`, REFAZER FOLHA, ficha 3.1); o cel antigo `ep01/.../C2_caminhando.png` não é necessário e não vale mais (se precisar, REFAZER cel a partir de C_obatala.png).
- Opcional: `episodios/ep01/anime80/arte/cenarios/B3_luz.png` como modelo de raios e céu dourado para B9.

Sufixo de estilo (colar em todo prompt de imagem nova): *estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas.*
Sufixo de quadro: *composição vertical 9:16; sujeito no centro ou centro-esquerda; canto inferior direito (cerca de um quarto da largura por um quinto da altura) calmo, só água, chão ou céu.*

## 4. Cartelas
- Abertura (capa): "ORIGENS" + "NANÃ, / A SENHORA / DA LAMA" sobre o P1.
- Legenda dourada de nome novo: "Nanã" (P2, em L03) e "ibiri" (P5, em L08).
- Final (7 s, sobre o P9): "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 5 / EXU, O MENSAGEIRO / SIGA O CANAL".

## 5. Intenção geral e história visual
Diretor: retrato de uma presença, não uma ação. O público deve sentir a idade e a paciência de Nanã pelo tempo da câmera: tudo lento, tudo macio. O lago é o personagem principal; Nanã aparece só no P2 (de costas, longe), P4 (a mestre do Ep. 6) e P5 (as mãos), crescendo em proximidade como quem se aproxima de uma avó. A lama do P3 e do P8 é bonita e viva (dourada e escura, nunca suja). Visual 100% luminoso: o "dark" do canal não existe aqui; o fundo do lago tem luz dourada vinda de cima.

Continuidade geral: manhã com bruma lilás (P1, P2, P4, P5, P6), fundo do lago com luz dourada (P3), P7 e P8 na mesma manhã, P9 no fim do dia. Nanã sempre com o mesmo adê lilás e o ibiri na mão direita. A margem do P4 é a mesma do Ep. 6 P3 (mesma imagem).

---

### P01, Lago de água parada   [falas L01, L02] · ~0,0 a 12,2 s (estimado)
Intenção: silêncio antigo: uma água que não corre; depois a voz do povo que conta.
Narração: "Antes de as águas correrem, existia uma água que não se movia." / "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA `B1_lago_amanhecer.png`
Prompt da imagem: Lago de água parada ao amanhecer visto de muito perto da superfície, quase rente à água, como espelho perfeito: bruma lilás e branca deitada sobre a água, o céu rosado, dourado e lilás refletido sem uma ondulação; ao fundo, uma margem baixa e distante de terra clara e capim macio, tudo suave. O horizonte um pouco acima do centro (y ~900); o sol ainda baixo e invisível atrás da bruma, apenas um brilho dourado no centro. Sem pessoas. O canto inferior direito é só água lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas, dominante lilás e dourado.
Câmera (código): `pan(img, u, (0.30, 0.62), (0.62, 0.60), 1.1, 1.25)`; desliza devagar rente à água para a direita, ease in-out.
Cel: nenhum.
Luz e efeitos: camada de bruma lilás deslizando devagar (`fog`/faixas translúcidas em x); `glints` raros na água; `particles` finos dourados flutuando; cartela de abertura "ORIGENS / NANÃ, A SENHORA DA LAMA" entra no começo e sai depois de 3 s.
Som: ambiente de manhã quieta (pássaro longínquo, água parada), trilha lenta; a voz de L01 em quase silêncio.
Continuidade: sai com a bruma lilás; no P2 estamos na margem do mesmo lago, mesma hora.
Corte: fusão curta (0,5 s). A pausa de 1,3 a 1,5 s cai aqui.
Regras: ok.

### P02, Margem do lago com Nanã de costas   [falas L03, L04] · ~12,2 a 28,4 s (estimado)
Intenção: apresentar Nanã como uma silhueta de respeito, ao longe, sem rosto ainda; mostrar onde ela mora.
Narração: "Numa das versões, ali vivia Nanã, a mais velha de todas as senhoras das águas." / "Ela não mora no mar, nem no rio que corre. Mora no fundo do lago, onde a água dorme."
Imagem: NOVA `B2_margem_costas.png`
Prompt da imagem: Margem larga de um lago de água parada ao amanhecer, bruma lilás baixa; à esquerda do centro e ao longe, de costas para nós, uma anciã pequena e curvada, mas digna, olhando para a água: adê baixo de pano lilás-roxo com borda de ráfia clara (o chorão fino de contas lilás e brancas fica na frente do rosto; de costas, só as pontas dos fios aparecem dos lados), fios de contas brancas rajadas de azul-escuro caindo nas costas, pano branco no ombro, saia lilás ampla e longa, faixas de pano branco e lilás nos punhos, cabelo branco curto, ibiri na mão direita. Ela é pequena no quadro (cerca de 22% da altura), com os pés na linha da água (y ~1250). A água escura-azulada e espelhada ocupa a maior parte do quadro, com reflexo dourado e lilás; um pouco de capim e lama clara na margem à esquerda. O canto inferior direito é só água lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas. Referência ligada: Nanã → `C_nana.png` (adê, contas, cores, ibiri; aqui só de costas, ver as costas na folha, se houver).
Câmera (código): `pan(img, u, (0.40, 0.55), (0.50, 0.78), 1.15, 1.4)`; travelling lento para a água escura, descendo da margem para a água em L04 (ease in-out).
Cel: nenhum.
Luz e efeitos: `glints` na água; bruma deslizando; em L04 (cerca de 55%) o reflexo dourado da água "afunda" (`glow_at` dourado no fundo do quadro, fraco); `particles` de gotinhas luminosas subindo.
Som: água parada, pássaro, um suspiro de vento; um tom grave e quente quando a câmera desce.
Continuidade: bruma e hora do P1; no P3 a câmera atravessa a água, e a luz dourada fraca vem de cima.
Corte: fusão de 0,5 s (mergulho), ou flash dourado suave.
Regras: ok. Rosto de Nanã não aparece aqui; o rosto vem no P4.

### P03, Fundo do lago: a lama   [fala L05] · ~28,4 a 34,1 s (estimado)
Intenção: a lama como coisa viva e acolhedora, não suja: macia, escura, antiga.
Narração: "Lá embaixo, a lama é macia, escura e muito antiga."
Imagem: NOVA `B3_fundo_lago.png`
Prompt da imagem: Fundo de um lago visto de baixo, de dentro d'água, claro e sereno: lama macia marrom-escura com brilho suave e relevo de ondas lentas, sobre a qual ficam pequenas pedras lisas; bolhas de luz subindo; do alto, a superfície da água como lâmina cintilante, com feixes de luz dourada fraca descendo em diagonal e tons de lilás-claro e azul-petróleo na água. Sem animais, sem pessoas. Luz dourada fraca vinda de cima à esquerda; lama no terço de baixo do quadro, com a parte clara (água) em cima. Canto inferior direito só lama lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas (nada sombrio).
Câmera (código): `pan(img, u, (0.50, 0.30), (0.50, 0.75), 1.1, 1.3)`; mergulha e desliza sobre a lama: de cima para baixo, depois pequena deriva lateral; ease in-out.
Cel: nenhum.
Luz e efeitos: `particles` de bolhas subindo (diferentes tamanhos, `rise` rápido); `rays_layer` suave dourada vinda do alto; `glints` na lama úmida.
Som: som submerso abafado e quente, bolhas (foley leve), nota longa e grave de pad.
Continuidade: o brilho dourado fraco que "afundou" no P2; no P4 voltamos à superfície e à margem.
Corte: fusão de 0,5 s (emerge).
Regras: ok. Sem escuridão: o fundo do lago é dourado e azulado.

### P04, Nanã em pé na margem   [falas L06, L07] · ~34,1 a 49,0 s (estimado)
Intenção: a avó que chega devagar; quem vê, aprende a esperar.
Narração: "Nanã é lembrada como a avó dos orixás. Quando ela chegou, quase tudo ainda era novo." / "Ela anda devagar, de passos curtos e olhar calmo. Quem a vê aprende a esperar."
Imagem: REUSO `episodios/ep06/anime80/arte/cenarios/B3_nana_lago.png` (mestre da Nanã na margem, gerada no Ep. 6)
Prompt da imagem: (reuso, não gerar de novo). Se o Ep. 6 ainda não a gerou, gerar com o prompt de `ep06/texto/decupagem_anime80.md`, P3, e depois reaproveitar. Referência ligada: Nanã → `C_nana.png`.
Câmera (código): `pan(img, u, (0.45, 0.72), (0.45, 0.40), 1.0, 1.4)` em L06 (do chão ao corpo inteiro); em L07, mantém e aproxima: `(0.45, 0.40) → (0.46, 0.33)`, zoom 1,4 a 1,6 (rosto calmo no terço de cima). Dois movimentos encadeados, sem corte, ease in-out. Observação: a mesma imagem e movimento próximo do Ep. 6 P3; aqui o ritmo é mais lento e termina mais perto.
Cel: se quiser "passos curtos" sem imagem nova: usar `cel(C_nana.png)` com balanço de 4 px a 12 fps, deslocamento de 30 px para a direita ao longo do plano (opcional; avaliar se a folha de modelo tem o cel de frente em fundo cinza liso).
Luz e efeitos: bruma lilás deslizando sobre a água; `glow_at` suave atrás de Nanã; `particles` douradas lentas; sem tremida.
Som: passos curtos em lama úmida (foley leve, ritmo de idosa), água parada, um sininho suave de contas.
Continuidade: mesma Nanã do Ep. 6; margem e bruma do P2; no P5 as mãos dela (mesma mão direita com ibiri).
Corte: seco.
Regras: ok. Rosto calmo e visível (chorão fino e translúcido de contas lilás e brancas, olhos e expressão legíveis através dele).

### P05, As mãos e o ibiri   [fala L08] · ~49,0 a 57,3 s (estimado)
Intenção: dar a ver o objeto que a identifica: nervuras curvas, contas lilás, mãos de quem já fez tudo devagar.
Narração: "Nas mãos, leva o ibiri, um feixe curvo de nervuras de palmeira, enfeitado de contas lilases."
Imagem: NOVA `B5_ibiri_maos.png`
Prompt da imagem: Close de duas mãos idosas, pele escura enrugada, com faixas de pano branco e lilás nos punhos, segurando com delicadeza, na mão direita, um ibiri: feixe curvo de nervuras de palmeira unidas e amarradas, com listras de contas lilás e azul-escuro; sem búzios; a mão esquerda toca de leve a curva. Ao fundo desfocado, o lago de bruma lilás ao amanhecer, com reflexos dourados. Pano branco cruzado no peito e fios de contas brancas rajadas de azul-escuro entrando no alto do quadro, saia lilás desfocada. Luz dourada quente de lado, brilho suave nas contas. Mãos e objeto no centro (y 650 a 1200); o canto inferior direito só pano lilás desfocado e água. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas. Referência ligada: Nanã → `C_nana.png` (mão direita com o ibiri, cores, contas, braceletes).
Câmera (código): `pan(img, u, (0.42, 0.52), (0.58, 0.50), 1.2, 1.35)`; arco lateral de meia volta (deriva em x com leve zoom), simulando girar em torno do objeto; ease in-out.
Cel: nenhum.
Luz e efeitos: `glints` rápidos nas contas, três a quatro estrelas por segundo; `sweep` de luz diagonal lenta no ibiri; `particles` raros lilás. Legenda dourada "ibiri" no início de L08.
Som: contas se tocando (foley leve, bem baixo), vento fino.
Continuidade: mesma luz e bruma do P4; mão direita com ibiri como em todos os planos de Nanã.
Corte: seco.
Regras: ok. Ibiri como adereço de personagem, sem uso ritual (sem bebê no colo, sem dança; sem búzios).

### P06, Bruma lilás e o sol   [fala L09] · ~57,3 a 65,7 s (estimado)
Intenção: as cores dela como paisagem: lilás e branco, e o sol que as dourá.
Narração: "Lilás e branco são as suas cores, como a bruma que sobe do lago ao amanhecer."
Imagem: NOVA `B6_bruma_dourada.png`
Prompt da imagem: Plano aberto do lago ao amanhecer: bruma lilás e branca subindo em colunas e véus da água espelhada em direção ao céu, o sol nascendo no centro do horizonte (y ~800) com disco claro e raios suaves, as bordas da bruma douradas pelo sol; margens baixas com capim claro dos dois lados; céu em degradê lilás, rosa e dourado, com nuvens finas. Sem pessoas. Água com reflexo dourado em coluna no centro-esquerda; canto inferior direito só água lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas.
Câmera (código): `pan(img, u, (0.50, 0.65), (0.50, 0.45), 1.05, 1.2)`; sobe devagar com a bruma, ease in-out.
Cel: nenhum.
Luz e efeitos: `tint` ou `glow_at` do sol crescendo (de lilás-branco `(235,225,250)` para dourado `(255,226,150)` ao longo do plano), `god_rays` fracos a partir do sol, faixas de bruma subindo (`particles` largos e translúcidos com `rise`), `glints` na água.
Som: aves de amanhecer, sino suave; trilha cresce.
Continuidade: a bruma lilás dos P1 e P2, agora com o sol; no P7 a luz já é de dia.
Corte: seco.
Regras: ok.

### P07, Obatalá olha de longe   [fala L10] · ~65,7 a 73,2 s (estimado)
Intenção: o respeito entre eles: o criador reconhece a mais antiga.
Narração: "Por ser a mais antiga, é respeitada até pelos orixás que chegaram depois dela."
Imagem: NOVA `B7_obatala_longe.png`
Prompt da imagem: Plano aberto da margem do lago pela manhã: à esquerda, num pequeno monte, Obatalá em pé, de corpo inteiro e ao longe (cerca de 28% da altura do quadro), todo de branco, adê de contas brancas com chorão fino e translúcido (olhos legíveis), barba curta branca, o opaxorô de prata com pomba na mão direita, a cabeça levemente inclinada em respeito (sem gesto de reza), olhando para a direita; no centro-direita, bem pequena e ao longe, a anciã de lilás e branco junto à água; entre os dois, bruma lilás e dourada. Luz de manhã clara. Obatalá em x 250 a 420 e y 700 a 1250; o canto inferior direito é só água. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas. Referências ligadas: Obatalá → `C_obatala.png` (todo branco e prata, adê com chorão fino, barba curta, contas brancas, braceletes de prata, opaxorô com pomba na mão direita); Nanã → `C_nana.png`.
Câmera (código): `pan(img, u, (0.30, 0.55), (0.45, 0.55), 1.1, 1.25)`; deslocamento lento da esquerda (Obatalá) para o centro, sugerindo o olhar.
Cel: nenhum.
Luz e efeitos: bruma deslizando; `glow_at` dourado atrás de Obatalá; `sweep` de luz fraco; `particles` douradas lentas.
Som: vento fino, o sino do opaxorô (um toque só, baixo).
Continuidade: Obatalá com o mesmo figurino do Ep. 6; Nanã ao longe como no P2.
Corte: seco, com a lama do P8 entrando por fusão.
Regras: ok. A inclinação de cabeça é respeito, não oração nem rito.

### P08, A lama se ergue   [fala L11] · ~73,2 a 78,1 s (estimado)
Intenção: a ligação com o Ep. 6, em uma imagem: a lama que vai ser gente.
Narração: "Daquela lama, contam, foram moldados os primeiros humanos."
Imagem: NOVA `B8_lama_torroes.png`
Prompt da imagem: Close baixo da margem de um lago ao amanhecer: lama macia marrom-escura com brilho úmido, na qual torrões se erguem do chão como se fossem puxados por mãos invisíveis, flutuando suavemente a alguns centímetros e moldando-se em formas arredondadas (uma pequena cabeça, um ombro, uma mão aberta, sem figura humana completa); gotas douradas de luz em volta; ao fundo desfocado, bruma lilás e dourada sobre o lago. Luz dourada quente vinda do alto. Torrões no centro e centro-esquerda (y 800 a 1300); o canto inferior direito só lama lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas.
Câmera (código): `pan(img, u, (0.50, 0.62), (0.50, 0.50), 1.1, 1.45)`; fecha na lama, empurrando em direção aos torrões (ease in-out).
Cel: nenhum.
Luz e efeitos: `particles` marrom-dourado subindo (torrões) e gotinhas de luz; `glow_at` dourado por baixo da lama pulsando devagar; `glints` úmidos.
Som: lama sendo erguida (foley macio), pequeno brilho de pad; a pausa longa (1,3 a 1,5 s) cai ao fim deste plano, antes de L12.
Continuidade: mesma margem; liga com o Ep. 6 P4 (mãos moldando). L11 "ver Ep. 6": se o Ep. 6 mudar o nome do lago ou da lama, alinhar.
Corte: fusão lenta (0,6 s) para o fim do dia.
Regras: ok. Sem figura humana completa, sem violência.

### P09, Fim do dia   [fala L12] · ~78,1 a 82,9 s (estimado) + cartela
Intenção: promessa: a história não acabou.
Narração: "A saga da criação continua na Parte 5."
Imagem: NOVA `B9_lago_fim_dia.png`
Prompt da imagem: Lago de água parada ao fim do dia, tomado por um céu dourado do Orum: nuvens enormes rosadas, lilás e douradas, raios largos de sol baixo, a água espelhando o céu em ouro; no horizonte baixo, a margem distante com uma pequena silhueta lilás de anciã com um cajado curvo ao lado de uma pequena silhueta branca alta (as duas ao longe, minúsculas, lado a lado, pouco visíveis). Quase todo o quadro é céu e água. O canto inferior direito só água lisa. Estilo anime de TV dos anos 80, cel shading, traço limpo, fundos pintados à mão, cores quentes e luminosas; paleta e luz inspiradas em `ep01/.../B3_luz.png`.
Câmera (código): `pan(img, u, (0.50, 0.75), (0.50, 0.25), 1.0, 1.15)`; sobe devagar até o céu (ease in-out); na cartela, escurece só para um dourado profundo (nunca preto total).
Cel: nenhum.
Luz e efeitos: `god_rays` dourados do sol; `particles` douradas pequenas subindo; `glow_at` no centro do céu; `endcard(...)` com a cartela final.
Som: trilha se abre e se resolve; água parada; silêncio antes de L12, de 1,3 a 1,5 s.
Continuidade: o mesmo lago agora no fim do dia; as duas pequenas silhuetas ao longe (Nanã e Obatalá) fecham a relação do P7; o Ep. 6 e o Ep. 7 acabam no mesmo tom dourado.
Corte: cartela (fade).
Regras: ok. Olodumarê não aparece: o sol é só sol; nada de rosto ou corpo.

## 6. Dúvidas e riscos de produção
- Dependência do Ep. 6: `B3_nana_lago.png` e a folha `C_nana.png` precisam existir antes do P4 deste episódio.
- O roteiro P7 dava duas ideias em um plano (Obatalá olha, depois a lama); abri em dois planos (P7 e P8) para a fusão e para a pausa longa.
- Decisão da direção (25/11): sem búzios no ibiri nem na roupa da Nanã, para não haver leitura de rito.
- Todas as janelas de tempo são estimadas; refazer com `tempos.json`.

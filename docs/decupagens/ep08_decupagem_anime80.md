# Decupagem anime80 · Ep. 08, A Criação, Parte 5: Exu, o mensageiro

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep08/texto/roteiro.md` (narração intocada). Tempos abaixo são ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,1 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando a voz existir. Os cortes reais caem nas pausas (`cuts_from`).

Convenção dos prompts: todo prompt termina com "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Abreviado abaixo como [ESTILO].

## 1. Ficha do episódio
- Série: A Criação, Parte 5. Título: "Exu, o mensageiro". Duração estimada: ~75 s de fala + 7,5 s de cartela = ~83 s (alvo 1:10 a 1:30). 159 palavras.
- 8 planos.
- 12 falas; as pausas longas ficam após L02 e antes de L12.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Exu | `C_exu.png` (folha de modelo e cel recortado) | CRIAR FOLHA (ver `PERSONAGENS_ANIME80.md` seção 4.4, com o prompt da folha; também colares de contas vermelhas e pretas, faixa no ombro, braceletes de ferro, torso nu). Traços fixos de `PERSONAGENS.md`: jovem, magro, ágil, pele marrom-escura, sorriso enviesado, olhos vivos, cabelo trançado numa só ponta longa curvada para trás, pano vermelho (#B3121B) e preto na cintura, ogó na mão direita. Sem chifre, rabo, tridente, fogo, cartola |
| Olodumarê | só luz | sem corpo; só o céu dourado do Orum |

Cada imagem com Exu é gerada com `C_exu.png` ligado e conferida: ponta do cabelo, pano vermelho e preto, ogó na MÃO DIREITA.

## 3. Lista de imagens
Novas (8), em `episodios/ep08/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_caminho_longo.png | P1 |
| B2_aiye_aldeias.png | P2 |
| B3_exu_poeira.png | P3 |
| B4_corrente_luz.png | P4 (fundo; Exu entra como cel) |
| B5_encruzilhada.png | P5 (fundo vazio; Exu como cel). Reaproveitada no Ep. 9 |
| B6_ogo_close.png | P6 |
| B7_mata_fecha.png | P7. Reaproveitada na abertura do Ep. 10 |
| B8_exu_muro.png | P8 |
Cel: `C_exu.png` (recorte de fundo cinza liso, de frente, correndo e parado se a folha trouxer duas poses; senão uma só).
Reaproveitadas: nenhuma (o Orum de `ep01/.../B3_luz.png` serve de apoio ao P1 só se a B1 não sair boa).

## 4. Cartelas
- Abertura: "PARTE 5" (dourado, 50) + "EXU," / "O MENSAGEIRO" (branco, 70).
- Final: "NA PARTE 6" / "OGUM E O FERRO QUE ABRE CAMINHOS" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, Do céu até a terra   [L01, L02] · ~0,0 a 13,4 s (estimado)
Intenção: sentir a distância enorme entre o céu e a terra, e o convite "quem faria os recados correrem?".
Narração: L01 "Do céu até a terra, o caminho era longo. Quem faria os recados correrem?" L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_caminho_longo.png
Prompt da imagem: Vista vertical e muito alta. No topo, o Orum: céu dourado e rosa com nuvens luminosas e um sol de luz suave (só luz, nenhuma figura). Embaixo, longe, a terra (Aiyê) verde e marrom pequena sobre o mar azul. Entre o céu e a terra, uma estrada fina de luz dourada em zigue-zague suave, quase um fio, que atravessa as nuvens e termina na terra. Composição: estrada ao centro-esquerda, canto inferior direito só mar calmo. [ESTILO]. Sem personagens.
Câmera: começa no topo (0,5, 0,22, zoom 1,05) e desce até a terra (0,5, 0,78, zoom 1,25); ease in-out suave, longo (13 s). Sem tremida.
Cel: nenhum.
Luz e efeitos: glow dourado no topo; partículas douradas subindo devagar; pequena faixa de luz (`sweep`) percorrendo a estrada de cima para baixo em L02.
Som: vento suave de altitude, brilho leve (ambiente do Orum dos eps. 1 a 5).
Continuidade: abre a série da Parte 5; mesmo Orum dourado de ep01 a ep05.
Corte: fusão curta para o P2 (virada de cenário, pausa longa).
Regras: Olodumarê só luz, sem rosto; visual luminoso. Ok.

### P02, A terra já tem gente   [L03] · ~14,8 a 22,2 s (estimado)
Intenção: entender que já existem pessoas e que céu e terra precisam se falar.
Narração: L03 "Numa das versões, o mundo já tinha gente, e o céu e a terra precisavam se falar."
Imagem: NOVA B2_aiye_aldeias.png
Prompt da imagem: Aiyê visto de cima ao amanhecer dourado: campos verdes, rio sinuoso, três aldeias pequenas de casas redondas de barro com telhado de palha, fumaça fina, pessoas minúsculas caminhando pelas trilhas (silhuetas simples, sem rito, só vida cotidiana: carregando água, andando). Do centro da terra sobe um fio de luz dourada até o céu no alto. Ângulo aéreo inclinado, aldeia principal centro-esquerda, canto inferior direito só campo verde e rio calmos. [ESTILO]. Sem personagens nomeados.
Câmera: plana, pan lento da esquerda para a direita (0,4, 0,55, zoom 1,15 → 0,55, 0,5, 1,25); depois em ~L03 meio, o recado: fio de luz sobe.
Cel: nenhum.
Luz e efeitos: pequeno ponto de luz (glow dourado) que sobe pelo fio até o topo da tela (animado em código, 2 s); partículas de poeira quente.
Som: ambiente de aldeia distante (vento, pássaros, longe); sino leve quando o recado sobe.
Continuidade: da estrada de luz do P1 a terra agora aparece povoada; o fio de luz será o caminho do P4.
Corte: seco.
Regras: sem rito nem oferenda (gente só andando). Ok.

### P03, Exu aparece   [L04, L05] · ~22,6 a 34,2 s (estimado)
Intenção: surpresa e simpatia: um jovem ligeiro, de sorriso esperto, surge do nada.
Narração: L04 "Foi então que surgiu Exu, um orixá jovem, magro e muito ligeiro." L05 "Ele tem sorriso de quem sabe de tudo e olhos que não ficam parados."
Imagem: NOVA B3_exu_poeira.png
Prompt da imagem: Exu em pé, de corpo inteiro até a coxa, no centro-esquerda, num campo de terra batida ao fim da tarde, saindo de um pequeno redemoinho de poeira dourada. Jovem magro e ágil, pele marrom-escura, sorriso enviesado, olhos vivos olhando para o lado, cabelo trançado numa só ponta longa curvada para trás, pano vermelho e preto na cintura, ogó na mão direita apoiado no ombro. Pose: peso numa perna, corpo levemente virado, ar de quem acabou de chegar. Luz laranja quente de entardecer, rosto no terço superior (y 400 a 800). Canto inferior direito: chão de terra e poeira calma. [ESTILO]. Referências ligadas: Exu → C_exu.png (ver PERSONAGENS_ANIME80.md). Sem chifre, sem rabo, sem fogo.
Câmera: empurra (0,5, 0,42, zoom 1,0 → 0,5, 0,38, zoom 1,3) com easing; pequena tremida de 6 frames no corte de entrada.
Cel: nenhum (Exu na imagem).
Luz e efeitos: flash branco curto no corte; partículas de poeira girando em espiral em volta dele nos primeiros 2 s; raios de sol baixos (`rays_layer`) da esquerda.
Som: whoosh de vento de redemoinho no corte; depois silêncio quente com grilos.
Continuidade: primeira aparição de Exu (define o visual para Ep. 9 e 10).
Corte: fusão rápida (a corrente de luz).
Regras: Exu sem diabo; sem violência; luminoso. Ok.

### P04, Exu corre entre dois mundos   [L06] · ~34,6 a 40,7 s (estimado)
Intenção: velocidade e alegria de levar recados do céu para a terra e de volta.
Narração: L06 "Exu corria entre o Orum e o Aiyê, levando recados de lá para cá."
Imagem: NOVA B4_corrente_luz.png + CEL C_exu.png
Prompt da imagem: Cenário sem personagem: uma estrada de luz dourada em diagonal, larga e brilhante, ligando o Orum (nuvens douradas no alto à esquerda) à terra verde (embaixo à direita, longe), tudo em escala grande. Pouso para os pés do cel: a estrada ocupa a parte central. Canto inferior direito só mar e nuvens calmos. [ESTILO]. Sem personagens.
Câmera: lateral rápida seguindo o cel: (0,3, 0,45, zoom 1,2) → (0,7, 0,55, zoom 1,2), ease out.
Cel: `C_exu.png` (pose correndo, se houver), pé na faixa y 880 a 1000 (acima da janela de Libras), altura ~620 px, x de 200 a 820 em ~3 s indo; na segunda metade volta correndo da direita para a esquerda, subindo a estrada diagonal (pé de y 1000 a 760). Balanço a 12 fps. Nunca passa por x 678–930 com y > 1164.
Luz e efeitos: rastro de poeira dourada atrás do cel (`particles` em linha); faixa de luz (`sweep`) acompanhando; glow no pé.
Som: passos muito rápidos, risada curta de brisa, whoosh em cada passagem.
Continuidade: usa o Exu cel do P3; mesma roupa e ogó na mão direita.
Corte: seco.
Regras: sem violência; Exu sem diabo. Ok.

### P05, O guardião da encruzilhada   [L07, L08] · ~41,0 a 51,4 s (estimado)
Intenção: Exu como guardião firme e simpático, ponto de passagem de toda mensagem.
Narração: L07 "Onde os caminhos se cruzam, ele fica de guarda. É o dono das encruzilhadas." L08 "Nenhuma mensagem chegava ao céu sem passar por ele."
Imagem: NOVA B5_encruzilhada.png + CEL C_exu.png
Prompt da imagem: Encruzilhada de terra batida em campo aberto ao entardecer, vista de cima em ângulo alto: quatro caminhos largos de terra vermelha saindo do centro rumo às quatro bordas, grama verde baixa, algumas árvores baixas ao longe, céu laranja e dourado com nuvens rosa. Centro livre (sem personagem) em x 540, y 760. Luz de entardecer quente. Canto inferior direito só capim e terra calmos. [ESTILO]. Sem personagens. Imagem reaproveitada no Ep. 9.
Câmera: alta, "gira" simulada: pan circular curto (0,45, 0,5, zoom 1,1 → 0,58, 0,48, zoom 1,3) ease in-out, 10 s.
Cel: `C_exu.png` parado de frente (ogó na mão direita), pé em (540, 900), altura ~560 px, balança leve (respiração de 2 px a 12 fps); entra pelo centro com pequeno redemoinho.
Luz e efeitos: glow âmbar no centro; quatro pequenos fios de luz (recados) correndo ao longo de cada caminho para o centro em L08 (código); partículas de pólen.
Som: vento suave, grilos; leve "ting" de cabacinhas do ogó ao entrar.
Continuidade: Exu do P3 e P4; esta imagem volta no Ep. 9 (P7).
Corte: seco.
Regras: sem oferenda nem rito na encruzilhada (só caminho vazio). Ok.

### P06, O ogó e as cores   [L09, L10] · ~51,7 a 63,8 s (estimado)
Intenção: mostrar o objeto e as cores de Exu com carinho e respeito.
Narração: L09 "Na mão, leva o ogó, um bastão curvo com cabacinhas penduradas." L10 "Vermelho e preto são as suas cores, e os outros orixás aprenderam a respeitar sua esperteza."
Imagem: NOVA B6_ogo_close.png
Prompt da imagem: Close em contra-luz quente: a mão direita de Exu (pele marrom-escura, dedos finos) segura o ogó, um bastão de madeira curvo e entalhado com pequenas cabacinhas penduradas, que ocupa o centro-esquerda da imagem de baixo para cima. Ao fundo, desfocado, o pano vermelho e preto da cintura ao vento e, acima, o rosto de Exu sorrindo de lado (queixo e sorriso enviesado visíveis, ponta do cabelo trançado curvada para trás) no terço superior. Fundo laranja-dourado desfocado de entardecer. Canto inferior direito: pano e luz suaves, nada importante. [ESTILO]. Referências ligadas: Exu → C_exu.png.
Câmera: começa embaixo no bastão e sobe até o rosto: (0,45, 0,72, zoom 1,25) → (0,5, 0,34, zoom 1,25), ease in-out, 12 s; sem tremida.
Cel: nenhum.
Luz e efeitos: brilho (`glints`) nas cabacinhas; pano balançando com deslocamento senoidal de 6 px a 12 fps; glow quente no rosto.
Som: tilintar leve de cabacinhas; vento de pano.
Continuidade: o mesmo ogó e pano do P3 a P5. Ep. 9 reaproveita o conceito (rosto).
Corte: seco.
Regras: sem diabo; ogó é só objeto, sem uso ritual. Ok.

### P07, A mata cresce   [L11] · ~64,2 a 69,8 s (estimado)
Intenção: virada de humor, preocupação: a natureza fecha todos os caminhos.
Narração: L11 "Mas lá embaixo, a mata foi crescendo, crescendo, e fechou todos os caminhos."
Imagem: NOVA B7_mata_fecha.png
Prompt da imagem: A mesma encruzilhada e a mesma terra do Aiyê vistas de cima, agora cobertas por mata verde-esmeralda densa e luminosa: copas de árvores, cipós e folhas gigantes cobrindo as quatro estradas até sumirem, um mar de verde sob luz dourada de fim de tarde (clara, nunca escura). Pequenos clarões de luz entre as folhas. Centro da imagem ligeiramente mais fechado. Canto inferior direito: folhagem calma. [ESTILO]. Sem personagens. Imagem reaproveitada na abertura do Ep. 10.
Câmera: recuo (0,5, 0,5, zoom 1,6 → 0,5, 0,5, zoom 1,0), ease out, 5,6 s; leve tremida de 12 frames no início (a mata cresce).
Cel: nenhum.
Luz e efeitos: o "crescimento" é por código: crossfade de B5_encruzilhada para B7_mata_fecha com máscara de ruído que cobre as estradas do centro para fora; partículas verdes e folhas voando; leve tremida.
Som: estalos de plantas crescendo, farfalhar crescente.
Continuidade: parte de B5; a mata que o Ep. 10 vai abrir.
Corte: seco.
Regras: sem sombra pesada: luminoso. Ok.

### P08, Quem abrirá passagem?   [L12] · ~71,3 a 75,2 s (estimado), depois cartela
Intenção: suspense curioso para a Parte 6.
Narração: L12 "Quem abriria passagem? Isso fica para a Parte 6."
Imagem: NOVA B8_exu_muro.png
Prompt da imagem: Exu de costas e de lado, em pé no centro-esquerda, olhando um grande muro de folhas e cipós verde-esmeralda que cobre o caminho à frente, de uma borda a outra. Pano vermelho e preto na cintura, ogó na mão direita baixa, ponta do cabelo trançado visível. Luz dourada suave de fim de tarde vindo de trás dele. Corpo inteiro, cabeça no terço de cima. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Exu → C_exu.png.
Câmera: empurra lento (0,5, 0,5, zoom 1,0 → 0,48, 0,4, zoom 1,25), ease in-out, 4 s; depois cartela.
Cel: nenhum.
Luz e efeitos: partículas douradas lentas; escurecer suave para a cartela (fade para dourado, não para preto pesado).
Som: vento; nota longa suspensa; silêncio na cartela.
Continuidade: o muro de folhas é o que Ogum e os orixás encontram no Ep. 10 (Exu pode aparecer de relance lá).
Corte: fade para a cartela final.
Regras: Exu sem diabo; luminoso. Ok.

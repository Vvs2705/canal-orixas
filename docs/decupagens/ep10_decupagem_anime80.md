# Decupagem anime80 · Ep. 10, A Criação, Parte 6: Ogum e o ferro que abre caminhos

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep10/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,1 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Mata sempre luminosa (verde-esmeralda com luz dourada entrando), nunca escura.

## 1. Ficha do episódio
- Série: A Criação, Parte 6. Título: "Ogum e o ferro que abre caminhos". Duração estimada: ~77 s de fala + 7,5 s de cartela = ~84 s (alvo 1:10 a 1:30). 162 palavras.
- 9 planos (L07 e L08 viram dois planos: o facão e o corte).
- Continuidade: abre onde o Ep. 8 terminou (mata fechada sobre a terra, muro de folhas).

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ogum | `C_ogum.png` (folha e cel) | CRIAR FOLHA (ver `PERSONAGENS_ANIME80.md` seção 4.5, já escrita, com o prompt da folha). Traços de `PERSONAGENS.md` e `REFERENCIAS_VISUAIS.md`: forte, ombros largos, braços de ferreiro, cabeça raspada, olhar firme, azul-escuro (#1F3A68) e ferro (#6E7B8B), mariô (franja de palha desfiada) no pescoço, cintura e braços, colar de contas azul-escuras, àdá (facão largo de ferro) na mão direita. Sem armadura medieval, sem cavalo, sem capacete de chifres |
| Obatalá | `ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1): todo branco e prata, adê com chorão fino e translúcido, opaxorô, barba curta branca |
| Exu (relance, P2) | `C_exu.png` (folha do Ep. 8) | vem do Ep. 8; sem chifre, rabo, fogo |
| Outros orixás | silhuetas luminosas indistintas | sem rosto detalhado |

## 3. Lista de imagens
Novas (8), em `episodios/ep10/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B2_orixas_diante.png | P2 |
| B3_cipos_close.png | P3 |
| B4_ogum_adianta.png | P4 |
| B5_ada_close.png | P5 |
| B6_golpe_cipos.png | P6 |
| B7_ogum_avanca.png | P7 |
| B8_ogum_parado.png | P8 |
| B9_trilha_horizonte.png | P9 |
Reaproveitada: P1 = `/mnt/project-files/canal-orixas/episodios/ep08/anime80/arte/cenarios/B7_mata_fecha.png` (a mata do fim do Ep. 8). Cel: `C_ogum.png` (opcional no P6/P7).

## 4. Cartelas
- Abertura: "PARTE 6" (dourado, 50) + "OGUM E O FERRO" / "QUE ABRE" / "CAMINHOS" (branco, 70).
- Final: "NA PARTE 7" / "O DIA EM QUE O CÉU SE AFASTOU DA TERRA" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, A mata fechada   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: retomar do Ep. 8: a terra está pronta, mas tomada de verde; ninguém passa.
Narração: L01 "A terra estava pronta, mas a mata crescera tão fechada que ninguém passava." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep08/anime80/arte/cenarios/B7_mata_fecha.png`
Câmera: desce do alto até o muro de folhas: (0,5, 0,3, zoom 1,0) → (0,5, 0,65, zoom 1,6), ease in-out, 13 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; partículas de folhas e pólen sobem; raios de luz dourada penetrando a copa (`rays_layer`).
Som: floresta densa (insetos, farfalhar), vento; sino quando o título entra.
Continuidade: exatamente a mata em que o Ep. 8 terminou.
Corte: seco (virada de cenário após a pausa longa).
Regras: mata luminosa; ok.

### P02, Os orixás diante do muro   [L03] · ~14,4 a 21,4 s (estimado)
Intenção: um grupo chega e para; dimensão do obstáculo.
Narração: L03 "Numa das versões, os orixás desceram do Orum e pararam diante de um muro de folhas."
Imagem: NOVA B2_orixas_diante.png
Prompt da imagem: Vista lateral larga. À direita-centro, um muro vivo de folhas gigantes e cipós verde-esmeralda de uma borda a outra, com luz dourada entrando por cima. À esquerda, vindos de uma corrente de luz dourada que desce do céu do Orum, um grupo de orixás parado de costas e de lado, olhando para o muro: em primeiro plano Obatalá todo de branco, com o adê de chorão fino, o opaxorô e barba curta branca (referência), ao lado dele, bem menor e mais ao fundo, Exu com pano vermelho e preto e ogó (relance) e duas ou três silhuetas luminosas alongadas sem rosto detalhado. Chão de terra e capim. Grupo no centro-esquerda, cabeças entre y 400 e 800, canto inferior direito só capim calmo. [ESTILO]. Referências ligadas: Obatalá → ep01/anime80/arte/cenarios/C_obatala.png; Exu → C_exu.png.
Câmera: lateral larga, pan lento (0,3, 0,5, zoom 1,1) → (0,55, 0,5, zoom 1,3), ease in-out, 7 s.
Cel: nenhum.
Luz e efeitos: faixa de luz da corrente descendo; partículas de pólen.
Som: passos que param, vento nas folhas.
Continuidade: Exu de relance (Ep. 8 terminou com ele diante do muro); Obatalá da ficha 3.1 (`C_obatala.png`).
Corte: seco.
Regras: sem rito; sem violência; luminoso. Ok.

### P03, Cipós e galhos   [L04, L05] · ~21,7 a 33,8 s (estimado)
Intenção: sensação de impasse, sem drama sombrio: tentam e não conseguem.
Narração: L04 "Cipós grossos, galhos entrelaçados e sombra por todo lado. Não havia por onde seguir." L05 "Cada orixá tentou abrir caminho com as ferramentas que tinha. Nenhuma deu conta."
Imagem: NOVA B3_cipos_close.png
Prompt da imagem: Close do muro: cipós grossos e galhos entrelaçados, folhas gigantes verde-esmeralda com luz dourada filtrando entre elas (claro e vivo, sem escuridão). Na esquerda, em contraluz, uma silhueta luminosa de orixá (sem rosto) empurrando os cipós com as duas mãos sem conseguir passar; ao fundo outra silhueta com uma ferramenta de madeira (cajado) preso nos galhos. Sem armas, sem violência. Foco nos cipós no centro; canto inferior direito só folhas calmas. [ESTILO]. Sem personagens nomeados.
Câmera: aproxima e depois recua: (0,5, 0,5, zoom 1,2) → (0,45, 0,48, zoom 1,5) em L04; recua (zoom 1,2) em L05; tremida leve (4 px) a 12 fps.
Cel: nenhum.
Luz e efeitos: glints nas folhas; faixa de luz atravessando; partículas de pólen.
Som: rangido de cipó e galhos, farfalhar; esforço contido (sem voz); um "ploc" seco de ferramenta batendo e voltando em L05, três vezes.
Continuidade: do muro do P2.
Corte: seco.
Regras: nada de violência (só empurrar); mata luminosa. Ok.

### P04, Ogum se adianta   [L06] · ~34,2 a 40,2 s (estimado)
Intenção: chegada do herói: força calma e confiança.
Narração: L06 "Foi então que Ogum se adiantou, o ferreiro de ombros largos e braços fortes."
Imagem: NOVA B4_ogum_adianta.png
Prompt da imagem: Ogum dá um passo à frente, visto de baixo para cima (leve contra-plongée), do joelho à cabeça, no centro-esquerda. Forte, ombros largos, braços de ferreiro, cabeça raspada, pele marrom-escura, olhar firme e sereno voltado para o muro à frente. Calça e faixa azul-escuro, franja de mariô (palha desfiada) no pescoço, cintura e braços, colar de contas azuis no peito, àdá (facão largo de ferro) na mão direita, apontado para baixo (só mostrar a ferramenta, sem ameaça). Ao fundo desfocado, o muro de folhas e as silhuetas dos outros orixás abrindo espaço. Luz dourada de cima, rosto no terço superior. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (ver PERSONAGENS_ANIME80.md).
Câmera: sobe do braço ao rosto: (0,5, 0,68, zoom 1,2) → (0,5, 0,38, zoom 1,2), ease in-out, 6 s.
Cel: nenhum.
Luz e efeitos: glints no ferro e nas contas; mariô balançando por deslocamento senoidal a 12 fps; faixa de luz azul-clara.
Som: passo firme, tilintar de contas, ferro leve ao mexer; nota grave de ataque suave (sem som de luta).
Continuidade: primeira aparição de Ogum; azul-escuro será a cor dele nos eps. seguintes.
Corte: seco.
Regras: facão só como ferramenta; luminoso. Ok.

### P05, O facão de ferro   [L07] · ~40,6 a 45,4 s (estimado)
Intenção: apresentar o objeto: forjado por ele, bonito, não ameaçador.
Narração: L07 "Na mão, trazia um facão de ferro, forjado por ele mesmo."
Imagem: NOVA B5_ada_close.png
Prompt da imagem: Close do àdá (facão largo de ferro forjado, lâmina larga levemente curva, cabo envolto em cordão) na mão direita de Ogum, pele marrom-escura, braço com mariô e bracelete de ferro escuro, ocupando o centro-esquerda de baixo para cima. A lâmina brilha com luz azulada e dourada, com pequenas faíscas azuis (de luz) no fio. Fundo desfocado: folhas verdes iluminadas. Canto inferior direito: folhagem desfocada calma. [ESTILO]. Referências ligadas: Ogum → C_ogum.png. Sem sangue, sem violência.
Câmera: empurra devagar ao longo da lâmina: (0,45, 0,65, zoom 1,1) → (0,5, 0,45, zoom 1,4), ease in-out, 4,8 s.
Cel: nenhum.
Luz e efeitos: brilho que corre pela lâmina (`sweep` azul-claro); faíscas azuis (partículas); glints.
Som: "shing" metálico suave; martelo ao longe (memória da forja), brasas.
Continuidade: o facão do P4 em close; mesma mão direita.
Corte: seco (o próximo plano é o corte).
Regras: o facão só corta mato. Ok.

### P06, O ferro corta o mato   [L08] · ~45,7 a 52,2 s (estimado)
Intenção: a satisfação do primeiro corte: a mata se abre como num truque de luz.
Narração: L08 "O ferro cortou os cipós como se fossem fios, e a mata abriu uma trilha."
Imagem: NOVA B6_golpe_cipos.png
Prompt da imagem: O momento do golpe contra a mata: Ogum, visto de lado e de costas em meio-corpo no centro-esquerda, braço direito com o àdá no fim de um golpe diagonal; um arco brilhante de luz azul e dourada no ar marca o movimento (traço de velocidade de anime). À frente dele, cipós e folhas cortados se abrindo e flutuando para os lados, deixando uma fresta de luz dourada que revela uma trilha. Sem pessoas à frente, sem sangue, sem violência (só vegetação). Cabeça no terço de cima. Canto inferior direito: folhas e luz calmas. [ESTILO]. Referências ligadas: Ogum → C_ogum.png.
Câmera: câmera lenta no corte: (0,5, 0,5, zoom 1,1) → (0,55, 0,45, zoom 1,35), ease in-out, 6,5 s; tremida de 8 frames no instante do golpe.
Cel: nenhum.
Luz e efeitos: flash branco curto no corte; folhas e cipós voando em partículas (verdes) afastando-se; arco de luz (`sweep`); raios dourados entrando pela abertura.
Som: corte limpo ("fff-shing"), farfalhar de folhas caindo, sino de alívio.
Continuidade: o muro do P3 agora abre; a abertura de luz será a trilha do P7.
Corte: seco.
Regras: só mato; sem sangue; luminoso. Ok.

### P07, Ogum abre a trilha   [L09] · ~52,6 a 58,2 s (estimado)
Intenção: avanço decidido, golpe após golpe, com os outros atrás: cooperação.
Narração: L09 "Ogum seguiu na frente, golpe após golpe, e os outros orixás vieram atrás."
Imagem: NOVA B7_ogum_avanca.png
Prompt da imagem: Travelling de frente: Ogum caminha para o espectador no centro-esquerda abrindo uma trilha estreita na mata, àdá na mão direita, passo largo, expressão calma. Atrás dele, em fila na trilha, Obatalá todo de branco, com o adê de chorão fino e o opaxorô, e silhuetas luminosas dos outros orixás. À direita e à esquerda, paredes de folhas e cipós cortados; atrás, o fundo da trilha com luz dourada entrando. Corpo inteiro, cabeça de Ogum no terço de cima. Canto inferior direito: folhas e chão calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Obatalá → ep01/anime80/arte/cenarios/C_obatala.png.
Câmera: recua à frente dele (travelling de frente): (0,5, 0,5, zoom 1,3) → (0,5, 0,5, zoom 1,0), ease out, 5,6 s.
Cel: opcional `C_ogum.png` por cima (caminhando, 12 fps, subindo e descendo 8 px), se a folha trouxer essa pose; senão só a imagem.
Luz e efeitos: raios dourados da abertura nas costas do grupo; partículas de folhas caindo; glints no ferro.
Som: passos em grupo, folhas, cortes rítmicos leves ("fff, fff"), tilintar de mariô.
Continuidade: mesmo Ogum e mesma trilha do P6; Obatalá volta do P2.
Corte: seco.
Regras: sem violência; luminoso. Ok.

### P08, O senhor do ferro   [L10, L11] · ~58,6 a 68,9 s (estimado)
Intenção: reconhecimento e orgulho: Ogum parado na trilha, o ferro brilhando.
Narração: L10 "Foi assim que o ferro ganhou fama de abrir caminhos." L11 "Por isso Ogum é lembrado como o senhor do ferro, vestido de azul-escuro."
Imagem: NOVA B8_ogum_parado.png
Prompt da imagem: Ogum parado e de frente, corpo inteiro, no centro-esquerda da trilha aberta na mata, postura firme e serena, àdá na mão direita pousado ao lado, brilhando com luz azul e dourada. Azul-escuro da calça e da faixa bem visível, mariô no pescoço e cintura, colar azul. Atrás, a trilha em perspectiva com luz dourada, paredes de folhas dos dois lados. Cabeça entre y 400 e 800. Canto inferior direito: trilha e folhas calmas. [ESTILO]. Referências ligadas: Ogum → C_ogum.png.
Câmera: orbita lenta: (0,42, 0,5, zoom 1,05) → (0,58, 0,48, zoom 1,3), ease in-out, 10 s.
Cel: nenhum.
Luz e efeitos: halo dourado atrás da cabeça; brilho que corre pelo ferro em L10 (`sweep`); glints azuis em L11 no azul-escuro; partículas lentas.
Som: harmonia calma e firme, tilintar de ferro; vento leve.
Continuidade: mesmo traje de azul-escuro do P4.
Corte: seco.
Regras: luminoso; só mato foi cortado. Ok.

### P09, O céu ainda está perto   [L12] · ~70,4 a 76,5 s (estimado), depois cartela
Intenção: suspense para a Parte 7: céu e terra perto demais.
Narração: L12 "Mas céu e terra ainda estavam perto demais. Na Parte 7, algo vai afastá-los."
Imagem: NOVA B9_trilha_horizonte.png
Prompt da imagem: Plano aberto vertical: a trilha aberta cruza a mata verde-esmeralda em direção ao horizonte, vista em perspectiva, com pequenas figuras dos orixás andando ao longe (pontinhos de luz e branco). No alto, o Orum dourado com nuvens parece enorme e muito perto da terra, quase tocando as copas das árvores mais altas, com raios de luz descendo. Trilha centro-esquerda, canto inferior direito só mata calma. [ESTILO]. Sem personagens em close.
Câmera: sobe e afasta: (0,5, 0,7, zoom 1,3) → (0,5, 0,3, zoom 1,0), ease in-out, 6 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow dourado do Orum; partículas douradas descendo; fade suave para dourado na cartela.
Som: nota longa suspensa e vento; silêncio na cartela.
Continuidade: fecha a trilha do Ep. 10; ponte para a Parte 7.
Corte: fade para a cartela final.
Regras: Orum só luz e nuvens; luminoso, nunca sombrio. Ok.

# Decupagem anime80 · Ep. 14, A Criação, Parte 8: Xangô, o rei de Oyó

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep14/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. Nota: o roteiro marca a pausa longa "após L03", mas L03 e L04 formam um mesmo plano e L02 é a fala "Essa história vem do povo iorubá..."; a pausa vai depois de L02, como nos outros episódios (mesmo tempo total; ver dúvida 2).

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Oyó sempre em luz clara: céu de trovão com topos dourados e relâmpagos dourado-brancos, nunca noite fechada.

## 1. Ficha do episódio
- Série: A Criação, Parte 8 (abre o arco "Reis e guerras"). Título: "Xangô, o rei de Oyó". Duração estimada: ~78,0 s de fala + 7 s de cartela = ~85,4 s (alvo 1:10 a 1:30). 164 palavras.
- 8 planos, como no roteiro.
- Continuidade: segue o Ep. 12 (Parte 7), que termina na estrada que leva à cidade de muros claros, Oyó (`ep12/.../B7_estrada_oyo.png` é a referência de cenário). Abre o arco dos reis: Oduduwa, o rei de Ifé dos Ep. 2 a 5, é citado em L04. Fecha com a silhueta de Oyá, que protagoniza o Ep. 16 (Parte 9).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Xangô | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA (ficha pronta em `PERSONAGENS_ANIME80.md` 4.7). Homem de ~35 anos, forte, peito largo, pele marrom-escura, queixo firme, SEM marcas faciais por ora (decisão da direção; Johnson a conferir), coroa alta de cobre com faixas de contas vermelhas #C1272D e brancas e pequenos oxês em relevo (sem véu, rosto visível), pano vermelho e branco, capa curta vermelha, contas vermelhas e brancas, cobre, oxê na mão direita |
| Povo de Oyó (P4; ao fundo P1, P7) | `episodios/ep14/anime80/arte/cenarios/C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA (`PERSONAGENS_ANIME80.md` 4.14): algodão cru, ocre, índigo desbotado, terra; sem vermelho puro, sem azul-escuro |
| Oduduwa (P2, opcional) | `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png` | REFAZER FOLHA (ficha 3.2: todo branco e prata, adê cônico de contas brancas com 3 pombinhas e chorão fino e translúcido, concha nas duas mãos); só citado em L04, aparece (opcional) como cel translúcido de memória |
| Oyá (P7 minúscula, P8) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA (4.10): ojá coral #C8442F sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom, capa marrom ao vento, cobre, alfanje (direita, em repouso) e eruexim (esquerda), SEM chifres. Se a folha do Ep. 16 ainda não existir, gerar antes |

## 3. Lista de imagens
Novas (8), em `episodios/ep14/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_oyo_ceu.png | P1 |
| B2_xango_patio.png | P2 |
| B3_xango_trono.png | P3 (reaproveitada no Ep. 15 P6) |
| B4_duas_vozes.png | P4 |
| B5_oxe_close.png | P5 (reaproveitada no Ep. 15 P8) |
| B6_xango_raios.png | P6 |
| B7_oyo_entardecer.png | P7 |
| B8_oya_colina.png | P8 |
Reaproveitadas: nenhuma imagem pronta (Oyó é lugar novo); referência de cenário `ep12/.../B7_estrada_oyo.png` ligada nos P1 e P7; cel opcional `ep02/.../C_oduduwa.png` no P2.

## 4. Cartelas
- Abertura: "PARTE 8" (dourado, 50) + "XANGÔ," / "O REI DE OYÓ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oyó" em L01, "Xangô" e "alafim" em L03, "Oduduwa" em L04, "oxê" em L08.
- Final: "NA PARTE 9" / "OYÁ E O FOGO DE XANGÔ" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O trovão sobre Oyó   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: abrir com a cidade e o trovão: um rei que se lembra pelo céu.
Narração: L01 "Quando o trovão ronca sobre Oyó, os iorubás lembram de um rei." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_oyo_ceu.png
Prompt da imagem: Vista alta e inclinada de Oyó: uma grande cidade de muros claros quase brancos, ruas largas e telhados de palha, com um palácio de telhado alto no centro-esquerda. Céu enorme azul-violeta e dourado, com nuvens de trovão de topo dourado e um relâmpago dourado-branco ao longe sobre as colinas; feixes de sol atravessando as nuvens; claro e vivo, sem escuridão. Gente minúscula nas ruas olhando para cima. Palácio no centro-esquerda; canto inferior direito: telhados e ruas calmos. [ESTILO]. Sem personagens nomeados. Referência de cenário ligada: ep12/anime80/arte/cenarios/B7_estrada_oyo.png (mesma Oyó).
Câmera (código): desce para a cidade: (0,5, 0,2, zoom 1,05) → (0,45, 0,7, zoom 1,4), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; flash branco-dourado de relâmpago uma vez (ao fim de L01); glow dourado nas nuvens; partículas de chuva fina e luz opcionais; legenda dourada "Oyó".
Som: trovão distante e grave, vento; sino quando o título entra.
Continuidade: a mesma Oyó de muros claros do fim do Ep. 12; abre o arco dos reis.
Corte: seco (virada de cenário após a pausa longa).
Regras: luminoso, nunca sombrio; relâmpago só como luz. Ok.

### P02, O alafim no pátio   [L03, L04] · ~14,3 a 28,1 s (estimado)
Intenção: apresentar o rei com porte e herança, sem cara de vilão.
Narração: L03 "Numa das versões, Xangô foi o alafim de Oyó, o rei da grande cidade." L04 "Ele era da linhagem de Oduduwa, o fundador de Ifé, e herdou o sangue dos primeiros reis."
Imagem: NOVA B2_xango_patio.png
Prompt da imagem: Xangô de pé no pátio do palácio de Oyó, câmera baixa, plano médio (da cintura à cabeça), no centro-esquerda. Homem de ~35 anos, muito forte, peito largo, pele marrom-escura, queixo firme, olhar intenso e orgulhoso, sem marcas faciais. Coroa alta de cobre brilhante com faixas de contas vermelhas e brancas e pequenos oxês em relevo, sem véu, franja curta só na borda de baixo; capa curta vermelha; pano vermelho com listras e barra brancas; faixa branca cruzada; fios de contas vermelhas e brancas; braceletes de cobre. Oxê (machado de duas lâminas em cunha, cobre) na mão direita apoiado no ombro. Fundo: pátio de barro com colunas de madeira entalhada e muros claros, luz dourada da tarde. Rosto entre y 400 e 800. Canto inferior direito: chão do pátio calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png. Sem armadura.
Câmera (código): de baixo, empurra devagar: (0,5, 0,62, zoom 1,1) → (0,5, 0,4, zoom 1,3), ease in-out, 13,8 s.
Cel: opcional em L04: `ep02/.../C_oduduwa.png` translúcido (35%), no alto à direita, pé em (800, 1050), altura ~800 px, fade-in e fade-out de 1 s, como lembrança da linhagem; nada dentro de x 678 a 930, y 1164 a 1500.
Luz e efeitos: glints no cobre; glow vermelho-dourado de recorte; capa e pano balançando a 12 fps; partículas de poeira dourada.
Som: passo medido, tilintar de contas e cobre, trovão leve de fundo; sino régio.
Continuidade: primeira aparição de Xangô; vermelho e branco será a cor dele nos eps. seguintes.
Corte: seco.
Regras: oxê só em repouso; sem marcas faciais; luminoso. Ok.

### P03, O rei sentado   [L05] · ~28,5 a 34,1 s (estimado)
Intenção: justiça antes da força: a calma do trono.
Narração: L05 "Era forte, mas o que o povo mais lembrava era a sua justiça."
Imagem: NOVA B3_xango_trono.png
Prompt da imagem: Xangô sentado no trono, de frente em três quartos, no centro-esquerda: um trono largo de madeira entalhada com detalhes de cobre num salão do palácio de Oyó, com uma abertura alta por onde entra luz dourada, esteiras de algodão cru e ocre no chão. Coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta, pano vermelho e branco, contas, cobre. O oxê (machado de duas lâminas em cobre) apoiado ao lado do trono, na mão direita dele ou encostado no braço do trono. Postura ereta e serena, sem expressão de ira, sem marcas faciais. Rosto entre y 400 e 800. Canto inferior direito: esteira calma. [ESTILO]. Referências ligadas: Xangô → C_xango.png.
Câmera (código): leve travelling lateral: (0,35, 0,5, zoom 1,2) → (0,6, 0,5, zoom 1,2), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: feixe de luz dourada da abertura (rays_layer); glints no cobre; partículas de poeira dourada.
Som: silêncio solene, ecos do salão, madeira antiga rangendo de leve.
Continuidade: mesmo traje do P2; o trono volta no P4 e no Ep. 15 P6.
Corte: seco.
Regras: oxê em repouso; luminoso. Ok.

### P04, Duas vozes e um ouvido   [L06, L07] · ~34,5 a 46,1 s (estimado)
Intenção: a justiça de ouvir: duas partes, um rei atento, uma cidade que cresce.
Narração: L06 "Quando duas pessoas discutiam, ele ouvia as duas até o fim, antes de decidir." L07 "O rei sentava no palácio, e a cidade crescia ao seu redor."
Imagem: NOVA B4_duas_vozes.png
Prompt da imagem: Salão do trono de Oyó. Em primeiro plano, de costas e em três quartos, duas pessoas do povo de pé, uma de cada lado do centro: à esquerda um homem de túnica de algodão cru e pano índigo, à direita uma mulher de ojá índigo e dois panos, ambos gesticulando em desacordo, mãos abertas. No centro e ao fundo, Xangô sentado no trono com a cabeça inclinada, ouvindo com atenção (coroa, pano vermelho e branco, oxê ao lado). Pela abertura atrás do trono vê-se a cidade de Oyó crescendo, casas e telhados até o horizonte, em luz dourada. Rosto de Xangô entre y 450 e 750. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png; povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png. Sem vermelho nas roupas do povo.
Câmera (código): alterna entre eles: em L06 (0,3, 0,55, zoom 1,2) → (0,6, 0,5, zoom 1,2), depois em L07 sobe para Xangô e a cidade: (0,5, 0,45, zoom 1,2) → (0,5, 0,3, zoom 1,0), ease in-out, 11,7 s no total.
Cel: nenhum.
Luz e efeitos: glints; partículas de poeira dourada; luz dourada da abertura; sweep suave sobre a cidade em L07.
Som: duas vozes em murmúrio sem palavras (alternando), silêncio quando o rei inclina a cabeça; cidade ao longe crescendo (martelos, vozes).
Continuidade: mesmo trono do P3; mesmo Xangô.
Corte: seco.
Regras: sem briga física; só conversa. Luminoso. Ok.

### P05, O oxê de duas lâminas   [L08] · ~46,5 a 52,1 s (estimado)
Intenção: o símbolo da justiça, belo e firme.
Narração: L08 "Seu símbolo era o oxê, um machado de duas lâminas, sinal de justiça."
Imagem: NOVA B5_oxe_close.png
Prompt da imagem: Close do oxê: machado de duas lâminas em cunha espelhadas, em cobre brilhante, haste curta de madeira entalhada com detalhes geométricos, segurado pela mão direita de Xangô (pele marrom-escura, braceleta de cobre) por baixo das lâminas, em repouso, apontado para cima na vertical. Fundo desfocado quente em laranja e dourado (salão do palácio), com um relâmpago dourado minúsculo ao longe. Oxê no centro-esquerda (y 500 a 1000). Canto inferior direito: fundo desfocado calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png. Sem sangue, sem ameaça.
Câmera (código): gira devagar: (0,4, 0,55, zoom 1,1) → (0,6, 0,45, zoom 1,4), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: brilho que corre pelas lâminas (sweep cobre-dourado) e glints; partículas douradas; legenda dourada "oxê".
Som: "shing" metálico suave; brilho cristalino; trovão baixo ao fundo.
Continuidade: o oxê do P2 e P3 em close; reaproveitado no Ep. 15 P8.
Corte: seco.
Regras: oxê só como símbolo, em repouso. Luminoso. Ok.

### P06, O som do trovão, a luz do raio   [L09] · ~52,5 a 59,0 s (estimado)
Intenção: o poder como força da natureza: majestoso, não ameaçador.
Narração: L09 "Dizem que, nele, o poder tinha o som do trovão e a luz do raio."
Imagem: NOVA B6_xango_raios.png
Prompt da imagem: Xangô visto de baixo para cima em ângulo muito baixo, de meio-corpo no centro-esquerda, queixo erguido, olhando o céu, sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha ao vento. Oxê abaixado ao lado do corpo na mão direita, em repouso. Atrás dele, um céu enorme de nuvens com topos dourados, riscadas por vários raios dourado-brancos; luz vermelha e branca nos panos e no cobre. Claro, vivo, sem escuridão. Rosto entre y 400 e 800. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png.
Câmera (código): de baixo, sobe: (0,5, 0,65, zoom 1,1) → (0,5, 0,4, zoom 1,3), ease in-out, 6,5 s; tremida leve de 6 px por 8 quadros a cada trovão (2 vezes).
Cel: nenhum.
Luz e efeitos: dois flashes brancos curtos (raios); glints no cobre; glow vermelho nas bordas; capa balançando; partículas de luz.
Som: trovão grave (um grande, um menor), vento, nota de majestade que sobe.
Continuidade: mesmo Xangô; a luz vermelha e branca vira a assinatura dele.
Corte: seco.
Regras: raio só como céu; sem fogo na boca; luminoso. Ok.

### P07, Oyó ao entardecer   [L10, L11] · ~59,3 a 69,2 s (estimado)
Intenção: a cidade conversa sobre o rei; no meio, alguém observa.
Narração: L10 "Um rei assim, tão admirado, despertava curiosidade e muita conversa." L11 "Entre os que o observavam, havia uma mulher corajosa, senhora do vento."
Imagem: NOVA B7_oyo_entardecer.png
Prompt da imagem: Oyó ao entardecer, em luz dourada e rosa: telhados de palha e muros claros, o palácio de telhado alto no centro-esquerda no terço de cima, ruas com grupos de pessoas do povo conversando e olhando para o palácio, apontando e comentando (algodão cru, ocre, índigo). Em primeiro plano à esquerda, numa mureta alta de muro, uma figura feminina minúscula em contraluz, de ojá coral e coroa de cobre com chorão coral fino e capa marrom ao vento, observando o palácio (a futura Oyá, só em silhueta pequena). Céu dourado com nuvens suaves e um relâmpago pequeno ao longe. Canto inferior direito: telhados calmos. [ESTILO]. Referências ligadas: figura → C_oya.png (só silhueta e cores); cenário ← ep12/.../B7_estrada_oyo.png.
Câmera (código): sobe sobre os telhados até o palácio: (0,5, 0,75, zoom 1,3) → (0,5, 0,4, zoom 1,1), ease in-out, 9,9 s; em L11 empurra suave para a figura na mureta: → (0,2, 0,55, zoom 1,3).
Cel: nenhum.
Luz e efeitos: luz dourada do entardecer; partículas de poeira e fumaça de cozinha; capa e ojá balançando por vento (código); glints.
Som: murmúrio de cidade em conversa, vento que cresce em L11, trovão distante.
Continuidade: a cidade do P1 ao entardecer; a figura na mureta liga ao P8.
Corte: seco.
Regras: gente só conversando; luminoso. Ok.

### P08, A senhora do vento   [L12] · ~71,0 a 78,0 s (estimado)
Intenção: o ponto de interrogação: uma mulher que quer saber a origem do poder.
Narração: L12 "Ela queria saber de onde vinha o poder do rei. Isso fica para a próxima parte."
Imagem: NOVA B8_oya_colina.png
Prompt da imagem: No alto de uma colina, uma mulher alta e forte em três quartos no centro-esquerda, Oyá, olhando de longe para Oyó, uma pequena cidade de muros claros no vale com o palácio e um relâmpago dourado minúsculo no céu. Pele marrom-escura, queixo firme, olhar decidido e calmo, sem chifres. Ojá coral #C8442F sob coroa de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos legíveis), saia coral e marrom em camadas, capa marrom levantada pelo vento, braçadeiras de cobre, contas coral e marrons. Alfanje na mão direita, ponta para baixo, em repouso; eruexim na esquerda, à altura do ombro. Vento forte nos panos. Luz dourada de pôr do sol no rosto (nunca em sombra fechada). Rosto entre y 400 e 800. Canto inferior direito: capim ao vento calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png. Sem coroa de torre, sem chifres.
Câmera (código): fecha no rosto: (0,45, 0,55, zoom 1,0) → (0,4, 0,38, zoom 1,5), ease in-out, 7,0 s; depois cartela.
Cel: nenhum.
Luz e efeitos: panos e capa ao vento (deslocamento senoidal a 12 fps); glints no cobre; partículas de folhas e poeira dourada passando; fade suave para dourado na cartela.
Som: vento forte e assobiado que cresce, trovão baixo ao longe; nota de suspense; silêncio na cartela.
Continuidade: apresenta Oyá para o Ep. 16 (mesmo ojá coral e coroa de cobre com chorão coral fino e capa marrom).
Corte: fade para a cartela final.
Regras: armas só em repouso; luminoso (silhueta nunca sombria). Ok.

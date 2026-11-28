# Decupagem anime80 · Ep. 16, A Criação, Parte 9: Oyá e o fogo de Xangô

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep16/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. Nota: o roteiro marca a pausa longa "após L03"; aqui ela vai depois de L02 ("Essa história vem do povo iorubá..."), a virada de cenário dos outros episódios (mesmo tempo total; igual ao Ep. 14 e 15).

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Oyó sempre em luz clara: céu de trovão com topos dourados e relâmpagos dourado-brancos, nunca noite fechada; "prateleira escura" do roteiro vira madeira marrom quente com luz de janela.

## 1. Ficha do episódio
- Série: A Criação, Parte 9 (arco "Reis e guerras"). Título: "Oyá e o fogo de Xangô". Duração estimada: ~76,7 s de fala + 7 s de cartela = ~83,7 s (alvo 1:10 a 1:30). 161 palavras, 12 falas.
- 8 planos, como no roteiro.
- Continuidade: segue o Ep. 14 (Parte 8), que termina com Oyá na colina olhando Oyó (`ep14/.../B8_oya_colina.png`); este episódio abre a partir dela (ojá coral, capa marrom ao vento). Xangô, o palácio e o céu de Oyó são os do Ep. 14. Fecha apontando Ogum, que protagoniza a Parte 10 (Ep. 18).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oyá (P1, P3, P4, P5, P7) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA (ficha `PERSONAGENS_ANIME80.md` 4.10): mulher de ~32 anos, alta e forte, pele marrom-escura, SEM chifres, ojá coral #C8442F sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom #6B3A2A, capa marrom ao vento, braçadeiras de cobre, contas coral e marrons, alfanje na mão direita (ponta para baixo, em repouso), eruexim na esquerda. Gerar a folha antes de qualquer cena (o Ep. 14 P7/P8 já pede a mesma folha) |
| Xangô (P2, P4 ao fundo, P7; no P6 só como luz) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7), sem marcas faciais, oxê só em repouso |
| Ogum (P8, só de costas e longe) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): cabeça raspada, azul-escuro #1F3A68, mariô dourado, contas azuis, àdá na direita |
Sem povo nem Oduduwa neste episódio.

## 3. Lista de imagens
Novas (7), em `episodios/ep16/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_oya_sopro_fogo.png | P1 |
| B2_xango_jarro.png | P2 |
| B3_oya_campo.png | P3 |
| B4_oya_jarro.png | P4 |
| B5_oya_vento_chamas.png | P5 |
| B6_xango_porta.png | P7 |
| B7_ogum_forja_costas.png | P8 |
Reaproveitada: P6 = `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png` (a Oyó sob nuvens de trovão; o Ep. 14 gera primeiro). Referência de cenário opcional no P2 e P7: `ep14/.../B3_xango_trono.png` (mesmo salão).

## 4. Cartelas
- Abertura: "PARTE 9" (dourado, 50) + "OYÁ E O FOGO" / "DE XANGÔ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oyá" em L05, "Xangô" em L03, "Oyó" em L09, "Ogum" em L12.
- Final: "NA PARTE 10" / "A RIVALIDADE ENTRE OGUM E XANGÔ" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O fogo na boca da mulher   [L01, L02] · ~0,0 a 13,8 s (estimado)
Intenção: abrir com o mistério: uma mulher e um sopro de fogo luminoso, seguidos da pergunta de quem ela é.
Narração: L01 "Um dia, uma mulher provou o segredo do rei, e saiu fogo da sua boca." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_oya_sopro_fogo.png
Prompt da imagem: Oyá em meio-corpo (da cintura para cima), três quartos, no centro-esquerda, sobre um céu aberto dourado e coral. Queixo erguido, olhos abertos e calmos, surpresa serena (nunca fúria). Da boca entreaberta sai um sopro fino e luminoso de chamas douradas e coral, estilizado como luz e faíscas, suave, sem exagero. Pele marrom-escura, sem chifres, ojá coral #C8442F sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), capa marrom e saia coral levantadas pelo vento, braçadeiras de cobre, contas coral e marrons; eruexim na mão esquerda à altura do ombro, alfanje na direita, ponta para baixo, fora do foco. Fundo: capim e céu em vento, sem cidade. Rosto (boca em y 680 a 760) entre y 400 e 800. Canto inferior direito: capim e céu calmos. [ESTILO]. Referências ligadas: Oyá → C_oya.png. Sem coroa de torre, sem chifres, sem sangue.
Câmera (código): começa fechado na boca e recua para revelar: (0,40, 0,36, zoom 1,6) → (0,45, 0,5, zoom 1,0), ease out, os primeiros 6 s; depois deriva lenta até 13,8 s: → (0,47, 0,48, zoom 1,05).
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; glow dourado-coral na boca pulsando; partículas de brasa luminosa subindo; capa e ojá ao vento a 12 fps; glints no cobre; sem legenda de nome (o nome "Oyá" entra só no P3).
Som: vento fino e ascendente, estalo suave de brasa; sino quando o título entra; nota de mistério.
Continuidade: mesma Oyá do fim do Ep. 14; o sopro volta no P5 (agora maior).
Corte: seco (virada de cenário após a pausa longa).
Regras: fogo como luz, sem monstro e sem ira; sem rito. Luminoso. Ok.

### P02, O jarro guardado   [L03, L04] · ~15,6 a 27,2 s (estimado)
Intenção: o rei tem um segredo e o guarda com zelo; sem receita, sem mistério sombrio.
Narração: L03 "Numa das versões, Xangô guardava um preparo secreto, que lhe dava o fogo e o raio." L04 "Só ele conhecia o segredo, e o escondia com cuidado."
Imagem: NOVA B2_xango_jarro.png
Prompt da imagem: Salão interno do palácio de Oyó, vista de perfil, plano médio. Xangô à esquerda, de lado, coloca com as duas mãos um jarro de barro liso, com tampa, na ponta de uma prateleira de madeira entalhada e a cobre com um pano de algodão cru dobrado; olha para trás por cima do ombro, atento, com cuidado. Na prateleira, ao lado, cuias e potes comuns de uso diário (nada arranjado como altar, sem símbolos no jarro, nada de ingredientes à vista). Homem de ~35 anos, forte, pele marrom-escura, sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas e pequenos oxês em relevo, capa curta vermelha, pano vermelho e branco, faixa branca, contas, cobre; oxê (cobre) encostado na parede atrás, em repouso. Luz dourada entrando por uma abertura alta; madeira marrom quente, paredes de barro claro. Rosto entre y 400 e 800. Canto inferior direito: chão e esteira calmos. [ESTILO]. Referências ligadas: Xangô → C_xango.png; cenário ← ep14/.../B3_xango_trono.png (mesmo salão).
Câmera (código): travelling lateral que acompanha o gesto: (0,3, 0,5, zoom 1,2) → (0,55, 0,45, zoom 1,25), ease in-out, 11,6 s; em L04 aproxima do jarro: → (0,6, 0,42, zoom 1,4).
Cel: nenhum.
Luz e efeitos: feixe de luz dourada da abertura (`rays_layer`); poeira dourada; glints no cobre; legenda dourada "Xangô" em L03.
Som: silêncio de salão, madeira, barro encostando na madeira, tilintar de contas; trovão leve e distante em L03.
Continuidade: primeira aparição do jarro (volta no P4); salão do Ep. 14.
Corte: seco.
Regras: jarro comum, sem rótulo, sem ingredientes, sem receita; nada de rito ou oferenda; oxê em repouso; luminoso. Ok.

### P03, A senhora do vento   [L05, L06] · ~27,6 a 37,5 s (estimado)
Intenção: apresentar a curiosa e corajosa; heroica, não ameaçadora.
Narração: L05 "Oyá, a senhora do vento, era curiosa e muito corajosa." L06 "Ela via o poder do rei e queria entender de onde vinha."
Imagem: NOVA B3_oya_campo.png
Prompt da imagem: Oyá de pé em campo aberto, vista de baixo para cima (contra-plongée), corpo inteiro no centro-esquerda, a cabeça em y 450 a 800. Alta, forte, queixo erguido, olhar decidido e curioso voltado para longe à direita, sem chifres. Ojá coral #C8442F sob coroa de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos legíveis), saia coral e marrom em camadas e capa marrom levantadas por um vento forte, braçadeiras de cobre, contas coral e marrons, descalça. Eruexim (cabo de madeira escura com fio de cobre, rabo de crina escura) na mão esquerda erguido à altura do ombro; alfanje na mão direita, ponta para baixo, em repouso. Capim alto ondulando; ao longe, pequena, a cidade de muros claros de Oyó com um relâmpago dourado minúsculo no céu; céu de nuvens com topos dourados. Luz dourada de fim de tarde no rosto. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png. Sem coroa de torre, sem taça, sem palma.
Câmera (código): de baixo, sobe devagar até o rosto: (0,45, 0,65, zoom 1,05) → (0,45, 0,42, zoom 1,3), ease in-out, 9,9 s; em L06 vira (leve pan à direita) para a cidade: → (0,55, 0,45, zoom 1,25).
Cel: nenhum.
Luz e efeitos: capa, saia e ojá em seno a 12 fps (vento forte); capim ondulando; glints no cobre; partículas de folhas e poeira dourada; legenda dourada "Oyá" em L05.
Som: vento que cresce, assobio; sino leve na legenda; trovão baixo ao longe em L06.
Continuidade: mesma Oyá do P1; o vento é a assinatura dela (panos sempre levantados).
Corte: seco.
Regras: armas só em repouso; luminoso. Ok.

### P04, A curiosidade   [L07] · ~37,8 a 43,1 s (estimado)
Intenção: o momento da tentação, em silêncio: o rei sai, o jarro fica.
Narração: L07 "Um dia, quando Xangô se afastou, ela provou o que ele guardava."
Imagem: NOVA B4_oya_jarro.png
Prompt da imagem: Câmera por cima do ombro de Oyá, dentro do salão do palácio de Oyó. Em primeiro plano à esquerda, Oyá de costas e três quartos (ojá coral sob coroa de cobre com chorão coral fino e translúcido (olhos legíveis), capa marrom, ombro e braçadeira de cobre), com o eruexim pendurado no pulso esquerdo por uma tira de couro e o alfanje na direita, ponta para baixo, em repouso; a mão esquerda estendida, hesitante, até a tampa do jarro de barro liso na ponta da prateleira (a mesma do plano anterior; o pano de algodão cru dobrado ao lado). Ao fundo, na porta, Xangô de costas e pequeno, saindo do salão (coroa alta de cobre com contas vermelhas e brancas, capa curta vermelha), sem olhar para trás. Luz dourada da abertura alta e da porta. Jarro no centro-esquerda (y 800 a 1050). Canto inferior direito: chão e esteira calmos. [ESTILO]. Referências ligadas: Oyá → C_oya.png; Xangô → C_xango.png. Nada é bebido nem comido na imagem; a tampa continua fechada.
Câmera (código): aproxima do jarro por cima do ombro: (0,35, 0,5, zoom 1,0) → (0,45, 0,58, zoom 1,4), ease in-out, 5,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada na luz da porta; glint no cobre; ojá e capa mexendo de leve (brisa de dentro); glow quente suave no jarro no fim.
Som: passos de Xangô se afastando e sumindo; silêncio; respiração do vento na porta.
Continuidade: o jarro do P2; Xangô sai pela porta pela qual voltará no P7.
Corte: seco.
Regras: sem receita, sem ingrediente, sem gesto de rito; o ato de provar fica fora de quadro. Luminoso. Ok.

### P05, O vento gira, as chamas saem   [L08] · ~43,4 a 49,9 s (estimado)
Intenção: o clímax: o poder acende nela, empolgante e belo.
Narração: L08 "Na mesma hora, o vento girou ao seu redor, e chamas saíram de sua boca."
Imagem: NOVA B5_oya_vento_chamas.png
Prompt da imagem: Oyá em corpo inteiro, ligeiramente de baixo, no centro-esquerda do salão aberto do palácio (parte do telhado aberta para o céu dourado). Um grande redemoinho de vento em espiral, feito de luz branca e dourada, folhas e poeira, gira ao redor dela do chão ao alto; panos, ojá coral e coroa de cobre com chorão coral fino e capa marrom girando no vento; braços um pouco abertos, eruexim na esquerda, alfanje na direita ponta para baixo. Da boca, um jorro de chamas douradas e coral estilizadas como luz e faíscas. Expressão de espanto e vigor, olhos abertos, sem fúria e sem dor. Tudo claro e vivo, nada sombrio. Cabeça entre y 450 e 800. Canto inferior direito: espiral e céu calmos (sem rosto, sem mão). [ESTILO]. Referências ligadas: Oyá → C_oya.png. Sem chifres, sem coroa de torre.
Câmera (código): "gira ao redor", rápida: pan lateral com parallax (0,3, 0,5, zoom 1,2) → (0,62, 0,45, zoom 1,3), ease in-out, 6,5 s; tremida de 6 px por 8 quadros no instante da chama.
Cel: nenhum.
Luz e efeitos: flash branco-dourado curto no início; partículas em espiral ao redor dela (rotação em código, horário); `rays_layer` coral e dourado; glow nas chamas; panos em seno rápido a 12 fps.
Som: vento rodopiando que sobe; "fuuush" de chama suave; nota de energia que sobe e fecha.
Continuidade: o sopro do P1 agora grande; mesmo salão do P2 e P4.
Corte: seco.
Regras: chamas só como luz estilizada; sem dor e sem destruição. Luminoso. Ok.

### P06, Raios sobre Oyó   [L09] · ~50,3 a 55,5 s (estimado)
Intenção: a consequência vira céu: o fogo agora é dos dois.
Narração: L09 "Raios riscaram o céu de Oyó. O fogo agora também era dela."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png` (Oyó sob nuvens de trovão com topos dourados). Se o P1 do Ep. 14 não existir ainda, gerar antes.
Câmera (código): sobe rápido pelo céu (inverso do Ep. 14): (0,45, 0,75, zoom 1,4) → (0,5, 0,2, zoom 1,05), ease in, 5,2 s; tremida leve de 6 px por 8 quadros a cada trovão (2 vezes).
Cel: nenhum.
Luz e efeitos: 3 flashes branco-dourados curtos (riscos de raio desenhados em código, finos, dourados e brancos, vindos das nuvens); luz vermelha e branca (Xangô) e coral (Oyá) alternando nas bordas das nuvens (glow); glints; partículas de luz; legenda dourada "Oyó".
Som: trovão grave e um menor; vento forte; nota de majestade que sobe.
Continuidade: a mesma Oyó do Ep. 14 P1 (muros claros, palácio de telhado alto).
Corte: seco.
Regras: raio só no céu, nunca atinge pessoas ou casas; luminoso. Ok.

### P07, O rei volta e entende   [L10, L11] · ~55,9 a 68,4 s (estimado)
Intenção: do susto à aceitação: o rei divide o fogo, sem briga.
Narração: L10 "Quando Xangô voltou e viu, ficou espantado, e depois entendeu." L11 "O poder era grande demais para um só, e Oyá passou a dominar o raio ao lado dele."
Imagem: NOVA B6_xango_porta.png
Prompt da imagem: Câmera frontal, na altura do peito. Xangô na porta alta do salão do palácio de Oyó, em primeiro plano no centro-esquerda, de frente, do joelho para cima: homem de ~35 anos, forte, pele marrom-escura, sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, faixa branca, oxê (cobre) na mão direita pendendo ao lado do corpo, em repouso. Expressão serena de quem acaba de entender: sobrancelhas ainda levemente erguidas, queixo se erguendo. Atrás dele, no salão iluminado de dourado, no meio da altura à direita (y 550 a 1000, acima da janela de Libras), Oyá de pé, pequena, com o vento girando em fios de luz dourada e coral ao redor dela e pequenas faíscas, ojá coral e coroa de cobre com chorão coral fino, capa marrom ao vento. Raios dourados finos no céu pela abertura do teto. Rosto de Xangô entre y 400 e 800. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png; Oyá → C_oya.png.
Câmera (código): frontal, lenta: em L10 empurra para o rosto: (0,4, 0,5, zoom 1,0) → (0,4, 0,38, zoom 1,35); em L11 recua e abre para os dois: → (0,5, 0,5, zoom 1,05), ease in-out, 12,5 s no total.
Cel: nenhum.
Luz e efeitos: faíscas e fios de vento em volta de Oyá (partículas); capa de Xangô em seno leve; glints no cobre; glow dourado nas bordas dos dois; um flash branco curto em L11 ("ao lado dele").
Som: passos de Xangô parando; vento baixo; suspiro; trovão suave que vira acorde caloroso em L11.
Continuidade: a porta é a do P4; Oyá e Xangô lado a lado fecham o conflito.
Corte: seco.
Regras: sem briga; oxê em repouso; luminoso. Ok.

### P08, Ogum na forja   [L12] · ~70,1 a 76,7 s (estimado)
Intenção: o gancho: alguém não gostou; mostrar sem ameaça.
Narração: L12 "Mas havia alguém que não gostou: o ferreiro Ogum. Isso fica para a próxima parte."
Imagem: NOVA B7_ogum_forja_costas.png
Prompt da imagem: Interior de uma forja de barro, à distância, em plano geral: Ogum de costas, no centro-esquerda, junto à bigorna, sem martelar, de ombros largos e parado, cabeça levemente erguida olhando pela janela larga para um céu com um relâmpago dourado ao longe. Cabeça raspada, pele marrom-escura, calça curta e faixa azul-escuro #1F3A68, mariô dourado no pescoço, cintura e braços, contas azuis, braceletes de ferro; o àdá (facão) pendurado na parede ao lado dele (em repouso). Fornalha de barro com brasa laranja viva, faíscas azul-claras subindo, foles, luz dourada do fim da tarde. Luminoso e acolhedor, sem escuridão. Ogum entre y 450 e 1000. Canto inferior direito: chão de terra batida calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; cenário ← ep11/.../B1_forja_acesa.png (mesma forja).
Câmera (código): aproxima devagar: (0,45, 0,5, zoom 1,0) → (0,42, 0,48, zoom 1,4), ease in-out, 6,6 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow laranja pulsando na brasa; faíscas azul-claras subindo (partículas); fumaça fina; legenda dourada "Ogum"; fade suave para dourado na cartela.
Som: crepitar de brasa, fole respirando, martelo ao longe; nota de suspense curta; silêncio na cartela.
Continuidade: a forja do Ep. 11; Ogum igual ao do Ep. 10/11 (azul-escuro).
Corte: fade para a cartela final.
Regras: ferreiro parado, sem ira e sem arma erguida; luminoso. Ok.

## 5. Notas para o Vinicius
- Chamas na boca de Oyá (L01 e L08) vêm da narração; foram desenhadas como sopro de luz dourada e coral, sem ira e sem monstro. A ficha de Xangô proíbe fogo na boca dele, não a de Oyá, mas confirmar o gosto.
- "Preparo secreto": só um jarro liso e tampado; o ato de provar fica fora de quadro; sem receita nem ingredientes.
- No P4, o eruexim fica pendurado no pulso esquerdo por uma tira de couro (variante de pose, para liberar a mão); conferir se a folha da Oyá permite.

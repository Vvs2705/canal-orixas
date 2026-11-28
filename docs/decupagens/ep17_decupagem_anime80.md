# Decupagem anime80 · Ep. 17, Origens: Oyá, a mulher búfalo

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep17/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. O roteiro põe L01 e L02 no mesmo plano P1 "capim"; aqui viram dois planos (P1 búfalo e P2 mulher) para mostrar a transformação sem depender de animação de corpo.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Luz sempre de fim de tarde dourado, nunca noite fechada; o "noite/entardecer" do roteiro vira pôr do sol rosa e dourado.

## 1. Ficha do episódio
- Série: Origens: Oyá (Iansã). Título: "A mulher búfalo (Oyá)". Duração estimada: ~80,1 s de fala + 7 s de cartela = ~87,1 s (alvo 1:10 a 1:30). 169 palavras, 12 falas.
- 9 planos (o P1 "capim" do roteiro vira dois: o búfalo e a mulher).
- Continuidade: Origens ímpar, depois do Ep. 15 (Xangô); mesma assinatura (título "ORIGENS", herói sozinho olhando o horizonte no fim). Pareia com o Ep. 16 (Parte 9) e abre a ponte para a Parte 10 (Ep. 18), em que Ogum e Xangô disputam Oyá. Oyá e Ogum são os de `C_oya.png` e `C_ogum.png`. Ogum aqui é o caçador, sem arma nova (só o àdá da ficha, em repouso).

```python
GROUPS = [['L01'], ['L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Búfalo (P1, P7 como sombra de vento e P9 como nuvem) | `episodios/ep17/anime80/arte/cenarios/C_bufalo.png` | CRIAR FOLHA (ficha 4.11): búfalo-da-floresta africano, compacto e pesado, pelagem marrom-avermelhada #6B3A2A com reflexos coral #C8442F, focinho e patas mais escuros, chifres curtos curvados para trás, olhar calmo e inteligente, olhos castanhos (nunca vermelhos). Animal digno e natural, sem sangue, sem ferida, sem tourada |
| Oyá (P2 a P9) | `episodios/ep16/anime80/arte/cenarios/C_oya.png` | CRIAR FOLHA no Ep. 16 (ficha 4.10): ojá coral #C8442F sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom #6B3A2A, capa marrom ao vento, cobre, SEM chifres, alfanje (direita, ponta para baixo) e eruexim (esquerda) |
| Ogum (P3, P4, P5, P6) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): cabeça raspada, azul-escuro #1F3A68, mariô dourado, contas azuis, àdá na direita |
| Filhos (P5, P6) | sem folha própria | CRIAR FOLHA (grupo, sem rosto detalhado): nove crianças de 2 a 12 anos, variadas em altura e pano (algodão cru #D8C7A3, ocre #B88A4E, índigo desbotado #3C5A6B), pele marrom-escura, descalças; sem vermelho puro e sem azul-escuro de Ogum. Baseado em `PERSONAGENS_ANIME80.md` 4.14 (povo, cores) e `PERSONAGENS.md`; gerar uma imagem-modelo do grupo antes ou usar B5 como referência para B6 |
| Pele do búfalo (P2 a P7) | arte de cenário, mesma cor da pelagem | peça de cenário (ficha 4.11); sem folha |

## 3. Lista de imagens
Novas (9), em `episodios/ep17/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_bufalo_capim.png | P1 |
| B2_oya_surge.png | P2 |
| B3_ogum_capim.png | P3 |
| B4_pele_escondida.png | P4 |
| B5_nove_filhos.png | P5 |
| B6_crianca_cesto.png | P6 |
| B7_oya_veste_pele.png | P7 |
| B8_niger_aereo.png | P8 |
| B9_oya_horizonte.png | P9 |
Reaproveitadas: nenhuma imagem pronta (lugares novos: beira da mata, casa do casal, Níger). Referência de estilo opcional para B3: `ep10/.../B7_ogum_avanca.png` (capim e mata em luz dourada). Se o orçamento apertar: fundir P1 e P2 numa só imagem (B2) e ficar com 8 novas.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "A MULHER BÚFALO" / "(OYÁ)" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ogum" em L03, "Oyá" em L06, "Iansã" em L07, "Níger" em L11.
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 10" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O búfalo na beira da mata   [L01] · ~0,0 a 5,2 s (estimado)
Intenção: abrir com um animal belo e calmo na luz dourada: o mistério antes da transformação.
Narração: L01 "Na beira da mata, um búfalo tirou a pele e virou mulher."
Imagem: NOVA B1_bufalo_capim.png
Prompt da imagem: Câmera baixa, na altura do capim. Um búfalo-da-floresta africano compacto e pesado, de três quartos frontais, no centro-esquerda, parado na beira de uma mata verde-dourada, com capim alto e flores amarelas ao redor. Pelagem marrom-avermelhada #6B3A2A com reflexos coral #C8442F onde pega o sol, chifres curtos curvados para trás, olhar calmo e inteligente, olhos castanhos com brilho pequeno; cabeça levemente erguida ao vento, como quem escuta. Pôr do sol rosa e dourado atrás da mata; luz de recorte dourada nas costas e nos chifres; poeira dourada no ar. Animal digno e natural, sem ferida, sem sangue. Cabeça entre y 600 e 950. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: búfalo → C_bufalo.png.
Câmera (código): empurra devagar: (0,45, 0,6, zoom 1,0) → (0,42, 0,55, zoom 1,25), ease in-out, 5,2 s.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; capim ondulando a 12 fps; partículas de poeira dourada; no fim, poeira dourada se adensa (a dissolução do roteiro) e leva ao P2.
Som: vento no capim, insetos de fim de tarde, um sopro de narina; sino quando o título entra.
Continuidade: a mesma beira de mata e luz do P2; a poeira do fim liga ao plano seguinte.
Corte: fusão de poeira dourada (1 s) para o P2.
Regras: animal sem violência; luminoso. Ok.

### P02, A mulher sai da pele   [L02] · ~5,6 a 12,5 s (estimado)
Intenção: a transformação já acontecida: a mulher forte e calma, a pele caída como um pano.
Narração: L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B2_oya_surge.png
Prompt da imagem: No mesmo lugar do plano anterior (beira da mata, capim alto, pôr do sol rosa e dourado), Oyá de pé no centro-esquerda, de corpo inteiro, de frente em três quartos, acabando de sair da pele do búfalo: uma grande pele marrom-avermelhada #6B3A2A com reflexos coral cai como um pano pesado dos ombros dela até o chão em volta dos pés, os dois chifres curtos da pele caídos ao lado; poeira dourada no ar. Mulher de ~32 anos, alta, forte, pele marrom-escura, sem chifres, queixo firme, olhar calmo e decidido para a frente, ojá coral #C8442F sob coroa (adê) de cobre com chorão de contas coral fino, espaçado e translúcido até a altura do nariz (olhos e expressão legíveis), saia coral e marrom, capa marrom, braçadeiras de cobre, contas coral e marrons, descalça; alfanje na direita (ponta para baixo) e eruexim na esquerda (à altura do ombro). Rosto entre y 400 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png; pele ← mesma cor de C_bufalo.png. Sem sangue, sem cena de corte, sem nudez.
Câmera (código): sobe do chão ao rosto: (0,45, 0,72, zoom 1,05) → (0,45, 0,42, zoom 1,25), ease in-out, 6,9 s.
Cel: nenhum.
Luz e efeitos: poeira dourada que vem do plano anterior e se dissipa nos primeiros 2 s; capa e ojá ao vento a 12 fps; glints no cobre; legenda: nenhuma.
Som: vento que muda de tom, um sopro grave que vira uma nota calma; sino suave.
Continuidade: mesma luz e mesmo capim do P1; a pele no chão volta no P3 (dobrada).
Corte: seco (virada de cenário após a pausa longa).
Regras: pele só como peça de tecido pesado; sem sangue; luminoso. Ok.

### P03, O caçador no capim   [L03, L04] · ~14,3 a 27,2 s (estimado)
Intenção: alguém vê, em segredo; a mulher segue, de cabeça erguida, sem saber.
Narração: L03 "Numa das versões, um caçador chamado Ogum viu tudo, escondido no capim alto." L04 "Ela guardou a pele num canto da mata e seguiu, de cabeça erguida, rumo ao mercado."
Imagem: NOVA B3_ogum_capim.png
Prompt da imagem: Câmera por cima do ombro de Ogum, ao nível do capim alto. Em primeiro plano à esquerda, Ogum agachado atrás do capim, de costas e três quartos, olhando por entre as hastes: cabeça raspada, pele marrom-escura lisa, ombros largos, calça curta e faixa azul-escuro #1F3A68, mariô dourado no pescoço e nos braços, contas azuis, o àdá na mão direita pousado no chão ao lado, em repouso; expressão atenta e espantada, não ameaçadora. Ao fundo à direita, menor e nítida, Oyá de pé no meio do capim dobrando com cuidado a pele marrom-avermelhada e deixando-a ao pé de uma árvore baixa da beira da mata (ojá coral e coroa de cobre com chorão coral fino, saia coral e marrom, capa marrom). Pôr do sol rosa e dourado, luz de recorte nas pontas do capim. Ogum com a cabeça entre y 450 e 800; Oyá em y 600 a 1050, x abaixo de 650. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Oyá → C_oya.png. Sem arco, sem lança, sem presa; sem sangue.
Câmera (código): em L03 empurra pelo capim para Ogum: (0,3, 0,55, zoom 1,0) → (0,32, 0,5, zoom 1,25); em L04 desliza para a direita acompanhando Oyá que se afasta para o mercado: → (0,6, 0,5, zoom 1,15), ease in-out, 12,9 s no total.
Cel: nenhum.
Luz e efeitos: capim em primeiro plano balançando (camada extra, seno a 12 fps) para dar profundidade; poeira dourada; glints no ferro do àdá e no cobre; legenda dourada "Ogum" em L03.
Som: vento no capim, respiração baixa de Ogum, passos de Oyá se afastando, ao longe um burburinho de mercado em L04.
Continuidade: o mesmo capim e a mesma luz do P1 e P2; a árvore baixa onde a pele fica é a mesma do P4 (casa).
Corte: seco.
Regras: Ogum é o caçador observando; sem armas apontadas; luminoso. Ok.

### P04, A pele escondida   [L05, L06] · ~27,6 a 39,7 s (estimado)
Intenção: o gesto que muda tudo: a pele escondida e a mulher que vira Oyá.
Narração: L05 "O caçador, encantado, pegou a pele e escondeu em casa." L06 "Sem a pele, a mulher não podia voltar para a mata. Ficou, e seu nome era Oyá."
Imagem: NOVA B4_pele_escondida.png
Prompt da imagem: Interior de uma casa de barro simples ao fim da tarde, luz dourada entrando pela porta aberta à direita. Em primeiro plano à esquerda, Ogum de costas e três quartos, curvado, guardando com cuidado a pele dobrada marrom-avermelhada dentro de um grande cesto trançado no canto da casa (cabeça raspada, mariô dourado, calça e faixa azul-escuro #1F3A68, contas azuis, àdá apoiado na parede, em repouso). Na porta ao fundo, Oyá de perfil, parada, olhando pela porta a mata ao longe, ojá coral sob coroa de cobre com chorão coral fino e translúcido (olhos legíveis), capa marrom, em silhueta clara de recorte dourado (rosto de perfil, expressão de saudade serena, sem tristeza pesada). Pelo vão da porta, a mata verde-dourada e o céu rosa. Cesto no centro-esquerda (y 750 a 1050); Oyá no terço de cima, x abaixo de 650. Canto inferior direito: chão de terra batida calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Oyá → C_oya.png. Sem rito, sem oferenda: só um cesto doméstico.
Câmera (código): lenta, recua da pele para a porta: (0,3, 0,6, zoom 1,3) → (0,5, 0,45, zoom 1,0), ease in-out, 12,1 s; em L06 empurra suave para Oyá na porta: → (0,55, 0,35, zoom 1,25).
Cel: nenhum.
Luz e efeitos: feixe de luz dourada da porta (`rays_layer`); poeira dourada; glints; legenda dourada "Oyá" em L06; capa de Oyá em brisa leve.
Som: fibra do cesto, tecido arrastando, silêncio; vento na porta; nota melancólica suave mas calorosa.
Continuidade: Ogum igual ao P3; casa é a do P5 e P6.
Corte: seco.
Regras: cena doméstica, sem violência e sem rito; luminoso. Ok.

### P05, Nove filhos   [L07, L08] · ~40,0 a 52,5 s (estimado)
Intenção: uma família de verdade: amor, calor e um pedido de segredo.
Narração: L07 "Os dois tiveram nove filhos. Por isso ela também é chamada de Iansã, a mãe de nove." L08 "O caçador pediu às crianças que guardassem o segredo da pele."
Imagem: NOVA B5_nove_filhos.png
Prompt da imagem: Pátio de terra batida diante da casa de barro, ao fim da tarde, luz dourada e quente, capim e mata ao fundo. No centro-esquerda, Ogum ajoelhado numa perna, de frente em três quartos, com um dedo na frente dos lábios num pedido de silêncio, sorrindo com ternura; cabeça raspada, mariô dourado, calça e faixa azul-escuro, contas azuis, sem arma (o àdá encostado na parede da casa, longe). À volta dele, nove crianças de idades de 2 a 12 anos, alturas e panos variados (algodão cru, ocre, índigo desbotado), contadas com clareza (cinco à frente, quatro atrás), todas ouvindo atentas, rostos simples e vivos. Ao fundo à direita, bem pequena, Oyá de costas ao lado da porta, em ojá coral e coroa de cobre com chorão coral fino, sem ver a cena. Rostos no terço de cima (y 450 a 850). Canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png; Oyá → C_oya.png; crianças ← grupo (CRIAR FOLHA). Sem vermelho puro nas crianças.
Câmera (código): em L07 abre sobre a família: (0,45, 0,5, zoom 1,0) → (0,4, 0,45, zoom 1,15); em L08 empurra para Ogum e os pequenos: → (0,35, 0,4, zoom 1,4), ease in-out, 12,5 s.
Cel: nenhum.
Luz e efeitos: poeira dourada; glints; legenda dourada "Iansã" em L07; partículas douradas leves.
Som: risinhos de crianças ao fundo, pássaros, voz baixa de Ogum sem palavras; música calorosa.
Continuidade: a casa do P4; as nove crianças voltam no P6 em close.
Corte: seco.
Regras: família; sem rito; luminoso. Ok.

### P06, O segredo escapa   [L09] · ~52,9 a 57,2 s (estimado)
Intenção: a inocência que quebra o segredo, sem culpa: suspense curto.
Narração: L09 "Mas um dia, brincando, os filhos deixaram o segredo escapar."
Imagem: NOVA B6_crianca_cesto.png
Prompt da imagem: Câmera baixa, na altura das crianças, dentro da casa de barro. No centro-esquerda, três crianças de ~6, 8 e 10 anos, de frente e em três quartos, brincando e rindo; a do meio, uma menina de ~8 anos, aponta com o dedo, num susto alegre, para o grande cesto trançado no canto (a mesma do plano anterior, tampado, no centro-esquerda do fundo). Panos de algodão cru, ocre e índigo desbotado. Luz dourada do fim da tarde entrando pela porta, poeira dourada no ar; ao fundo, na porta, uma faixa de coral (o ojá de Oyá) apenas começando a aparecer, desfocada. Rostos entre y 450 e 850. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: crianças ← B5_nove_filhos.png; casa ← B4_pele_escondida.png.
Câmera (código): vai da menina ao cesto: (0,35, 0,45, zoom 1,2) → (0,5, 0,55, zoom 1,4), ease in-out, 4,3 s.
Cel: nenhum.
Luz e efeitos: poeira dourada; glint; um brilho suave de coral aparecendo na porta no fim.
Som: risadas que baixam; sussurro; silêncio de suspense; passo leve na porta.
Continuidade: o cesto do P4; a faixa coral na porta liga ao P7.
Corte: seco.
Regras: crianças em brincadeira, sem perigo; luminoso. Ok.

### P07, Oyá veste a pele e corre   [L10] · ~57,6 a 65,4 s (estimado)
Intenção: o clímax: liberdade; a mulher e o vento viram um só.
Narração: L10 "Oyá achou a pele, vestiu-a e correu para o capim. Mas já não era só búfalo: era vento."
Imagem: NOVA B7_oya_veste_pele.png
Prompt da imagem: Oyá em plena corrida para o capim alto, corpo inteiro de três quartos, em ângulo ligeiramente baixo, no centro-esquerda, a pele marrom-avermelhada #6B3A2A com reflexos coral como uma grande capa em torno dos ombros, voando para trás, sem partes de cabeça de animal; ojá coral e coroa de cobre com chorão coral fino, saia coral e marrom, braçadeiras de cobre, queixo erguido, olhar livre e feliz, alfanje e eruexim na posição da folha. Em volta dela e atrás, o capim alto se dobra em ondas e o vento forma redemoinhos de poeira dourada e coral, e dentro do redemoinho, atrás dela, a silhueta transparente e luminosa de um búfalo feita só de vento e luz. Céu rosa e dourado. Rosto entre y 450 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png; búfalo (silhueta de vento) ← C_bufalo.png. Sem sangue, sem fúria.
Câmera (código): acompanha a corrida, da esquerda para a direita: (0,3, 0,5, zoom 1,15) → (0,6, 0,48, zoom 1,3), ease in, 7,8 s; tremida leve de 4 px contínua; no fim, vira para o redemoinho.
Cel: nenhum.
Luz e efeitos: capa e panos em seno rápido a 12 fps; capim em ondas; partículas de poeira e folhas em espiral; flash dourado suave em L10 ("era vento"); glints no cobre.
Som: passos rápidos no capim, vento crescendo, um sopro de búfalo que vira assobio de vento.
Continuidade: Oyá igual à ficha; capim do P1 e P3.
Corte: seco.
Regras: pele como capa de pano; luminoso. Ok.

### P08, Vento e rio   [L11] · ~65,8 a 73,2 s (estimado)
Intenção: o mundo reconhece: o vento vira rio.
Narração: L11 "Ela virou a senhora dos ventos e das tempestades, e o rio Níger leva o seu nome."
Imagem: NOVA B8_niger_aereo.png
Prompt da imagem: Plano aéreo vertical, de cima e levemente inclinado. No alto à esquerda, um redemoinho de vento dourado e coral sobre a mata; dele uma faixa larga de rio se abre e desce em curvas amplas para o centro e a direita-abaixo, um rio largo e calmo em tons de coral e azul-claro que refletem o pôr do sol, com margens de mata verde e capim, bancos de areia clara, canoas pequenas, algumas aldeias minúsculas à beira d'água. Nuvens de tempestade com topos dourados e um relâmpago dourado ao longe no alto. Claro e vivo. O redemoinho no centro-esquerda (y 400 a 800). Canto inferior direito: rio calmo. [ESTILO]. Sem personagens em close. Referência de cor: Oyá → C_oya.png (coral e marrom).
Câmera (código): desce acompanhando o rio: (0,4, 0,25, zoom 1,0) → (0,55, 0,7, zoom 1,4), ease in-out, 7,4 s.
Cel: nenhum.
Luz e efeitos: sweep dourado correndo pelo rio; partículas em espiral no redemoinho; reflexos brilhando; legenda dourada "Níger"; um flash dourado de relâmpago.
Som: vento forte que se acalma em água corrente; trovão distante; nota de grandeza.
Continuidade: o vento do P7 que vira o rio; o céu de tempestade volta no P9.
Corte: seco.
Regras: sem personagem desenhada; luminoso. Ok.

### P09, A mulher e o horizonte   [L12] · ~74,9 a 80,1 s (estimado)
Intenção: fecho de Origens: a heroína sozinha, olhando longe, e o gancho para os dois guerreiros.
Narração: L12 "E o vento dessa mulher ainda mudaria a vida de dois guerreiros."
Imagem: NOVA B9_oya_horizonte.png
Prompt da imagem: Oyá de costas e em três quartos, de pé no centro-esquerda sobre uma colina de capim alto, olhando um horizonte de pôr do sol dourado e rosa; ojá coral sob coroa de cobre com chorão coral fino e translúcido (olhos legíveis), capa marrom e saia coral e marrom voando ao vento, braçadeiras de cobre; alfanje na direita (ponta para baixo) e eruexim na esquerda, em repouso. No céu à frente, um céu de tempestade luminoso, com nuvens de topos dourados e uma nuvem em forma suave de búfalo se desfazendo no vento; um relâmpago dourado minúsculo ao longe. O capim ondula em ondas largas. Cabeça entre y 450 e 750. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oyá → C_oya.png. Sem chifres na mulher; a nuvem é só nuvem.
Câmera (código): recua: (0,5, 0,45, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: capa e panos em seno a 12 fps; capim ondulando; glow dourado do horizonte; partículas de folhas e poeira; fade suave para dourado na cartela.
Som: vento forte e assobiado, trovão baixo ao longe; nota longa e quente; silêncio na cartela.
Continuidade: repete a assinatura de Origens; aponta para a Parte 10 (Ogum e Xangô).
Corte: fade para a cartela final.
Regras: armas só em repouso; luminoso, nunca sombrio. Ok.

## 5. Notas para o Vinicius
- Oyá sai da pele com a ficha completa (alfanje e eruexim), para a imagem de referência ligada ficar fiel; se preferir uma Oyá "recém-chegada" sem armas, é variante a combinar antes de gerar.
- A transformação (P1 búfalo, P2 mulher) foi dividida em dois planos com fusão de poeira dourada, para o público ver a mudança sem animação de corpo.
- Níger: o roteiro marca "a conferir" (Ellis 1894); a imagem só mostra um rio largo, sem texto.

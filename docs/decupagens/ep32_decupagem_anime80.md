# Decupagem anime80 · Ep. 32, A Criação, Parte 17: Oxóssi e o pássaro gigante

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep32/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de festa, susto e alívio, sem violência: o pássaro gigante é um perigo da natureza, de plumagem cinza-azulada CLARA com reflexos prateados, sem olho vermelho nem garra de monstro; o "escureceu o céu" do roteiro vira uma sombra suave lilás-pérola, com luz dourada ainda passando pelas bordas das asas. As flechas dos caçadores são arcos de luz dourada que caem longe, sem atingir ninguém; a flecha de Oxóssi é um traço dourado de luz, e o pássaro apenas se levanta e vai embora (sem ferida, sem queda, sem sangue). Oxóssi aparece parado, de arco baixo, olhando o céu: nunca em golpe, nunca em pose de rito.

## 1. Ficha do episódio
- Série: A Criação, Parte 17 (arco "A mata e as folhas", 1 de 3). Título: "Oxóssi e o pássaro gigante". Duração estimada: ~77,1 s de fala + 7 s de cartela = ~84,1 s (alvo 1:10 a 1:30), estimada. 162 palavras, 12 falas.
- 9 planos. O roteiro tem 8 planos; o P7 dele (arco e flecha) vira dois aqui (P7 e P8: Oxóssi esperando; a flecha e o pássaro que parte), para dar uma imagem ao momento-chave. Total 9 planos; a pausa longa de 1,4 s cai depois de L02 (troca de cena para a festa) e antes de L12.
- Continuidade: A Criação contínua, Parte 17, depois da Parte 16 (Ep. 30, Oxumaré), cuja cartela anuncia este episódio, e logo depois do Origens do Ep. 31, cujo P7 mostra a sombra de asas sobre um reino: o P1 daqui retoma esse reino visto de baixo. Abre o arco da mata: o P9 vira o olhar para a mata e liga com a Parte 18 (Ep. 34, Ossaim). Oxóssi é o da folha do Ep. 29. O rei e a cidade não têm nome na narração e não ganham legenda.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09'], ['L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxóssi (P6, P7, P8 pequeno, P9 de relance) | `episodios/ep29/anime80/arte/cenarios/C_oxossi.png` (nome previsto; a folha nasce no Ep. 29, conferir com a decupagem dele) | CRIAR FOLHA no Ep. 29 (ficha 4.18 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` ficha 19 e `REFERENCIAS_VISUAIS.md`): homem esguio e alto de uns 30 anos, músculos de corredor, pele marrom-escura quente, rosto atento e calado, cabelo curto preto e crespo, SEM marcas faciais; saiote e calça curta azul-turquesa `#1E9AA0` (cor dominante) com pano verde `#2F6B3A` sobre o ombro e a cintura e faixa de couro marrom `#7A5230`; chapéu baixo de couro com faixa de contas turquesa (rosto visível, sem chorão); contas turquesa no pescoço; capanga de couro a tiracolo; arco de caça de madeira escura com reforços de metal na mão ESQUERDA, sempre baixo, e uma única flecha longa de ponta de ferro na mão DIREITA; descalço ou sandália de couro. Eruquerê (cabo curto de couro com contas turquesa e rabo de crina clara) preso na faixa da cintura, porque a mão direita leva a flecha única; sem decoração de assentamento. Nunca golpe, nunca arco erguido contra uma pessoa |
| Pássaro gigante (P1, P3, P5 ao longe, P8) | `episodios/ep32/anime80/arte/cenarios/C_passaro_gigante.png` | CRIAR FOLHA (ficha 23 de `PERSONAGENS.md`, com ajuste de cor): ave de rapina de envergadura imensa, plumagem cinza-azulada CLARA `#8EA6B8` com reflexos prateados e pérola nas pontas (nunca escura), bico forte e curvo cor de palha `#C9A66B`, olho de âmbar sereno e medidor (nunca vermelho, nunca brilhante), garras de ave normal; de frente e de perfil de asas abertas; fundo cinza liso. Sinistra só pela escala, não por monstruosidade; sem ligação com bruxaria |
| Rei (P2, P3 pequeno, P4 ao fundo) | `episodios/ep32/anime80/arte/cenarios/C_rei_festa.png` | CRIAR FOLHA (ficha 4.23 do `PERSONAGENS_ANIME80.md`; rei sem nome da narração, para não confundir com Xangô): homem de uns 50 anos, corpulento e de porte nobre, pele marrom-escura, rosto cordial; túnica longa de algodão cru `#D8C7A3` com bordado ocre `#B88A4E` e um pano índigo desbotado `#3C5A6B` sobre o ombro; gorro baixo de contas ocre e marfim (sem coroa cônica, sem vermelho, sem ouro vistoso); cetro nenhum; descalço ou sandália. NUNCA vermelho e branco (é de Xangô) |
| Povo da festa e caçadores (P1 pequeno, P2, P3, P4, P5, P6) | `episodios/ep14/anime80/arte/cenarios/C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): algodão cru, ocre, índigo desbotado, terra; sem vermelho puro, sem azul-escuro. Variar idade, porte e pano a cada plano; no P2 mais cores nos tecidos de festa (amarelo, verde, laranja suave). Caçadores (P4, P5): o mesmo povo, 5 homens fortes, faixa de couro cruzada, aljava de couro nas costas com flechas, arco de madeira baixo ao lado do corpo; sem armadura, rostos sérios e variados |
Sem Obatalá, sem Ogum, sem orixás além de Oxóssi. Olodumarê não aparece. Oyó não é a cidade deste episódio (a cidade do rei é outra, sem nome).

## 3. Lista de imagens
Novas (9), em `episodios/ep32/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_sombra_cidade.png | P01 |
| B2_praca_festa.png | P02 |
| B3_passaro_palacio.png | P03 |
| B4_cacadores_fila.png | P04 |
| B5_flechas_no_ceu.png | P05 |
| B6_oxossi_chega.png | P06 |
| B7_oxossi_espera.png | P07 |
| B8_flecha_luz.png | P08 |
| B9_praca_dourada_mata.png | P09 |
Reaproveitadas: nenhuma imagem pronta serve (a cidade, a festa e o pássaro são novos). Referência de cenário ligada: `ep31/.../B7_horizonte_reino.png` (o reino ao fim da tarde e a sombra de asas) no P1; a praça e o palácio do P2 são o cenário-base dos P3 a P9 (ligar `B2_praca_festa.png` neles). Folhas a gerar antes das cenas: `C_oxossi.png` (Ep. 29), `C_passaro_gigante.png`, `C_rei_festa.png`.

## 4. Cartelas
- Abertura: "PARTE 17" (dourado, 50) + "OXÓSSI E O" / "PÁSSARO" / "GIGANTE" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxóssi" em L09.
- Final: "NA PARTE 18" / "OSSAIM E O SEGREDO DAS FOLHAS" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, A sombra sobre a cidade   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: Abrir com o susto grande e bonito: um pássaro tão enorme que a cidade inteira fica à sombra de suas asas.
Narração: L01 "Um pássaro tão grande que escureceu o céu de uma cidade inteira." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_sombra_cidade.png
Prompt da imagem: Praça de terra batida de uma cidade de casas de barro claro, vista de baixo para cima, plano geral vertical, fim de tarde dourado: no alto, ocupando quase todo o céu azul-claro, as asas abertas de um pássaro gigante de plumagem cinza-azulada clara com reflexos prateados e pérola, bico curvo cor de palha, visto de baixo; a luz dourada ainda passa pelas bordas das asas e a cidade embaixo fica sob uma grande sombra suave lilás-pérola (nunca escura); pessoas minúsculas de algodão cru e ocre, paradas na praça, olhando para cima com espanto, sem pânico; telhados de palha e um palácio de telhado alto ao fundo, pequeno. Pássaro entre y 250 e 900. Canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: pássaro → C_passaro_gigante.png; cenário ← `ep31/.../B7_horizonte_reino.png`. Sem olho vermelho, sem escuridão, sem violência.
Câmera (código): sobe do chão até o céu: (0,5, 0,85, zoom 1,2) → (0,5, 0,3, zoom 1,05), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; a sombra lilás-pérola desliza devagar sobre a praça (máscara a 45% de opacidade); poeira dourada nas bordas; glints prateados nas penas; vento nas folhas de palha.
Som: silêncio de espanto, vento forte e grave que passa, batidas de asas pesadas e lentas ao longe (uma só); sino quando o título entra; nota longa e admirada.
Continuidade: a mesma cidade do reino do Ep. 31 P7; antecipa o P3 (o pássaro no telhado); a pausa longa depois de L02 leva à festa do P2 (um tempo antes).
Corte: seco (a pausa longa vem antes de L03).
Regras: pássaro de perigo natural, sem monstruosidade; sombra suave, sem escuridão; luminoso. Ok.

### P02, A festa na praça   [L03, L04] · ~14,3 a 25,5 s (estimado)
Intenção: Mostrar o mundo antes do susto: uma praça cheia de música, comida e riso, sob a casa do rei.
Narração: L03 "Numa das versões, um rei preparava uma grande festa em sua cidade." L04 "Havia música, comida farta e gente de todos os cantos, rindo na praça."
Imagem: NOVA B2_praca_festa.png
Prompt da imagem: Praça grande de terra batida de uma cidade de casas de barro claro, vista de cima e levemente inclinada, tarde dourada: a festa em plena alegria, dezenas de pessoas do povo (algodão cru, ocre, índigo e tecidos de festa em amarelo, verde e laranja suave) sentadas em esteiras e de pé em rodas, comendo de grandes cestos e travessas de comida farta (frutas, inhame, pães), rindo e conversando; músicos com tambores e flautas ao lado; crianças correndo; ao fundo, o palácio de barro claro de telhado alto e varanda, e o rei de túnica ocre e índigo, sorrindo, sentado na varanda; faixas coloridas de tecido penduradas entre as casas. Sujeito no centro-esquerda; palácio no alto à direita, y 300 a 800; nada importante em x 678–930 / y 1164–1500: ali, chão calmo. [ESTILO]. Referências ligadas: povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png; rei → C_rei_festa.png. Sem rito, sem oferenda arrumada, sem dança ritual (só riso e música de festa), sem bebida alcoólica à mostra.
Câmera (código): desce devagar da varanda do rei para a praça: (0,6, 0,3, zoom 1,1) → (0,4, 0,6, zoom 1,25), ease in-out, 11,2 s; sem tremida.
Cel: opcional, 3 ou 4 pessoas recortadas balançando de leve (riso, movimento de braços) a 12 fps.
Luz e efeitos: tecidos de festa balançando em seno; poeira dourada; partículas de brilho; sweep de luz quente da tarde; glints nas travessas.
Som: música de tambor e flauta alegre, murmúrio e risos da multidão, crianças, pratos e cestos; música do episódio entra leve e calorosa.
Continuidade: a festa antes do P3; o palácio e a praça deste plano são o cenário-base dos P3 a P9.
Corte: seco.
Regras: festa comum, sem rito, sem oferenda; sem violência; luminoso. Ok.

### P03, O pássaro no telhado   [L05, L06] · ~25,8 a 38,8 s (estimado)
Intenção: O silêncio que cai: o pássaro pousa no palácio, as asas tapam o sol e ninguém se aproxima.
Narração: L05 "De repente, uma sombra cobriu o palácio. Um pássaro gigante pousou no telhado, e a festa calou." L06 "Suas asas tapavam o sol, e ninguém tinha coragem de chegar perto."
Imagem: NOVA B3_passaro_palacio.png
Prompt da imagem: Contra-plongée (câmera baixa, olhando para cima) para o palácio de barro claro de telhado alto: no telhado, o pássaro gigante de plumagem cinza-azulada clara com reflexos prateados, recém-pousado, de asas ainda abertas atrás do sol baixo, que forma uma coroa dourada em volta delas; a sombra suave lilás-pérola das asas cobre o palácio e a praça; embaixo, pequenas e de costas, as pessoas do povo paradas, afastadas, as mãos junto ao peito, e o rei na varanda, parado de pé, de olhar firme; esteiras e cestos de comida abandonados em silêncio. Pássaro entre y 300 e 850. Canto inferior direito: chão e esteiras calmos. [ESTILO]. Referências ligadas: pássaro → C_passaro_gigante.png; rei → C_rei_festa.png; palácio e praça ← B2_praca_festa.png. Sem olho vermelho, sem escuridão, sem violência.
Câmera (código): tilt para cima: (0,45, 0,7, zoom 1,1) → (0,5, 0,3, zoom 1,3), ease in-out, 13,0 s; em L05 uma tremida leve de 3 px por 8 quadros no pouso.
Cel: opcional, o pássaro (recorte) dobrando as asas devagar no telhado (2 poses a 12 fps).
Luz e efeitos: a luz cai: o brilho do quadro baixa em 1 s para um tom lilás-pérola e o sol vira coroa de luz atrás das asas; poeira do pouso; penas soltas flutuando; raios finos entre as penas.
Som: batida de asas pesada e o pouso no telhado (um baque macio), a música da festa que para de uma vez, um silêncio cheio, vento; nota baixa e tensa, mas quente.
Continuidade: o palácio do P2; o pássaro do P1, agora pousado; a praça do P2, agora parada.
Corte: seco.
Regras: suspense sem terror; sem olho vermelho; sombra suave; sem violência; luminoso. Ok.

### P04, Os caçadores famosos   [L07] · ~39,2 a 45,7 s (estimado)
Intenção: A esperança dos homens: os melhores caçadores do reino chegam em fila, cheios de aljavas e de confiança.
Narração: L07 "O rei chamou os caçadores mais famosos do reino, todos carregando aljavas cheias de flechas."
Imagem: NOVA B4_cacadores_fila.png
Prompt da imagem: Praça de terra batida ao fim da tarde dourada, plano médio-aberto vertical visto de lado: em fila, da esquerda para a direita, cinco caçadores famosos do reino caminhando com passo firme e confiante, homens fortes de idades variadas (algodão cru, faixa de couro cruzada no peito, pano ocre, descalços), cada um com uma aljava de couro cheia de flechas nas costas e o arco de madeira baixo ao lado do corpo, rostos sérios e orgulhosos, um deles com cabelo grisalho; ao fundo, desfocados, o palácio de telhado alto com o pássaro gigante pequeno e parado no telhado, e o rei na varanda, pequeno, fazendo sinal com a mão aberta. Caçadores entre y 500 e 1300, rostos entre y 450 e 700. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: caçadores → C_povo_oyo_homem.png (variações); rei → C_rei_festa.png; pássaro → C_passaro_gigante.png. Arcos baixos, flechas nas aljavas, ninguém mira em ninguém, sem violência.
Câmera (código): travelling lateral acompanhando a fila: (0,2, 0,55, zoom 1,2) → (0,75, 0,55, zoom 1,2), ease in-out, 6,5 s; sem tremida.
Cel: opcional, os cinco caçadores como cel em fila, andando a 12 fps, pés em y ≈ 1250.
Luz e efeitos: poeira dourada nos pés; aljavas balançando em seno; sweep dourado da tarde; glints nas pontas de ferro das flechas guardadas.
Som: passos firmes e ritmados de vários homens, couro e flechas se mexendo nas aljavas, vento; música que ganha um pulso firme e esperançoso.
Continuidade: os caçadores saem da praça do P2 rumo ao P5; o pássaro segue no telhado do P3, pequeno.
Corte: seco.
Regras: armas só em repouso (arcos baixos, flechas guardadas); sem violência; luminoso. Ok.

### P05, Cem flechas que não acertam   [L08] · ~46,0 a 51,2 s (estimado)
Intenção: A frustração dos melhores: muitas flechas voam, e todas caem longe, sem acertar.
Narração: L08 "Eles atiraram dez, vinte, cem vezes, mas nenhuma flecha acertou o pássaro."
Imagem: NOVA B5_flechas_no_ceu.png
Prompt da imagem: Céu amplo e a praça embaixo, ao fim da tarde dourada, plano geral vertical: do canto inferior esquerdo sobem dezenas de flechas em arcos graciosos e luminosos (traços finos de luz dourada e prata, em curvas amplas, como fogos de linha), que sobem em direção ao palácio mas caem longe, bem antes do telhado, espetando-se macias no campo vazio de capim à direita; no telhado do palácio, pequeno e distante, o pássaro gigante cinza-azulado claro, parado e indiferente; embaixo, à esquerda, bem pequenos e de costas, os cinco caçadores baixando os arcos, cansados e perplexos; o céu rosa, azul-claro e dourado. Flechas entre y 350 e 1200. Canto inferior direito: campo e capim calmos. [ESTILO]. Referências ligadas: caçadores → C_povo_oyo_homem.png (pequenos, de costas); pássaro → C_passaro_gigante.png. Nenhuma flecha perto de pessoas, ninguém ferido, sem violência.
Câmera (código): acompanha o arco das flechas da esquerda para a direita: (0,25, 0,7, zoom 1,2) → (0,7, 0,45, zoom 1,05), ease in-out, 5,2 s; sem tremida.
Cel: opcional, as flechas como linhas de luz que sobem e caem em código (partículas em trajetória parabólica, 12 fps).
Luz e efeitos: traços de luz das flechas (trails dourados e prateados); poeira onde caem; glints; contagem rápida visual ("dez, vinte, cem") pelo aumento do número de traços nos 6 s; vento no capim.
Som: o zunido de várias flechas no ar, baques leves e secos no capim, murmúrios do povo que desanimam; música que sobe e vai murchando.
Continuidade: os caçadores do P4, agora de costas e pequenos; o pássaro do P3 no telhado; segue para a chegada de Oxóssi no P6.
Corte: seco.
Regras: flechas só em arcos de luz que caem longe; ninguém atingido nem ameaçado, nem o pássaro; sem violência; luminoso. Ok.

### P06, Chega Oxóssi   [L09] · ~51,6 a 56,4 s (estimado)
Intenção: A virada: de entre a multidão aparece um caçador calado, com uma só flecha.
Narração: L09 "Então chegou Oxóssi, um caçador calado, que trazia uma única flecha."
Imagem: NOVA B6_oxossi_chega.png
Prompt da imagem: Praça de terra batida ao fim da tarde dourada, plano médio vertical: no centro-esquerda, Oxóssi saindo de entre a multidão, de frente e em três quartos, andando devagar, homem esguio e alto de uns 30 anos, pele marrom-escura, rosto sereno e atento, calado, o olhar erguido para o pássaro no telhado ao fundo; saiote azul-turquesa com pano verde sobre o ombro e faixa de couro marrom, chapéu baixo de couro com contas turquesa, eruquerê preso na faixa, contas turquesa no pescoço, capanga a tiracolo; o arco de madeira escura baixo na mão esquerda e UMA única flecha longa de ponta de ferro na mão direita, ao lado do corpo; ao redor, pessoas do povo abrindo passagem, curiosas, e os caçadores famosos pequenos e de lado, olhando com dúvida; ao fundo, desfocados, o palácio e o pássaro cinza-azulado claro. Rosto entre y 400 e 750. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png; povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png; pássaro → C_passaro_gigante.png. Arco baixo, flecha parada, sem pose de ataque, sem violência.
Câmera (código): empurra devagar para o rosto: (0,4, 0,55, zoom 1,1) → (0,4, 0,42, zoom 1,4), ease in-out, 4,8 s; sem tremida.
Cel: opcional, Oxóssi (recorte, `C_oxossi.png`) andando devagar da direita para a esquerda do quadro a 12 fps, pé em y ≈ 1300.
Luz e efeitos: legenda dourada "Oxóssi" em L09; sweep de luz dourada no rosto e nas contas; poeira dourada; glow turquesa suave no pano.
Som: a multidão murmurando e abrindo espaço, passos calmos e firmes de um só homem, vento; música que muda para um tema calmo e confiante, com uma flauta.
Continuidade: a praça do P5, agora com a atenção em Oxóssi; o pássaro no telhado; liga com o P7.
Corte: seco.
Regras: Oxóssi parado ou andando, arma baixa e em repouso; sem marcas faciais; sem violência; luminoso. Ok.

### P07, A espera   [L10] · ~56,7 a 61,9 s (estimado)
Intenção: A calma do caçador: ele espera, respira e se concentra, sem pressa, olhando o céu.
Narração: L10 "Ele esperou, respirou fundo e puxou a corda do arco com calma."
Imagem: NOVA B7_oxossi_espera.png
Prompt da imagem: Close médio de Oxóssi de perfil e em três quartos, ao fim da tarde dourada, plano vertical: ele parado, de pé, firme, o rosto sereno e concentrado, os olhos fixos no pássaro lá no alto (fora do quadro, à direita e acima), o peito cheio de ar numa respiração funda; o arco de madeira escura com reforços de metal na altura do peito, a flecha longa já encaixada na corda e a mão direita apoiada de leve na corda, sem esticá-la, os braços relaxados; saiote azul-turquesa e pano verde ao vento leve, chapéu baixo de couro, contas turquesa no pescoço; ao fundo, desfocado e dourado, o céu da tarde e o telhado do palácio. Rosto entre y 400 e 750; mãos e arco entre y 800 e 1100 (à esquerda). Canto inferior direito: céu e chão desfocados e calmos. [ESTILO]. Referências ligadas: Oxóssi → C_oxossi.png. Postura parada e concentrada; arco em repouso, sem mira em ninguém, sem pose de rito, sem violência.
Câmera (código): quase fixa, com um empurrar muito lento no rosto: (0,4, 0,45, zoom 1,2) → (0,4, 0,42, zoom 1,3), 5,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: glow dourado de recorte na borda do rosto e do ombro; poeira dourada parada no ar; o pano em seno leve; um brilho tênue na ponta da flecha; a respiração: leve subir e descer do peito (cam 1% a cada 2 s).
Som: silêncio quase total, um vento fino, um fio de respiração funda de Oxóssi; música que cai a um acorde longo e suspenso.
Continuidade: o Oxóssi do P6, agora parado e de perfil; segue para o P8 (a flecha).
Corte: flash branco curto (0,15 s), cobrindo o disparo.
Regras: gesto de arco só sugerido, com a corda sem esticar e o olhar no céu (postura, não golpe); sem mira em pessoa; luminoso. Ok.

### P08, A flecha de luz   [L11] · ~62,3 a 68,4 s (estimado)
Intenção: O clímax tranquilo: um traço de luz cruza o céu, e o pássaro, sem ferida, levanta voo e deixa a cidade.
Narração: L11 "A flecha voou reta, tocou o pássaro, e ele deixou a cidade de vez."
Imagem: NOVA B8_flecha_luz.png
Prompt da imagem: Céu amplo ao fim da tarde dourada, plano geral vertical: da esquerda embaixo, em linha reta e firme, atravessa o quadro um único traço fino de luz dourada e branca (a flecha de Oxóssi, só um raio de luz com cauda), indo até o telhado do palácio à direita, onde o pássaro gigante cinza-azulado claro com reflexos prateados, ao toque suave da luz, abre as asas imensas e se levanta, olhando para o horizonte, já virando para voar para longe; penas prateadas soltas flutuando no ar; embaixo, pequena, a multidão de pessoas olhando para cima, de rosto aliviado, e Oxóssi bem pequeno e de costas, com o arco baixo, no canto esquerdo; o sol dourado e baixo ao fundo, nuvens rosa. Traço de luz e pássaro entre y 300 e 1000. Canto inferior direito: praça calma. [ESTILO]. Referências ligadas: pássaro → C_passaro_gigante.png; Oxóssi → C_oxossi.png (pequeno, de costas). Sem ferida, sem queda, sem sangue, sem violência: o pássaro só parte.
Câmera (código): segue o traço de luz e depois o pássaro: (0,3, 0,75, zoom 1,1) → (0,6, 0,35, zoom 1,2), ease in-out, 6,1 s; tremida de 6 px por 8 quadros quando a luz toca o pássaro (flash dourado curto de 0,2 s).
Cel: opcional, o pássaro (recorte) abrindo as asas e subindo devagar para a direita a 12 fps; o traço de luz em código.
Luz e efeitos: o traço de luz cresce da esquerda para a direita em 1,2 s (máscara + trail dourado); flash dourado curto ao tocar; penas prateadas em partículas; raios dourados abrindo-se atrás do pássaro; glints.
Som: o zunido limpo e curto da flecha, um toque suave e cristalino (nota de sino) no pássaro, o bater das grandes asas ficando mais distante, um suspiro da multidão; música que abre num acorde amplo.
Continuidade: o céu e a praça do P7; o pássaro que partiu vira ponto no horizonte; segue para o P9.
Corte: fusão curta (0,4 s) para a luz dourada da praça.
Regras: a flecha é só um traço de luz; ninguém atingido, o pássaro sem ferida e sem queda; sem violência; luminoso. Ok.

### P09, A festa volta, e a mata espera   [L12] · ~70,1 a 77,1 s (estimado)
Intenção: O alívio e o gancho: a festa recomeça em luz dourada, e o olhar sobe para a mata ao longe, onde há um segredo.
Narração: L12 "A festa recomeçou, e Oxóssi ficou famoso. Mas na mata, alguém guardava um segredo só seu."
Imagem: NOVA B9_praca_dourada_mata.png
Prompt da imagem: A mesma praça ao pôr do sol dourado, plano geral vertical: embaixo, a festa recomeçando com luz quente, as pessoas do povo erguendo as mãos em alegria, músicos tocando, crianças correndo, e Oxóssi pequeno e de lado entre elas, com o arco baixo, sendo cumprimentado de longe; ao fundo, acima da praça, o palácio, e muito mais ao longe, na linha do horizonte, uma mata verde-esmeralda de grandes árvores, onde as folhas das copas brilham com pontinhos de luz verde e dourada e se mexem ao vento (como se guardassem um segredo); céu rosa, dourado e azul-claro, sem pássaro. Praça entre y 800 e 1300; mata entre y 350 e 700. Canto inferior direito: chão da praça calmo. [ESTILO]. Referências ligadas: praça ← B2_praca_festa.png; Oxóssi → C_oxossi.png (pequeno). Sem rito, sem oferenda, sem violência.
Câmera (código): sobe devagar da praça e vira para a mata: (0,45, 0,75, zoom 1,2) → (0,6, 0,3, zoom 1,05), ease in-out, 7,0 s; depois cartela.
Cel: nenhum.
Luz e efeitos: tecidos e braços em seno leve; poeira dourada; folhas da mata brilhando em pontinhos de luz verde e dourada que piscam em sequência (glints, 12 fps); sweep dourado; fade suave para dourado na cartela.
Som: a festa de novo em música alegre, riso, tambores; ao subir o olhar, os sons da festa recuam e entra um vento fino na folhagem e uma nota misteriosa e curiosa; silêncio na cartela.
Continuidade: a praça do P2, agora em festa de novo; a mata abre a Parte 18 (Ep. 34, Ossaim e o segredo das folhas).
Corte: fade para a cartela final.
Regras: festa comum, sem rito; sem violência; luminoso. Ok.

## 5. Notas para o Vinicius
1. Dependências de folhas: `C_oxossi.png` (Ep. 29, conferir nome na decupagem dele), `C_passaro_gigante.png` e `C_rei_festa.png` (criadas aqui). Povo e caçadores usam as folhas de povo do Ep. 14.
2. O pássaro: a ficha antiga manda plumagem cinza-azulada ESCURA; aqui fica clara e prateada para valer a regra de luz e sem escuridão. A "sombra" é lilás-pérola suave. O motivo da visita (Iyami) fica de fora, como pede o roteiro.
3. O momento do disparo (P7 e P8) é a parte mais delicada: o arco fica em repouso, com a corda sem esticar e o olhar no céu, e a flecha é só um traço de luz que "toca" o pássaro, que parte sem ferida. Se a conferência de conteúdo achar o gesto do P7 perto demais de uma mira, trocar por Oxóssi parado com o arco abaixado e a flecha na mão.

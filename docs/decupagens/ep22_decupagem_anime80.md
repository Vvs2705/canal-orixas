# Decupagem anime80 · Ep. 22, A Criação, Parte 12: Obá Kossô, o rei que não morreu

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep22/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de despedida e mistério, sem morte e sem enforcamento: a "noite", a "mata fechada", a "luz fria" e o "céu azul-petróleo" do roteiro viram fim de tarde rosa e violeta, mata clara com luz dourada entre os troncos, luz pérola e céu azul-petróleo CLARO; o raio é só luz dourada. Nenhum corpo, nenhum fogo à vista.

## 1. Ficha do episódio
- Série: A Criação, Parte 12 (arco "Reis e guerras"). Título: "Obá Kossô, o rei que não morreu". Duração estimada: ~74,5 s de fala + 7 s de cartela = ~81,5 s (alvo 1:10 a 1:30). 156 palavras, 12 falas.
- 8 planos, como no roteiro.
- Continuidade: segue o Ep. 20 (Parte 11), que fecha com Xangô de pé sobre a elevação diante das ruínas do palácio ao amanhecer (`ep20/.../B7_ruinas_amanhecer.png`); aqui o palácio aparece como no fim do Ep. 20: de pé, mas com as marcas do fogo (ver dúvida 1). Xangô é o do Ep. 14. A Parte 12 fecha com o gancho "de onde vieram os rios", que abre a Parte 13 (Ep. 24, Iemanjá): por isso o P8 mostra a terra de Oyó vista do alto, com leitos de rio secos. Olodumarê só luz (P7 e P8). Oyá, Ogum e Obá (a rainha) não aparecem: "Obá Kossô" é só a frase do povo.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Xangô (P2, de costas e pequeno) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7): sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, pano vermelho e branco, capa curta, cobre. Aqui de COSTAS e sem o oxê na mão (o oxê fica apoiado no trono, em repouso: "deixou o trono vazio"), só a silhueta de capa vermelha e coroa |
| Povo de Oyó (P3 pequeno e ao longe, P5, P6, P7 ao fundo) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): algodão cru `#D8C7A3`, ocre `#B88A4E`, índigo desbotado `#3C5A6B`, terra `#7A5A3A`; sem vermelho puro, sem azul-escuro, sem armas. Variar idade, porte e pano a cada plano; grupos de 4 a 6 |
| Amigo de Xangô (P6) | `C_povo_oyo_homem.png` (variação, adulto de uns 45 anos, cabelo curto grisalho) | variação do povo; sem folha própria |
Sem Oyá, Ogum, Obá ou Iemanjá em cena. Olodumarê é só luz dourada `#FFE6A3` e branca, sem corpo, rosto ou mãos.

## 3. Lista de imagens
Novas (8), em `episodios/ep22/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_palacio_entardecer.png | P1 |
| B2_trono_vazio.png | P2 |
| B3_mata_chamando.png | P3 |
| B4_clarao_copa.png | P4 |
| B5_povo_cabeca_baixa.png | P5 |
| B6_amigo_olha_ceu.png | P6 |
| B7_trovao_sobre_oyo.png | P7 |
| B8_orum_terra_seca.png | P8 |
Reaproveitadas: nenhuma imagem pronta serve (a mata, o trono vazio e o céu são novos). Referências de cenário ligadas: `ep14/.../B1_oyo_ceu.png` e `ep20/.../B7_ruinas_amanhecer.png` (palácio e Oyó) no P1; `ep14/.../B3_xango_trono.png` (o mesmo trono e salão) no P2.

## 4. Cartelas
- Abertura: "PARTE 12" (dourado, 50) + "OBÁ KOSSÔ," / "O REI QUE" / "NÃO MORREU" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oyó" em L01, "Xangô" em L03, "OBÁ KOSSÔ" em L11.
- Final: "NA PARTE 13" / "IEMANJÁ, A MÃE DAS ÁGUAS" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O palácio ao entardecer   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: abrir com o mistério e o vazio: o palácio quieto, o rei que partiu.
Narração: L01 "O rei de Oyó deixou o palácio e nunca mais voltou para casa." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_palacio_entardecer.png
Prompt da imagem: O palácio de Oyó de telhado alto e paredes de barro claro, no centro-esquerda, visto de frente em plano geral, ao entardecer rosa e violeta com topos de nuvem dourados; o telhado de palha tem marcas claras de reforma (palha nova mais amarela num trecho) e a base das paredes tem manchas de fumaça cinza-lilás clara, sinal do fogo antigo, mas o palácio está de pé e silencioso; o pátio à frente está vazio, com uma única luz de lamparina acesa na porta larga (calor dourado). Atrás, o céu em gradiente de rosa, dourado e violeta-claro, uma nuvem de trovão distante com topo dourado e um relâmpago dourado minúsculo e fraco. Muros e telhados de palha da cidade ao redor, pequenos, sem ninguém à vista. Palácio entre y 500 e 1100. Canto inferior direito: chão do pátio calmo. [ESTILO]. Sem personagens. Referências de cenário ligadas: ep14/.../B1_oyo_ceu.png e ep20/.../B7_ruinas_amanhecer.png (mesma Oyó).
Câmera (código): recua devagar: (0,45, 0,58, zoom 1,4) → (0,45, 0,5, zoom 1,0), ease in-out, 13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; glow dourado pequeno na lamparina, pulsando; nuvens do fundo em deslocamento lento; fumaça fina de cozinha de casas ao longe (partículas); legenda dourada "Oyó" na L01.
Som: vento suave, grilos e passarinhos de fim de tarde, um trovão distante e baixo; sino quando o título entra; nota grave de mistério.
Continuidade: o palácio do fim do Ep. 20, de pé com marcas; o pátio vazio liga ao salão do P2.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem pessoas; fumaça e fogo antigos só como marca; luminoso. Ok.

### P02, O trono vazio   [L03, L04] · ~14,7 a 25,1 s (estimado)
Intenção: a tristeza silenciosa do rei: ele deixa o poder e vai embora a pé.
Narração: L03 "Depois do raio que queimou sua casa, Xangô ficou calado e triste." L04 "Ele deixou o trono vazio e caminhou sozinho para a mata."
Imagem: NOVA B2_trono_vazio.png
Prompt da imagem: O grande salão do trono do palácio de Oyó, com colunas de madeira entalhada e paredes de barro claro, tarde de luz dourada entrando por uma porta larga ao fundo. No centro-esquerda, em primeiro plano, o trono do rei, uma cadeira baixa e larga de madeira entalhada coberta com um pano vermelho e branco, vazio, com o oxê (machado de cobre de duas lâminas em cunha, haste curta de madeira) apoiado e deitado em repouso contra o assento, sem ninguém. No fundo, na porta larga e luminosa, Xangô pequeno, de costas, caminhando para fora, capa curta vermelha ao vento, coroa alta de cobre com faixas de contas vermelhas e brancas, ombros caídos, rumo à mata de luz dourada visível lá fora. Contraluz suave, sem sombras fechadas. Trono entre y 700 e 1250, Xangô entre y 450 e 850. Canto inferior direito: chão do salão calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png (só silhueta de costas, pequena); cenário ← ep14/.../B3_xango_trono.png. Sem fúria, sem violência.
Câmera (código): em L03 fica no trono vazio e aproxima: (0,35, 0,62, zoom 1,1) → (0,35, 0,55, zoom 1,25); em L04 sobe e desliza seguindo Xangô para a porta: → (0,62, 0,38, zoom 1,4), ease in-out, 10,4 s; sem tremida.
Cel: opcional, Xangô de costas (cel da folha) andando da posição da porta em direção ao fundo, a 12 fps, pé em y ≈ 800, altura 140 a 110 px (diminuindo), só na L04.
Luz e efeitos: capa em seno leve; poeira dourada no feixe da porta; glints no cobre do oxê; legenda dourada "Xangô" na L03; a luz da porta cresce 10 % no fim.
Som: silêncio de salão, vento na porta, passos lentos e firmes se afastando, um tilintar leve de contas; nota calma e triste, mas quente.
Continuidade: o trono do Ep. 14 P3; o oxê fica no trono em repouso (Xangô sai sem arma); a porta liga à mata do P3.
Corte: seco.
Regras: luto digno, sem rito; oxê só em repouso; luminoso. Ok.

### P03, A mata e o chamado   [L05, L06] · ~25,4 a 36,6 s (estimado)
Intenção: o amor do povo: vozes que chamam, e uma trilha que termina em silêncio.
Narração: L05 "Os que o amavam foram atrás, chamando por ele entre as árvores." L06 "Mas o rei já estava longe, e a trilha terminou num grande silêncio."
Imagem: NOVA B3_mata_chamando.png
Prompt da imagem: Mata de Oyó em fim de tarde, aberta e luminosa, de troncos altos e finos e folhas verde-claras, com feixes dourados de sol entrando entre os troncos e capim claro no chão, vista de frente e um pouco de cima. No centro-esquerda, em primeiro plano, uma trilha de terra clara que entra na mata e vai se afinando até um ponto de luz dourada no fundo, onde termina numa clareira vazia e quieta. Ao longo da trilha, no terço do meio, quatro ou cinco pessoas do povo de Oyó (algodão cru, ocre, índigo desbotado), pequenas e de costas, caminhando entre os troncos, uma com a mão em concha ao lado da boca chamando, outra com a mão sobre os olhos olhando adiante; nenhuma arma, nenhuma tocha. Sem Xangô e sem nenhum corpo. Povo entre y 600 e 1000. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png. Sem fogo, sem tochas, sem escuridão fechada.
Câmera (código): travelling lento para dentro da mata, em L05 passa entre os troncos e em L06 chega à clareira vazia: (0,4, 0,7, zoom 1,0) → (0,5, 0,45, zoom 1,4), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: feixes de sol (rays_layer) oscilando devagar; poeira e pólen dourados flutuando; folhas em seno leve; povo com leve balanço de passo (a 12 fps) em cels simples, opcional; brilho que sobe na clareira ao fim de L06.
Som: vozes ao longe chamando "Xangô!" sem palavras claras, passos entre folhas, vento nas copas, passarinho; depois um silêncio grande e vazio; nota longa de saudade.
Continuidade: o povo do P2 (a cidade saiu atrás dele); a clareira vazia liga ao clarão do P4.
Corte: seco.
Regras: sem tochas, sem fogo, sem rito; luminoso. Ok.

### P04, O clarão   [L07] · ~37,0 a 42,2 s (estimado)
Intenção: o momento de mistério: o céu ruge e a luz desce, sem mostrar o que acontece.
Narração: L07 "Naquela noite, o céu rugiu, e um clarão desceu sobre a floresta."
Imagem: NOVA B4_clarao_copa.png
Prompt da imagem: Contra-plongée vertical da copa da floresta de Oyó ao crepúsculo, as árvores altas em silhueta verde-profundo, com bordas douradas, em volta de uma abertura central de céu; no centro-esquerda do alto, nuvens de trovão violeta e rosa com topos dourados e, de uma abertura, desce uma coluna de luz dourada-branca, larga e luminosa, sobre a clareira lá embaixo, com um halo de brilho dourado na copa; algumas estrelas claras no céu entre as nuvens; vivo, sem escuridão fechada. Sem pessoas, sem fogo, sem destruição, sem corpo. Coluna de luz entre y 300 e 1200. Canto inferior direito: copas calmas. [ESTILO]. Referência de cenário: B3_mata_chamando.png (mesma mata).
Câmera (código): sobe pela copa até o céu: (0,5, 0,75, zoom 1,0) → (0,45, 0,3, zoom 1,4), ease in-out, 5,2 s; flash branco-dourado de 0,3 s no instante em que o clarão desce; tremida de 6 px por 8 quadros no clarão.
Cel: nenhum.
Luz e efeitos: flash branco-dourado total e depois reverbero dourado nos contornos das folhas; folhas em seno leve; faíscas douradas subindo (partículas); estrelas piscando.
Som: o rugido grave e longo do trovão, vento nas copas, um estalo agudo e logo um silêncio de ouvido; nota de espanto.
Continuidade: a mata do P3; o clarão cai na clareira vazia; o povo do P5 reage depois.
Corte: seco.
Regras: raio só como luz; sem fogo na mata; sem mostrar o rei; luminoso. Ok.

### P05, A despedida do povo   [L08] · ~42,5 a 47,8 s (estimado)
Intenção: a dor do povo, em silêncio e com dignidade.
Narração: L08 "Alguns choraram e disseram que o grande rei tinha chegado ao fim."
Imagem: NOVA B5_povo_cabeca_baixa.png
Prompt da imagem: Plano médio na borda da mata ao entardecer, luz pérola e dourada suave, capim claro. No centro-esquerda, um grupo de cinco pessoas do povo de Oyó (três mulheres e dois homens, de idades variadas, algodão cru, ocre e índigo desbotado) de pé, de cabeça baixa e em três quartos, as mãos soltas ou no peito, duas com a mão no rosto enxugando as lágrimas, expressão de tristeza digna e contida, sem desespero; uma mulher mais velha ampara o ombro de uma mais jovem. Ao fundo, troncos claros e feixes dourados, e acima uma nuvem rosa. Rostos entre y 450 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png (variar rosto e pano). Sem corpos, sem sangue, sem rito, sem velório.
Câmera (código): aproxima lentamente: (0,38, 0,55, zoom 1,05) → (0,38, 0,45, zoom 1,3), ease in-out, 5,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: luz pérola respirando; poeira dourada fina; panos em seno bem leve.
Som: vento baixo, soluços suaves e curtos, um pássaro; nota longa de luto, mas quente.
Continuidade: o povo do P3 agora reunido; a luz do clarão ainda no céu ao fundo.
Corte: seco.
Regras: luto digno, sem velório nem ritual fúnebre; luminoso. Ok.

### P06, Ele não morreu   [L09, L10] · ~48,1 a 58,9 s (estimado)
Intenção: a firmeza da fé do povo: o rei fala no trovão.
Narração: L09 "Mas os amigos de Xangô responderam, com firmeza: ele não morreu." L10 "Para eles, ele agora falava no trovão que anuncia a chuva sobre Oyó."
Imagem: NOVA B6_amigo_olha_ceu.png
Prompt da imagem: Close em contra-plongée de um amigo de Xangô, homem do povo de Oyó de uns 45 anos, pele marrom-escura, cabelo curto grisalho, algodão cru e ocre, em três quartos no centro-esquerda do terço de cima, a cabeça erguida e o queixo firme, olhando para o céu com olhos brilhantes e confiança, um sorriso mínimo (rosto entre y 420 e 750); atrás dele e acima, um céu enorme de nuvens de trovão azul-violeta e rosa com topos dourados, uma abertura de luz dourada nos vãos e um relâmpago dourado fino e longínquo, claro e vivo. Luz dourada de recorte no rosto. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: homem → C_povo_oyo_homem.png (variação). Sem fúria, sem rito, sem gesto de prece (mãos fora do quadro).
Câmera (código): em L09 fica no rosto firme: (0,38, 0,3, zoom 1,25); em L10 sobe pelo céu, o contraplano: → (0,5, 0,1, zoom 1,0) (ou, se a imagem for mais alta, até o topo), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: relâmpago dourado minúsculo no fim de L10 (um flash discreto, 1 vez); nuvens em deslocamento lento; poeira dourada; glow dourado no recorte do rosto.
Som: vento firme, um trovão baixo que cresce suavemente em L10 e rola longe; sino leve na entrada; nota de esperança.
Continuidade: o povo do P5, agora com o amigo olhando para cima; o céu liga ao P7.
Corte: seco.
Regras: sem prece, sem rito; olhar firme para o céu; luminoso. Ok.

### P07, Obá Kossô   [L11] · ~59,2 a 64,0 s (estimado)
Intenção: o nascimento do dito popular: o povo repete a frase sob o trovão, e o céu se abre em luz.
Narração: L11 "Desde então, o povo diz: Obá Kossô, o rei não morreu."
Imagem: NOVA B7_trovao_sobre_oyo.png
Prompt da imagem: Panorama vertical de Oyó ao entardecer visto de uma pequena elevação: na base, em primeiro plano, de costas, cinco pessoas do povo de Oyó (algodão cru, ocre, índigo desbotado) de pé e lado a lado, olhando para o céu com atenção e um leve sorriso, e bem abaixo e à frente delas a cidade de muros claros e telhados de palha, com o palácio de telhado alto no centro-esquerda, pequena. Em cima, enormes nuvens de trovão violeta e rosa com topos dourados, e no alto, bem acima delas, uma abertura de céu com uma luz dourada e branca brilhante e serena que enche o topo do quadro (a luz do Orum, só luz: sem corpo, sem rosto, sem mãos). Um relâmpago dourado discreto numa das nuvens. Pessoas entre y 900 e 1300 (cabeças em y 900 a 1000, pequenas); luz do Orum entre y 100 e 400. Canto inferior direito: capim e vale calmos. [ESTILO]. Referências ligadas: povo → C_povo_oyo_*.png (só de costas, pequenos); cenário ← ep14/.../B1_oyo_ceu.png. Sem figura de Olodumarê, sem prece, sem arma.
Câmera (código): sobe das pessoas e da cidade para as nuvens e para o Orum dourado: (0,45, 0,78, zoom 1,0) → (0,5, 0,18, zoom 1,4), ease in-out, 4,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "OBÁ KOSSÔ" em L11; um trovão em flash dourado discreto; glow dourado crescendo no topo; partículas de luz subindo; raios de luz (rays_layer) saindo do Orum.
Som: trovão distante que rola e baixa, coro de vozes suaves repetindo "Obá Kossô" ao longe (só som, sem palavras claras), sino leve; música que abre.
Continuidade: o céu do P6 e o povo reunido do P5; a luz do Orum liga ao P8.
Corte: seco (a pausa longa vem antes de L12).
Regras: Olodumarê só luz; sem prece; luminoso. Ok.

### P08, O rei virou orixá   [L12] · ~65,8 a 74,5 s (estimado)
Intenção: o gancho: o rei virou orixá, a terra espera, e os rios ainda não vieram.
Narração: L12 "Xangô tinha virado orixá. E de onde vieram os rios que molhavam essa terra? Isso fica para a próxima Parte."
Imagem: NOVA B8_orum_terra_seca.png
Prompt da imagem: Vista aérea vertical da terra de Oyó ao entardecer dourado, de cima para baixo: no alto do quadro, uma luz dourada e branca serena entre nuvens, que ilumina a paisagem (só luz, sem corpo, sem rosto, sem mãos; a luz do Orum e de Olodumarê). Embaixo, grandes campos claros de capim e terra seca de tons ocre, rosa e dourado; vales rasos e leitos de rio secos serpenteando em curvas pálidas e vazias entre as colinas, e a cidade de muros claros de Oyó pequena à esquerda; no vão de céu azul-petróleo claro à direita, um último relâmpago dourado fino, pequeno. Claro e calmo, sem escuridão. Leitos secos entre y 600 e 1300; luz do Orum entre y 200 e 700. Canto inferior direito: terra calma. [ESTILO]. Sem personagens. Referências de cenário: ep14/.../B1_oyo_ceu.png (Oyó pequena).
Câmera (código): desce do Orum para a terra e para os leitos de rio secos: (0,5, 0,22, zoom 1,0) → (0,45, 0,65, zoom 1,4), ease in-out, 8,7 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow dourado no alto que se acende e depois se apaga devagar (o "luz dourada que se apaga" do roteiro) enquanto o céu vira azul-petróleo claro; partículas douradas descendo; um fio de brilho prateado correndo bem de leve num leito seco (insinuando os rios, 1 vez, discreto); fade suave para azul-petróleo claro e depois para dourado na cartela.
Som: vento largo, um trovão muito distante e baixo, um silêncio longo; nota de mistério que se abre; silêncio na cartela.
Continuidade: o Orum do P7; os leitos de rio secos preparam o Ep. 24 P1 (terra seca vista do alto).
Corte: fade para a cartela final.
Regras: Olodumarê só luz; sem corpos; luminoso. Ok.

## 5. Notas para o Vinicius
1. O Ep. 22 conta o desaparecimento de Xangô só com o mistério: ele sai a pé, o clarão cai na floresta vazia e o povo não vê nada. Nenhum corpo, nenhum enforcamento, nenhuma cena de morte. "Obá Kossô" é só a frase do povo (a rainha Obá do Ep. 19 não aparece).
2. O palácio aparece de pé com marcas claras do fogo (palha nova e fumaça na base). Se preferir só as ruínas do Ep. 20, a P1 e o salão do P2 mudam de cenário.
3. O gesto de Xangô no P2 é só andar de costas até a porta; o oxê fica em repouso apoiado no trono.

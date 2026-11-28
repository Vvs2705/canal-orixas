# Decupagem anime80 · Ep. 23, Origens: Oxalufã na prisão de Xangô, Parte 2

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep23/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de seca e de perdão, sem doença mostrada e sem castigo: a "terra seca" é terra rachada em ocre, rosa e dourado sob céu claro; a "sala escura de pedra" é a cela de pedra clara com luz pérola do Ep. 21; as crianças aparecem só cansadas e quietas, nunca doentes em cama; a chuva é mansa e luminosa. Nada de rito das "águas de Oxalá".

## 1. Ficha do episódio
- Série: Origens: Oxalufã, Parte 2. Título: "Oxalufã na prisão de Xangô". Duração estimada: ~76,1 s de fala + 7 s de cartela = ~83,1 s (alvo 1:10 a 1:30). 159 palavras, 13 falas.
- 9 planos (o P5 do roteiro, "Xangô baixa a cabeça, depois carrega o velho", vira dois: a cabeça baixa e os ombros).
- Continuidade: Origens ímpar, depois do Ep. 21 (Parte 1) e do Ep. 22 (Parte 12); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Oxalufã de costas na margem do rio que volta a correr, olhando as nuvens brancas). Segue de perto o Ep. 21: o P2 reaproveita a cela da `ep21/.../B1_cela_luz.png` (o velho com a mancha de dendê); Oxalufã, a cela e Oyó são os do Ep. 21. Xangô é o do Ep. 14, aqui sem o oxê na mão (apoiado em repouso). Aqui o palácio de Oyó está inteiro, como antes do raio (Origens conta outro tempo do Ep. 20). Fecha a Parte 13 (Ep. 24, Iemanjá) com a cartela "A saga da criação continua na Parte 13."

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxalufã (P2, P5, P6, P7, P9) | `episodios/ep21/anime80/arte/cenarios/C_oxalufa.png` | CRIAR FOLHA no Ep. 21 (ficha 4.15 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seção 17 e `REFERENCIAS_VISUAIS.md`): o corpo e o rosto do Obatalá em versão velho (curvado, passo curto, cabelo e barba brancos longos, sem repartir), adê de contas brancas com pomba e chorão fino, espaçado e translúcido até o nariz (olhos legíveis; ficha 4.15 atualizada), opaxorô de 3 níveis, tudo marfim `#F3EEE3`, contas brancas, braceletes de prata, descalço. Aqui o pano ainda tem a mancha de dendê (ocre-alaranjada), que no P9 aparece já apagada e quase invisível. Ligar também `C_obatala.png` (rosto e adê) |
| Xangô (P4, P5, P6) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7): sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, pano vermelho e branco, capa curta, cobre. Aqui o oxê fica APOIADO NA PAREDE da cela (P5) e nunca em golpe; no P6 ele não o carrega (as duas mãos seguram o velho) |
| Mensageiros (P4, de costas, pequenos) | `ep14/.../C_povo_oyo_homem.png` (variações) | CRIAR FOLHA no Ep. 14 (ficha 4.14): três homens do povo, algodão cru, faixa ocre no peito, sem armas; sem vermelho puro, sem azul-escuro |
| Povo de Oyó e crianças (P3, P8) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png`; crianças: variação de `ep17` (`B5_nove_filhos.png`, quando existir) | CRIAR FOLHA no Ep. 14 (ficha 4.14); crianças sem folha própria (2 a 10 anos, algodão cru, ocre e índigo desbotado, descalças). Variar rosto e pano |
Sem guardas nem cavalo neste episódio. Olodumarê não aparece.

## 3. Lista de imagens
Novas (8), em `episodios/ep23/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_terra_rachada.png | P1 |
| B2_campo_murcho.png | P3 |
| B3_xango_mensageiros.png | P4 |
| B4_xango_cabeca_baixa.png | P5 |
| B5_xango_carrega_velho.png | P6 |
| B6_rosto_oxalufa.png | P7 |
| B7_chuva_mansa_oyo.png | P8 |
| B8_oxalufa_horizonte.png | P9 |
Reaproveitada: P2 = `/mnt/project-files/canal-orixas/episodios/ep21/anime80/arte/cenarios/B1_cela_luz.png` (a cela de pedra, o velho sentado com a mancha de dendê e o feixe de luz; o Ep. 21 gera primeiro; câmera em sentido contrário ao do Ep. 21). Referências de cenário ligadas: `ep14/.../B1_oyo_ceu.png` e `B2_xango_patio.png` (Oyó e pátio do palácio) no P3 e P4; `ep21/.../B6_portao_oyo.png` (o portão) no P5; `ep21/.../B7_cela_sentado.png` (a cela) no P5 e P7.

## 4. Cartelas
- Abertura: "ORIGENS · PARTE 2" (dourado, 50) + "OXALUFÃ NA" / "PRISÃO" / "DE XANGÔ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oyó" em L01, "Oxalufã" em L03, "Xangô" em L07.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 13" / "SIGA O CANAL". Entra ~0,4 s depois de L13 (a própria L13 diz a frase; a cartela só repete em letras).

---

### P01, Sete anos sem chuva   [L01, L02] · ~0,0 a 11,7 s (estimado)
Intenção: abrir com a seca: uma terra que espera chuva há muito tempo.
Narração: L01 "Em Oyó, fazia sete anos que a chuva não vinha." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_terra_rachada.png
Prompt da imagem: Terra rachada e leito de rio seco de Oyó vistos rente ao chão, plano largo vertical, hora dourada do fim de tarde: no primeiro plano, a terra de barro ocre e rosa em placas rachadas, com um filete de capim seco; o leito do rio seco serpenteia do primeiro plano até o fundo, vazio, com pedras claras redondas; ao longe, à esquerda, os muros claros de Oyó e o palácio de telhado alto, pequenos; céu limpo de azul pálido a dourado, sem uma nuvem, um sol baixo enorme e quente. Sem pessoas, sem animais mortos, sem ossos. Leito de rio entre y 600 e 1300; palácio entre y 450 e 650. Canto inferior direito: terra calma. [ESTILO]. Referências de cenário ligadas: ep14/.../B1_oyo_ceu.png (mesma Oyó).
Câmera (código): desliza rente ao chão, da esquerda para o fundo: (0,3, 0,75, zoom 1,2) → (0,6, 0,58, zoom 1,05), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; poeira dourada soprando rente ao chão (partículas); ondas de calor leves no horizonte (deslocamento senoidal de 1 px); glow do sol baixo; legenda dourada "Oyó" na L01.
Som: vento seco e baixo, um grilo, nenhum som de água; sino quando o título entra; nota longa de espera.
Continuidade: abre a seca que pesa em todo o episódio; o rio seco volta a correr no P8 e no P9.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem animais mortos nem ossos; luminoso. Ok.

### P02, O velho na cela   [L03, L04] · ~13,4 a 24,6 s (estimado)
Intenção: ligar à Parte 1: o velho que não fez mal a ninguém continua preso.
Narração: L03 "Numa das versões, o velho Oxalufã estava preso no palácio de Xangô." L04 "Ele tinha sido tomado por ladrão, mas não havia feito mal a ninguém."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep21/anime80/arte/cenarios/B1_cela_luz.png` (a cela de pedra e barro claros; o velho sentado, o opaxorô ao lado, o feixe de luz, a mancha de dendê no pano).
Câmera (código): lateral e de perto, em sentido contrário ao do Ep. 21: (0,62, 0,52, zoom 1,2) → (0,4, 0,47, zoom 1,4), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada no feixe; feixe respirando; glints nas contas e nos braceletes; legenda dourada "Oxalufã" na L03; em L04 o brilho do feixe sobe 8 % no rosto.
Som: silêncio de pedra, respiração calma do velho, um pingo distante; nota quente e longa.
Continuidade: a mesma cela do Ep. 21 P1 e P7; ligar com o P5 (a cela de onde ele sai).
Corte: seco.
Regras: sem correntes, sem castigo; sem pose de oração; luminoso. Ok.

### P03, A seca no povo   [L05, L06] · ~25,0 a 34,5 s (estimado)
Intenção: o preço da injustiça: o rio seca, a plantação murcha, o povo fica quieto.
Narração: L05 "Desde que ele fora trancado, o rio secou e as colheitas murcharam." L06 "As crianças adoeciam, e ninguém sabia dizer por quê."
Imagem: NOVA B2_campo_murcho.png
Prompt da imagem: Campo de Oyó em fim de tarde dourada, plano geral vertical: no primeiro plano e no meio, fileiras de inhame, milho e capim murchos e amarelados, curvados sobre a terra rachada ocre; ao fundo, casas de barro claro de telhado de palha e um leito de rio seco. No centro-esquerda, na sombra de uma casa à direita da porta, duas crianças do povo de Oyó (uns 6 e 9 anos, algodão cru e ocre) sentadas e quietas, cansadas, olhando o chão, com uma mulher adulta do povo ao lado, de cócoras, abraçando uma delas e olhando para o céu com preocupação (nunca doentes em cama, nunca desesperadas). Céu limpo, sol baixo e dourado. Rostos entre y 500 e 850. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: povo → C_povo_oyo_mulher.png; cenário ← ep14/.../B1_oyo_ceu.png. Sem corpos, sem camas, sem cenas de doença, sem sangue.
Câmera (código): panorâmica lenta, da plantação murcha para as crianças: (0,7, 0,55, zoom 1,05) → (0,3, 0,52, zoom 1,3), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira soprando; capim e plantas em seno leve, mais caídas; glints no dourado do capim; glow de sol baixo.
Som: vento seco, uma criança tossindo bem de leve, uma voz de mãe sem palavras, silêncio; nota longa de preocupação.
Continuidade: a mesma Oyó e o mesmo leito seco do P1; o povo liga ao P4 (a decisão de Xangô).
Corte: seco.
Regras: crianças cansadas, nunca doentes em cena; luminoso. Ok.

### P04, A decisão de Xangô   [L07, L08] · ~34,8 a 47,3 s (estimado)
Intenção: a justiça do rei: ele não suporta o sofrimento e manda descobrir a causa; a verdade vem em sussurro.
Narração: L07 "Então Xangô mandou procurar a causa, porque não suportava ver o povo sofrer." L08 "Descobriram que o velho de roupa branca, preso por engano, era um orixá muito antigo."
Imagem: NOVA B3_xango_mensageiros.png
Prompt da imagem: Pátio do palácio de Oyó de manhã, luz dourada, câmera baixa, plano médio-geral. No centro-esquerda, Xangô de pé em três quartos, olhando para o horizonte com a testa franzida de preocupação e justiça, a mão direita aberta apontando o portão do palácio (o gesto de mandar), a mão esquerda ao lado do corpo; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, cobre, SEM oxê (deixado fora de quadro), sem marcas faciais. À direita e atrás, no pátio, três mensageiros do povo de Oyó (algodão cru, faixa ocre) de costas, saindo pelo portão em passo rápido, em direções diferentes, um ainda virando a cabeça para ouvir. Colunas de madeira entalhada e muros claros. Rosto de Xangô entre y 420 e 780. Canto inferior direito: chão do pátio calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png; mensageiros → C_povo_oyo_homem.png; cenário ← ep14/.../B2_xango_patio.png. Sem fúria, sem arma em punho.
Câmera (código): em L07 fica em Xangô e aproxima: (0,35, 0,55, zoom 1,15) → (0,35, 0,45, zoom 1,35); em L08 desliza para os mensageiros que saem: → (0,65, 0,55, zoom 1,2), ease in-out, 12,5 s; sem tremida.
Cel: opcional, três mensageiros de costas (cels simples) andando a 10 px por quadro em direção ao portão, y do pé ≈ 1250, altura 220 a 260 px, na L08.
Luz e efeitos: capa em seno leve; poeira dourada; glints no cobre; sweep dourado no pátio; um brilho branco suave e discreto no canto do quadro em L08 (a "descoberta" do velho, sem figura).
Som: passos rápidos dos mensageiros, vozes de pátio, sino régio; um sussurro baixo de voz sem palavras em L08; música com um acorde que se abre.
Continuidade: o pátio e o palácio do Ep. 14 (inteiros); Xangô sem oxê e sem fúria; os mensageiros ligam ao P5.
Corte: seco.
Regras: oxê fora da mão; gesto de mandar, não de rito; luminoso. Ok.

### P05, Xangô baixa a cabeça   [L09] · ~47,7 a 53,3 s (estimado)
Intenção: o momento do reconhecimento: o rei diante do velho, humilde.
Narração: L09 "Xangô correu até a prisão e, ao ver o velho, baixou a cabeça."
Imagem: NOVA B4_xango_cabeca_baixa.png
Prompt da imagem: A porta aberta da cela de pedra e barro claros de Oyó, vista de fora, plano médio ao amanhecer. No centro-esquerda, em primeiro plano, Xangô de pé em três quartos de frente, a cabeça baixa, os olhos voltados para o chão e depois para dentro, expressão de respeito e vergonha digna (sem teatro), os ombros caídos, as mãos abertas ao lado do corpo; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, cobre; o oxê apoiado e deitado em repouso contra a parede de barro ao lado da porta, longe das mãos. Dentro da cela, ao fundo e à direita da porta, o velho Oxalufã sentado, pequeno e tranquilo, olhando para ele, manto marfim com a mancha de dendê, opaxorô ao lado, uma luz pérola e dourada o envolve. Rosto de Xangô entre y 450 e 800. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png; Oxalufã → C_oxalufa.png; cenário ← ep21/.../B7_cela_sentado.png. Sem violência, sem pose de reza (o gesto é só baixar a cabeça), sem ajoelhar em rito.
Câmera (código): empurra devagar para o rosto de Xangô, depois sobe levemente para o velho dentro: (0,4, 0,6, zoom 1,0) → (0,42, 0,42, zoom 1,4), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: capa em seno leve; poeira dourada na luz da porta; glints no cobre e nas contas; glow pérola em volta do velho.
Som: passos correndo e parando, um suspiro curto de Xangô, silêncio; nota de reverência calorosa.
Continuidade: a cela do P2 vista de fora; o velho com a mancha; o oxê em repouso apoiado na parede segue ali.
Corte: seco.
Regras: cabeça baixa, não ajoelhado em rito; oxê em repouso; luminoso. Ok.

### P06, Nos ombros do rei   [L10] · ~53,7 a 59,3 s (estimado)
Intenção: o perdão em gesto: o rei carrega o velho de volta ao caminho, e o velho aceita sem pressa.
Narração: L10 "Pediu perdão e levou o velho nos próprios ombros, de volta ao caminho."
Imagem: NOVA B5_xango_carrega_velho.png
Prompt da imagem: Plano médio-geral ao amanhecer dourado, no portão aberto de Oyó, de onde sai uma estrada de terra clara que se perde no horizonte. No centro-esquerda, Xangô de lado em três quartos, de pé e firme, carregando nas costas e nos ombros o velho Oxalufã, que o abraça pelo pescoço e pelos ombros com a mão esquerda e segura o opaxorô na mão direita, o cajado erguido na vertical; o velho olha tranquilo para a frente, o manto marfim com a mancha de dendê ao vento; Xangô olha para a frente com o rosto firme, a cabeça erguida, respeito no olhar; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, cobre, sem oxê. Atrás deles, no portão, alguns moradores do povo olham em silêncio, e depois, bem ao fundo, as torres claras de Oyó. Rostos entre y 450 e 850. Canto inferior direito: estrada calma. [ESTILO]. Referências ligadas: Xangô → C_xango.png; Oxalufã → C_oxalufa.png; cenário ← ep21/.../B6_portao_oyo.png e ep12/.../B7_estrada_oyo.png. Sem violência, sem cavalo, sem procissão.
Câmera (código): acompanha da esquerda para a direita, na altura do peito: (0,3, 0,55, zoom 1,1) → (0,55, 0,5, zoom 1,3), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: manto e capa ao vento (seno leve, 12 fps); poeira dourada nos pés; sweep de luz da manhã; glints nos braceletes e no opaxorô; sino do opaxorô só como brilho.
Som: passos firmes e lentos, sino do opaxorô a cada passo, vento; música que abre em acorde quente.
Continuidade: a saída da cela do P5; o portão do Ep. 21 P6, agora aberto para ele sair; a estrada liga ao P9.
Corte: seco.
Regras: perdão sem humilhar o velho; luminoso. Ok.

### P07, A calma é a força   [L11] · ~59,7 a 64,5 s (estimado)
Intenção: o centro moral do episódio: o rosto de quem não guarda raiva.
Narração: L11 "Oxalufã não guardou raiva, pois a calma era a sua força."
Imagem: NOVA B6_rosto_oxalufa.png
Prompt da imagem: Close do rosto de Oxalufã em três quartos, no centro-esquerda do quadro (olhos em y 500 a 640), pele marrom-escura, cabelo e barba brancos longos, adê de contas brancas com pomba e chorão fino e translúcido até o nariz (olhos e o leve sorriso legíveis através dele), linhas finas de Ifé na lateral do rosto, expressão serena e branda, os olhos levemente úmidos e um leve sorriso, olhando para a frente e um pouco para cima; manto marfim com a mancha quase apagada, três voltas de contas brancas; luz pérola da manhã e luz dourada de recorte nas bordas do rosto, fundo desfocado de céu claro rosa e dourado. Sem halo, sem mãos unidas. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png (e C_obatala.png para o rosto e o adê).
Câmera (código): empurra devagar: (0,4, 0,45, zoom 1,0) → (0,4, 0,4, zoom 1,4), ease in-out, 4,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada fina; glow suave nas bordas; barba e cabelo em seno bem leve; respiração lenta (zoom de 0,6 %).
Som: respiração calma, vento baixo, uma nota longa e clara.
Continuidade: o mesmo velho, a mancha já desbotada (um dia depois); o fundo claro liga à chuva do P8.
Corte: seco.
Regras: sem halo; rosto brando, nunca humilhado; luminoso. Ok.

### P08, A chuva mansa   [L12] · ~64,8 a 70,9 s (estimado)
Intenção: a resposta da natureza: o rio vai voltar, a chuva cai sem estrondo.
Narração: L12 "Naquele dia, nuvens brancas cobriram Oyó, e a chuva caiu mansa sobre a terra."
Imagem: NOVA B7_chuva_mansa_oyo.png
Prompt da imagem: Panorama vertical de Oyó em chuva mansa, de uma pequena elevação com capim, tarde clara: na base, no centro-esquerda, cinco pessoas do povo de Oyó (algodão cru, ocre e índigo desbotado; adultos e duas crianças) de costas, de pé, olhando para o céu e sorrindo, a chuva molhando os ombros, uma criança estendendo as mãos abertas para as gotas (gesto de alegria, não de rito); abaixo e adiante, a cidade de muros claros e telhados de palha brilhando de chuva, com o palácio de telhado alto, e um leito de rio ainda seco começando a ter um fio de água. Em cima, nuvens brancas e macias cobrindo o céu, luz clara e dourada entre elas, fios finos de chuva prateada e um arco-íris pálido muito discreto no vão. Claro e vivo, sem escuridão. Povo entre y 900 e 1300; nuvens entre y 150 e 800. Canto inferior direito: capim e chuva calmos. [ESTILO]. Referências ligadas: povo → C_povo_oyo_*.png (variar rosto e pano); cenário ← ep14/.../B1_oyo_ceu.png. Sem rito, sem oferenda, sem relâmpago forte.
Câmera (código): sobe das pessoas e da cidade para as nuvens brancas e a luz: (0,45, 0,75, zoom 1,0) → (0,5, 0,22, zoom 1,4), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: chuva em código (partículas finas e prateadas caindo em diagonal leve); nuvens brancas em deslocamento lento; brilho nas telhas molhadas (glints); glow dourado nos vãos; fio de água cintilando no leito seco.
Som: o primeiro pingo, depois chuva suave e crescente sobre palha e capim, risada de criança ao longe, um trovão muito distante e brando; música que abre e se enche de calor.
Continuidade: o céu claro do P7; o leito seco do P1 e do P3 agora com água; abre o P9.
Corte: seco (a pausa longa vem antes de L13).
Regras: criança com mãos abertas é alegria, não rito; luminoso. Ok.

### P09, O horizonte   [L13] · ~72,7 a 76,1 s (estimado)
Intenção: o fecho da assinatura de Origens: o herói sozinho olhando o horizonte, e o convite para a próxima Parte.
Narração: L13 "A saga da criação continua na Parte 13."
Imagem: NOVA B8_oxalufa_horizonte.png
Prompt da imagem: Margem de um rio de Oyó ao fim da chuva, fim de tarde dourado e rosa, plano geral vertical: no centro-esquerda, Oxalufã de costas e em três quartos, de pé, curvado e sereno, apoiado no opaxorô na mão direita, o manto marfim com a mancha de dendê já quase apagada (apenas um tom ocre-pálido), olhando para o horizonte à frente; o rio diante dele, antes seco, agora com água correndo lenta e prateada entre as pedras; ao longe, as colinas e o céu de nuvens brancas que se abrem em dourado e rosa, um arco-íris pálido discreto; capim verde brotando nas margens. Cabeça entre y 450 e 800; horizonte em y 600. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: Oxalufã → C_oxalufa.png; cenário ← B7_chuva_mansa_oyo.png. Sem halo, sem prece, sem oferenda.
Câmera (código): afasta devagar do velho e abre para o horizonte: (0,4, 0,55, zoom 1,4) → (0,45, 0,5, zoom 1,0), ease in-out, 3,4 s; depois cartela.
Cel: nenhum.
Luz e efeitos: água cintilante no rio (glints correndo); capim e manto em seno leve; partículas douradas; fade suave para dourado na cartela.
Som: rio correndo baixinho, passarinhos, vento leve, uma nota longa e calma; silêncio na cartela.
Continuidade: a mesma Oyó, agora com chuva; o rio do P1 corre de novo; abre a Parte 13 (Ep. 24), que fala de onde vêm os rios.
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; luminoso. Ok.

## 5. Notas para o Vinicius
1. Duas passagens do roteiro ("sala escura de pedra" e "as crianças adoeciam") viraram cela clara com luz pérola e crianças só cansadas e quietas, sem doença mostrada, para cumprir luminoso e digno.
2. O P5 do roteiro (Xangô baixa a cabeça e depois carrega o velho) foi dividido em dois planos (P5 e P6), cada um com a sua imagem, porque são dois momentos-chave. A pausa longa continua antes de L13.
3. Xangô aparece sem o oxê nas mãos em todo o episódio (apoiado em repouso na parede da cela), para os gestos de baixar a cabeça e de carregar o velho ficarem limpos.
4. A cartela final repete em letras a frase que a L13 já diz; se a voz real mostrar que L13 termina colada ao fim, a cartela entra ~0,4 s depois.

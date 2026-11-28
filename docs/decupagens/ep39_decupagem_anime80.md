# Decupagem anime80 · Ep. 39, Origens: Omolu, o filho que Iemanjá criou

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep39/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas: depois de L02 e antes de L12, como nos outros episódios, já que o roteiro não marca pausa própria); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de cuidado e de maternidade, sem conflito e sem perigo: o bebê é sempre mostrado em segurança e em paz (deitado em pano de algodão cru bem acima da linha da maré, sol suave, mar manso; a água nunca chega até ele; gaivotas calmas, nenhum bicho perto). O "corpo todo marcado" (L04) fica só na narração: nenhuma marca, ferida ou pele doente aparece; o bebê vai enrolado em pano cru, só com o rostinho sereno e as mãozinhas lisas à mostra. Nanã deixa o filho com ternura e aflição, nunca com frieza (ela não carrega nem embala o filho, como manda a ficha: só ibiri como adereço em repouso). Iemanjá não aparece com criança no colo em plano de retrato: o gesto de pegar é um close nas mãos e o resto é ao lado, em pé (ver nota 2). Sem sereia, sem cauda, sem rito, sem oferenda. "Dia após dia" é luz e estações do céu.

## 1. Ficha do episódio
- Série: Origens: Omolu. Título: "Omolu, o filho que Iemanjá criou". Duração estimada: ~76,2 s de fala + 7 s de cartela = ~83,2 s (alvo 1:10 a 1:30), estimada. 160 palavras, 12 falas.
- 8 planos, os mesmos do roteiro (P1 a P8), um por grupo de falas. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: Origens ímpar, logo depois da Parte 20 (Ep. 38, Omolu e a palha na festa) e do Ep. 37 (Euá); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Omolu já crescido, de costas, olhando o mar ao fim da tarde). Pareia com o Ep. 40 (Parte 21, O vento que revelou Omolu). O Omolu adulto do P8 é o homem do manto cru do Ep. 38 (folha `C_omolu_pano.png`); a palha só virá depois (L12). O mar e a praia de Iemanjá são os do Ep. 24. A cartela final fala da Parte 21.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Bebê Omolu (P1 a P4, P6) | `episodios/ep39/anime80/arte/cenarios/C_omolu_bebe.png` | CRIAR FOLHA (neste Ep. 39; ficha 4.25 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11): bebê de poucos meses, pele marrom-escura lisa e sem marcas, cabecinha com pouco cabelo crespo, enrolado em pano de algodão cru `#D8C7A3` até o pescoço (só o rostinho sereno, de olhos fechados ou entreabertos, e uma mãozinha à mostra), deitado de lado, de frente, sobre um pano maior claro; uma tira vermelha `#A3242A` na borda do pano; sem palha, sem contas. Fundo cinza liso |
| Omolu criança (P7) | `episodios/ep39/anime80/arte/cenarios/C_omolu_crianca.png` | CRIAR FOLHA (neste Ep. 39): menino de uns 8 anos, esguio, pele marrom-escura lisa e sem marcas, cabelo crespo curto, olhar atento e gentil; túnica curta de algodão cru `#D8C7A3` amarrada na cintura com uma faixa vermelha `#A3242A`, pulseira fina de contas pretas, vermelhas e brancas, descalço; nenhuma palha (ficha 4.25). Corpo inteiro, de frente, em pé, fundo cinza liso |
| Omolu adulto sem palha (P8, de costas) | `episodios/ep38/anime80/arte/cenarios/C_omolu_pano.png` | CRIAR FOLHA no Ep. 38 (ficha 4.25; manto longo de algodão cru com capuz, ombros levemente caídos, faixa vermelha na cintura, rosto nunca visível); aqui só de costas |
| Nanã (P2, P3) | `episodios/ep06/anime80/arte/cenarios/C_nana.png` | CRIAR FOLHA no Ep. 6 (ficha 4.1): anciã pequena e curvada, mas digna, cabelo branco curto, adê baixo de pano lilás-roxo `#9B7DB8` com borda de ráfia clara e chorão de contas lilás e brancas, fino, espaçado e translúcido, até a altura do nariz (olhos e expressão legíveis), saia de camadas lilás, pano branco no peito, fios longos de contas brancas rajadas de azul-escuro `#2C3E6B`, faixas lilás e branco nos punhos, descalça; ibiri na mão direita, em repouso como bengala leve. Nunca carregando bebê, nunca embalando |
| Iemanjá (P5, P6, P7) | `episodios/ep24/anime80/arte/cenarios/C_iemanja.png` | CRIAR FOLHA no Ep. 24 (ficha 4.16 do `PERSONAGENS_ANIME80.md`): mulher madura de ~45 anos, alta, corpo cheio e firme, pele marrom-escura, adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), vestido longo branco leve com pano azul-claro `#8FC3E6` na cintura, contas azul-claro e transparentes, braceletes de prata, descalça, abebé prateado na mão direita (baixo). Nunca cauda, sereia, rosa branca, barquinho. No P6 e P7 o abebé fica preso na faixa da cintura, fora de uso, para liberar as mãos |
| Orixás ao fundo (P8, só cor) | refs de cor: lilás (Nanã) e azul-claro (Iemanjá) | no P8, dois brilhos suaves de cor no céu e no mar, sem figura |
Sem Ogum, sem Obatalá, sem Oyá, sem Olodumarê, sem rito.

## 3. Lista de imagens
Novas (8), em `episodios/ep39/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_praia_bebe_amanhecer.png | P01 |
| B2_nana_bebe_areia.png | P02 |
| B3_nana_se_afasta.png | P03 |
| B4_mare_sol_bebe.png | P04 |
| B5_iemanja_caminha_areia.png | P05 |
| B6_maos_iemanja_bebe.png | P06 |
| B7_casa_iemanja_crianca.png | P07 |
| B8_omolu_costas_mar.png | P08 |
Reaproveitadas: nenhuma imagem pronta serve (a praia do Omolu, o bebê e a casa são novos). Referência de cenário ligada: `ep24/.../B2_iemanja_mar.png` (a mesma praia e o mesmo mar) em todos os planos de praia (P1 a P6, P8); `B1_praia_bebe_amanhecer.png` nos P2 a P6. Folhas a gerar antes das cenas: `C_omolu_bebe.png` e `C_omolu_crianca.png` (aqui), `C_nana.png` (Ep. 6), `C_iemanja.png` (Ep. 24), `C_omolu_pano.png` (Ep. 38).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OMOLU, O FILHO" / "QUE IEMANJÁ" / "CRIOU" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Omolu" e "Nanã" em L03; "Iemanjá" em L07.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 21" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O bebê sozinho na beira do mar   [L01, L02] · ~0,0 a 13,4 s (estimado)
Intenção: Abrir com ternura e quietude: um bebê pequeno deitado na areia, num amanhecer calmo e luminoso.
Narração: L01 "Um bebê foi deixado sozinho na beira do mar, numa manhã de vento calmo." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_praia_bebe_amanhecer.png
Prompt da imagem: Praia ao amanhecer, plano geral baixo, quase ao nível da areia, luz dourada e rosa suave, vento calmo: no centro-esquerda, bem pequeno, um bebê de pele marrom-escura lisa, enrolado em pano de algodão cru com uma tira vermelha na borda e deitado de lado sobre um pano maior claro estendido na areia seca e firme, bem acima da linha da água, só o rostinho sereno e uma mãozinha à mostra, dormindo em paz; em volta, a areia clara com pequenas conchas e a marca leve do vento; ao fundo, o mar manso azul-claro e prateado com ondas pequenas que não chegam perto, uma linha de espuma longe, o sol nascendo baixo no horizonte e um céu em degradê de dourado, rosa e azul-claro; duas gaivotas pequenas voando longe. Bebê entre y 800 e 1000 (ponto pequeno, centro-esquerda). Canto inferior direito: areia e conchas calmas. [ESTILO]. Referências ligadas: bebê → C_omolu_bebe.png; cenário ← `ep24/.../B2_iemanja_mar.png`. Sem marcas na pele, sem perigo, sem animais perto, sem rito, sem escuro.
Câmera (código): baixa, aproxima devagar do bebê a partir da areia: (0,5, 0,7, zoom 1,0) → (0,4, 0,6, zoom 1,5), ease in-out, 13,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; ondinhas e espuma em movimento longe; glints do sol na água; pano do bebê em seno mínimo (respiração); gaivotas em partículas; poeira dourada; sweep suave do amanhecer.
Som: ondas muito calmas, vento leve, gaivotas distantes; um sino quando o título entra; música terna e solitária, uma nota de carinho.
Continuidade: o mar do Ep. 24 (Iemanjá); o bebê é o mesmo dos P2 a P6; leva ao P2 (Nanã chega).
Corte: seco (a pausa longa vem antes de L03).
Regras: bebê em paz e em segurança, sem marca, sem perigo; sem rito; luminoso. Ok.

### P02, Nanã ao lado do filho   [L03, L04] · ~15,1 a 27,7 s (estimado)
Intenção: Apresentar mãe e filho: Nanã, a mais antiga das águas paradas, de pé ao lado do bebê, e a fragilidade dele que pede cuidado.
Narração: L03 "Numa das versões, ele é Omolu, filho de Nanã, a mais antiga das águas paradas." L04 "Omolu nasceu frágil, com o corpo todo marcado, e precisava de muito cuidado."
Imagem: NOVA B2_nana_bebe_areia.png
Prompt da imagem: Praia ao amanhecer dourado e rosa, plano médio-geral vertical: no centro-esquerda, em pé na areia firme ao lado do pano onde está o bebê, Nanã, anciã pequena, levemente curvada e digna, pele marrom-escura enrugada, cabelo curto branco, adê baixo de pano lilás-roxo com borda de ráfia clara e chorão de contas lilás e brancas, fino, espaçado e translúcido, até a altura do nariz (olhos, a ternura e a aflição legíveis através dele), saia ampla de camadas lilás, pano branco cruzado no peito, fios longos de contas brancas rajadas de azul-escuro, faixas lilás e brancas nos punhos, descalça, o ibiri apoiado na mão direita como uma bengala leve, a mão esquerda aberta junto ao peito; ela olha para o bebê com ternura profunda e uma sombra de aflição no olhar, o rosto inclinado para baixo; no chão, ao lado dos pés dela, o bebê enrolado em pano de algodão cru, deitado sobre o pano claro, de rostinho sereno; ao fundo, o mar manso e a bruma lilás baixa se misturando com o dourado do amanhecer. Nanã entre y 500 e 1250, rosto entre y 480 e 750; bebê entre y 1000 e 1150, à esquerda dos pés dela. Canto inferior direito: areia e mar calmos. [ESTILO]. Referências ligadas: Nanã → C_nana.png; bebê → C_omolu_bebe.png; cenário ← B1_praia_bebe_amanhecer.png. Sem Nanã com bebê no colo, sem choro dramático, sem marcas na pele do bebê, sem rito.
Câmera (código): alterna entre os dois: começa em Nanã (0,35, 0,5, zoom 1,2) e, em L04, desce ao bebê (0,38, 0,75, zoom 1,4), ease in-out, 12,6 s; sem tremida.
Cel: opcional, Nanã (recorte, `C_nana.png`) com respiração lenta de 1 px a 12 fps.
Luz e efeitos: legenda dourada "Omolu" e "Nanã" em L03; bruma lilás baixa deslizando em cartões com alpha; ondinhas; glints; poeira dourada; pano do bebê em seno mínimo.
Som: ondas muito calmas, um respirar longo e fundo de Nanã, o vento fino; música com uma nota grave de ternura e preocupação.
Continuidade: a praia e o bebê do P1; Nanã é a da Parte 6 e 7; leva ao P3.
Corte: seco.
Regras: Nanã com adê e véu erguido (rosto visível), ibiri só adereço, nunca com o bebê no colo; nada de marcas na pele; sem rito; luminoso. Ok.

### P03, Nanã se afasta   [L05] · ~28,0 a 32,8 s (estimado)
Intenção: O momento difícil, sem frieza: ela, sem saber cuidar dele, deixa o filho na areia e se afasta devagar, e a cor lilás vai sumindo na distância.
Narração: L05 "Nanã, sem saber como cuidar dele, deixou o filho na areia."
Imagem: NOVA B3_nana_se_afasta.png
Prompt da imagem: Praia ao amanhecer dourado e rosa, plano geral vertical longo: em primeiro plano, bem à esquerda e pequeno, o bebê enrolado em pano cru deitado sobre o pano claro na areia, de rostinho sereno; mais ao fundo e mais à direita, bem menor, de costas e em três quartos, Nanã se afastando devagar pela areia em direção ao fim da praia, curvada, apoiada no ibiri, uma mão aberta junto ao coração, o rosto virado de leve para trás, olhando uma última vez para o filho com ternura; a figura dela lilás `#9B7DB8` e branca cada vez mais clara e menor, envolta em bruma lilás baixa que a cobre aos poucos, de modo que o contorno de Nanã vai se desfazendo em lilás pálido no horizonte; mar manso e céu em dourado e rosa. Bebê entre y 900 e 1050; Nanã entre y 650 e 950 (pequena). Canto inferior direito: areia e mar calmos. [ESTILO]. Referências ligadas: Nanã → C_nana.png; bebê → C_omolu_bebe.png; cenário ← B1_praia_bebe_amanhecer.png. Sem lágrima dramática, sem escuro, sem rito.
Câmera (código): fica com o bebê: parte de um plano que mostra os dois e se fecha no bebê enquanto ela some: (0,5, 0,6, zoom 1,0) → (0,25, 0,72, zoom 1,5), ease in-out, 4,8 s; sem tremida.
Cel: opcional, Nanã (recorte, `C_nana.png`, de costas) caminhando para o fundo a 12 fps e perdendo alpha de 100% a 20% em 4 s.
Luz e efeitos: bruma lilás subindo e engolindo Nanã em cartões com alpha; ondinhas; glints; poeira dourada; pano do bebê em seno mínimo.
Som: passos lentos na areia que se afastam, ondas muito calmas, um suspiro musical; música com uma nota de saudade.
Continuidade: a mesma praia dos P1 e P2; o bebê fica sozinho de novo; leva ao P4.
Corte: seco.
Regras: Nanã deixa o filho com tristeza e carinho, sem frieza; bebê em segurança; sem rito; luminoso. Ok.

### P04, A maré e o sol sobre o pequeno   [L06] · ~33,2 a 39,2 s (estimado)
Intenção: A passagem do tempo: a maré sobe e desce, o sol cruza o céu, e o pequeno segue em paz, protegido.
Narração: L06 "A maré subia e descia, e o sol cruzava o céu sobre o pequeno."
Imagem: NOVA B4_mare_sol_bebe.png
Prompt da imagem: Praia durante o dia, plano geral vertical, luz clara e dourada de meio de dia: em primeiro plano no centro-esquerda, o bebê enrolado em pano cru e deitado no pano claro, bem pequeno, em paz, com uma pequena sombra de nuvem passando por cima sem escurecer; a linha da maré em espuma ondulando ao fundo, mais perto do que antes mas sempre a muitos passos do bebê, sobre a areia molhada e brilhante; no céu, o sol alto e um arco leve de luz dourada desenhado de lado a lado como o caminho do sol, nuvens pérola em movimento; gaivotas voando longe. Bebê entre y 900 e 1050; céu entre y 250 e 800. Canto inferior direito: areia molhada e mar calmos. [ESTILO]. Referências ligadas: bebê → C_omolu_bebe.png; cenário ← B1_praia_bebe_amanhecer.png. A água nunca alcança o bebê, sem perigo, sem sombra escura, sem rito.
Câmera (código): fica quase fixa, com a luz mudando (time-lapse em código): (0,4, 0,65, zoom 1,15) → (0,4, 0,6, zoom 1,25), ease in-out, 6,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: time-lapse de cor em código: gradação do dourado do amanhecer ao azul-claro do meio-dia e ao rosa do fim de tarde em 6 s; o glow do sol corre em arco pelo céu; as ondas avançam e recuam em cartões com alpha, sem chegar ao bebê; nuvens em movimento; glints.
Som: ondas subindo e descendo em ritmo calmo e mais rápido (time-lapse), gaivotas, vento; música com um motivo que gira, como relógio.
Continuidade: a praia e o bebê do P3; a luz passa do amanhecer ao fim de tarde, e o P5 abre em fim de dia dourado.
Corte: seco.
Regras: bebê protegido, maré sempre longe; sem perigo; luminoso. Ok.

### P05, Iemanjá caminha na areia   [L07] · ~39,6 a 43,9 s (estimado)
Intenção: A chegada da mãe das águas: Iemanjá passa pela areia, azul e prata, serena.
Narração: L07 "Até que Iemanjá, a mãe das águas, passou por ali."
Imagem: NOVA B5_iemanja_caminha_areia.png
Prompt da imagem: Praia ao fim de tarde dourado e rosa, plano médio-geral vertical: no centro-esquerda, Iemanjá de corpo inteiro, caminhando de perfil em três quartos pela areia firme junto à linha da espuma, passos calmos e firmes: mulher madura de uns 45 anos, alta, corpo cheio, pele marrom-escura quente, rosto acolhedor de olhar profundo e calmo, adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), vestido longo e leve branco, pano amplo azul-claro `#8FC3E6` na cintura voando ao vento, fio de contas azul-claro e transparentes, braceletes de prata, descalça com os pés na espuma, o abebé prateado na mão direita, baixo junto ao quadril; à esquerda, ao longe, bem pequeno, o bebê no pano claro na areia, ainda não visto por ela; o mar azul-petróleo claro brilhando em prata, ondas suaves; no céu, dourado, rosa e azul-claro; gaivotas. Iemanjá entre y 450 e 1250, rosto entre y 450 e 750; bebê entre y 1000 e 1100 à esquerda. Canto inferior direito: areia e espuma calmas. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; bebê → C_omolu_bebe.png (pequeno); cenário ← `ep24/.../B2_iemanja_mar.png`. Sem cauda, sem sereia, sem rosa branca, sem barquinho, sem abebé erguido, sem rito.
Câmera (código): acompanha o passo dela, deslizando para a direita: (0,3, 0,6, zoom 1,1) → (0,55, 0,58, zoom 1,2), ease in-out, 4,3 s; balanço leve de passo (2 px).
Cel: opcional, Iemanjá (recorte, `C_iemanja.png`) andando da esquerda para o centro a 12 fps; o pano e o vestido em seno.
Luz e efeitos: legenda dourada "Iemanjá" em L07; ondas e espuma em movimento; glints de prata no mar e nos braceletes; sweep azul-claro e prateado do fim de tarde; gotinhas e poeira dourada.
Som: ondas calmas, gaivotas, vento; tilintar leve de prata; um sino régio e doce na entrada dela; música acolhedora com um acorde aberto.
Continuidade: o mar dos P1 a P4 e do Ep. 24; ela ainda não viu o bebê; leva ao P6.
Corte: seco.
Regras: sem cauda; abebé baixo, nunca em rito; pele escura; luminoso. Ok.

### P06, As mãos que pegam o bebê   [L08] · ~44,3 a 48,6 s (estimado)
Intenção: O gesto de acolher: Iemanjá levanta o bebê com cuidado. Close só nas mãos, para o gesto falar sozinho.
Narração: L08 "Ela o pegou no colo e o levou para casa."
Imagem: NOVA B6_maos_iemanja_bebe.png
Prompt da imagem: Close de mulher, só as mãos e os antebraços, em luz dourada e rosa suave de fim de tarde, plano vertical: duas mãos grandes e bem desenhadas, de pele marrom-escura, com braceletes de prata nos punhos, e a manga leve de um vestido branco com um pano azul-claro, erguendo do pano claro na areia, com muito cuidado, um bebê enrolado em pano de algodão cru, de rostinho sereno e olhos entreabertos, que já apoia a cabecinha na palma de uma das mãos, de pele lisa e sem marcas; a areia dourada e a espuma desfocadas ao fundo, as gaivotas ao longe; só um canto do rosto de Iemanjá, desfocado e fora do centro, sorrindo com ternura (ou fora de quadro). Mãos e bebê entre y 600 e 1050; o bebê no centro-esquerda. Canto inferior direito: areia e mar desfocados e calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png (só mãos, braceletes e pano azul-claro); bebê → C_omolu_bebe.png. Sem retrato de mulher com criança no colo, sem aura, sem rosa branca, sem rito.
Câmera (código): empurra devagar sobre as mãos e o bebê: (0,4, 0,55, zoom 1,2) → (0,4, 0,5, zoom 1,5), ease in-out, 4,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o glow dourado do sol de fim de tarde sobre as mãos; a espuma desfocada em movimento; glints na prata; poeira dourada; pano em seno mínimo.
Som: um silêncio terno, a respiração do bebê, uma onda longe; um tilintar de prata; música acolhedora que sobe.
Continuidade: a Iemanjá do P5; o bebê dos P1 a P4; o abebé fica preso na faixa da cintura, fora do quadro; leva ao P7.
Corte: seco.
Regras: close nas mãos, não retrato de mãe com criança; sem rito; luminoso. Ok.

### P07, A casa de Iemanjá e o menino que cresce   [L09, L10] · ~49,0 a 60,6 s (estimado)
Intenção: O tempo do cuidado: dia após dia Iemanjá o cria; Omolu cresce forte e aprende a cuidar dos outros. Três cortes mostram o crescimento.
Narração: L09 "Iemanjá cuidou dele com paciência, dia após dia, e o criou como filho." L10 "Omolu cresceu forte e aprendeu com ela o valor de cuidar dos outros."
Imagem: NOVA B7_casa_iemanja_crianca.png
Prompt da imagem: Pátio de uma casa simples de barro claro e telhado de palha à beira da água, ao fim de tarde dourado e rosa, plano geral vertical: no centro-esquerda, um menino de uns 8 anos, esguio, pele marrom-escura lisa, túnica curta de algodão cru com faixa vermelha e pulseira fina de contas pretas, vermelhas e brancas, descalço, inclinado com cuidado sobre uma muda nova de planta (um broto de folhas largas) no chão de terra, derramando com uma cuia pequena um fio de água nas raízes, o rosto gentil e atento; atrás e ao lado dele, de pé, Iemanjá de corpo inteiro e três quartos, adê de prata com chorão fino e translúcido de contas azul-claro e cristal, vestido branco e pano azul-claro, braceletes de prata, o abebé preso na faixa da cintura, uma mão aberta e relaxada ao lado do corpo e o olhar de aprovação e ternura sobre o menino; na parede de barro da casa, ao fundo, três marcas verticais de altura riscadas em linha (só riscos de medir o crescimento, sem texto); uma pequena horta de folhas verdes e flores em volta, uma jarra de barro; o mar calmo e brilhante ao fundo. Menino entre y 700 e 1200, rosto entre y 700 e 900; Iemanjá entre y 450 e 1250, rosto entre y 450 e 750. Canto inferior direito: terra, horta e mar calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; menino → C_omolu_crianca.png; cenário ← `ep24/.../B2_iemanja_mar.png`. Sem criança no colo, sem rito, sem oferenda, sem altar, sem pele marcada, sem palha.
Câmera (código): empurra devagar e, ao longo dos 11,6 s, em três "cortes de crescimento" no cel do menino: (0,4, 0,6, zoom 1,1) → (0,45, 0,55, zoom 1,25), ease in-out; os cortes são fusões curtas de 0,3 s.
Cel: o menino (`C_omolu_crianca.png`) em três tamanhos sobre o mesmo cenário: escala 0,70 em L09, 0,85 e 1,00 em L10, com fusão curta entre eles, sem sair do lugar; o cel respira (1 px a 12 fps); alternativa sem cel: três variações da mesma imagem (menino pequeno, médio e crescido) em fusão.
Luz e efeitos: o fio de água brilhando; sweep dourado do fim de tarde; poeira; flores em seno leve; glints na prata; mudança de luz em três tempos (manhã, tarde, fim de tarde) por gradação de cor.
Som: ondas calmas, gaivotas, o fio de água na terra, passos miúdos e depois mais firmes; música calorosa e terna que cresce.
Continuidade: a Iemanjá do P5 e P6; o menino é o bebê crescido; leva ao P8, em que ele é adulto.
Corte: seco.
Regras: Iemanjá ao lado do menino, sem ele no colo; "cuidar dos outros" mostrado como cuidar da planta; sem rito; luminoso. Ok.

### P08, Duas mães e o mar   [L11, L12] · ~61,0 a 76,2 s (estimado)
Intenção: A assinatura de Origens: Omolu adulto, sozinho, de costas, olhando o mar e o horizonte, com a lembrança das duas mães (a que o gerou e a que o criou) como duas luzes suaves; a promessa da palha vem no fim.
Narração: L11 "Por isso dizem que ele tem duas mães: a que o gerou e a que o criou." L12 "Um dia, esse menino cobriria o corpo de palha. A saga conta por quê."
Imagem: NOVA B8_omolu_costas_mar.png
Prompt da imagem: Praia ao fim de tarde dourado e rosa, plano geral vertical, a mesma praia do começo: no centro-esquerda, de costas e em três quartos, de pé na areia firme junto à espuma, Omolu adulto, homem de ombros levemente caídos, num manto longo de algodão cru com capuz levantado, a cabeça baixa e depois erguida levemente para o mar, a faixa vermelha na cintura, os pés descalços na espuma, o corpo todo coberto, olhando o horizonte à frente; o mar azul-claro e prateado brilhando até uma linha de luz no horizonte; no céu, à esquerda, uma nuvem lilás-pérola muito suave e delicada, e à direita, sobre o mar, um brilho azul-claro e prata em ondas, as duas luzes iguais em tamanho e a mesma distância dele, sem figura e sem rosto, só cor; gaivotas cruzando; a luz dourada contorna os ombros dele. Omolu entre y 450 e 1250, cabeça entre y 450 e 700; horizonte em y 750. Canto inferior direito: espuma e areia calmas. [ESTILO]. Referências ligadas: Omolu → C_omolu_pano.png (de costas); cenário ← B1_praia_bebe_amanhecer.png. Sem rosto, sem palha ainda, sem feridas, sem rito, sem prece.
Câmera (código): sobe devagar pelo céu, passando pelas duas luzes: (0,4, 0,65, zoom 1,4) → (0,5, 0,35, zoom 1,0), ease in-out, 15,2 s; depois cartela.
Cel: nenhum.
Luz e efeitos: a nuvem lilás e o brilho azul-claro pulsam em glow suave, uma depois da outra, em L11; a espuma e as ondas em movimento; manto em seno leve; gaivotas cruzando em partículas; sweep dourado do entardecer; fade suave para dourado na cartela; em L12, uma leve brisa move o manto, sem revelar nada.
Som: ondas calmas, gaivotas se recolhendo, vento leve; duas notas de cor diferente (lilás grave e azul agudo) que se unem em um acorde em L11; uma nota longa e misteriosa em L12; silêncio na cartela.
Continuidade: a praia dos P1 a P6; Omolu adulto é o homem do manto cru do Ep. 38; fecha a série de Omolu; a luz do fim leva à cartela e abre a Parte 21 (Ep. 40).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; as duas luzes são só cor, nunca figuras nem rito; sem rosto; luminoso. Ok.

## 5. Notas para o Vinicius
1. Rosto do bebê e do menino: a iconografia de Omolu mantém o rosto do adulto sempre coberto pela palha; aqui bebê e criança têm o rosto visível e sereno (a palha só vem depois, L12). Se o Vinicius preferir manter o rosto oculto também na infância, o bebê vai de costas e o menino de capuz; é ajuste só nos prompts.
2. Iemanjá com o bebê: a ficha de Iemanjá proíbe a imagem de "criança no colo" (confunde com Nossa Senhora), mas a narração (L08) pede que ela o pegue no colo. Resolvi com um close só nas mãos (P6) e, depois, ela de pé ao lado do menino, nunca em retrato com criança. Revisar com atenção.
3. Nanã "deixou o filho na areia": mostrado com ternura, a mãe se afastando devagar e olhando para trás, o bebê protegido e a maré longe. A ficha de Nanã proíbe "carregando bebê"; ela nunca o pega no colo. O cuidado de Nanã é só presença.
4. A pausa longa de 1,4 s antes de L12 não está marcada no roteiro; usei a regra dos outros episódios. Ajustar com o `tempos.json`.

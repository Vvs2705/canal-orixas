# Decupagem anime80 · Ep. 55, Nações, Parte 4: Tempo, o senhor das árvores

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep55/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas pausas longas do roteiro, 0,8 s de silêncio no início); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Esta é a versão Angola de Iroko (Ep. 41): a árvore (a gameleira-branca), o tempo, as estações e o vento vêm do original; a diferença de nação aparece só onde o roteiro pede (Tempo/Quitembo como inquice sem corpo, Nzambi como luz, a lenda do dia curto, o vento "quitembu", a silhueta dourada do Iroko lembrando o Ep. 41). Tempo SEM corpo e SEM rosto (o roteiro tira o gênero e a forma humana): aparece só como vento, folhas e luz; a cor pública que as fontes registram é verde e branco (folhas verdes e fios de vento brancos, nunca pano). Nzambi SÓ LUZ (feixe dourado `#FFE6A3` e branco `#FFFFFF`, como o Olodumarê): nunca corpo, rosto nem mão. "Noite", "seca" e "tempestade" são sempre luminosas: céu pérola, dourado ou fim de tarde; o relâmpago é só luz dourada distante. Sem rito, sem oferenda, sem bandeira ou pano branco amarrado na árvore, sem festa, sem sincretismo católico, sem pessoas.

## 1. Ficha do episódio
- Série: Nações, Parte 4. Título: "Tempo, o senhor das árvores". Duração estimada: ~80,1 s de fala (inclui 0,8 s de silêncio inicial) + 7 s de cartela = ~87 s (alvo 1:10 a 1:30), estimada. 163 palavras contadas pela decupagem (o roteiro diz 159; a diferença é de contagem), 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas (1,4 s) nas trocas para P3, P5, P7 e antes da L13, como no roteiro.
- Continuidade: segue o Ep. 54 (Parte 3, Kaiala), cujo P8 mostra a árvore na costa (o gancho). É o contraponto do Ep. 41 (Origens: Iroko): reaproveita a folha `P_iroko.png` (silhueta dourada nos P2 e P7) e a imagem final do Ep. 41 (P8). É o último episódio da série Nações; a cartela final é a geral, "A SAGA CONTINUA".

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Gameleira-branca de Tempo (P1 pequena, P2, P3, P4, P5, P6, P7) | `episodios/ep41/anime80/arte/cenarios/P_iroko.png` como base, com os ajustes abaixo | referência prevista (nasce no Ep. 41); sem folha nova (ficha 4.37) |
| Iroko (P2 e P7, só silhueta dourada esmaecida; P8 imagem reaproveitada do Ep. 41) | `ep41/.../P_iroko.png` | referência prevista; usada como cel translúcido nos P2 e P7 |
| Tempo / Quitembo (P3, P6) | sem folha (ficha 4.37) | SEM corpo, sem rosto: redemoinho de folhas verdes `#4F7F3A` e fios de vento brancos `#FFFFFF`, nuvens correndo |
| Nzambi (P3, P4) | sem folha | SÓ LUZ: feixe suave dourado `#FFE6A3` e branco `#FFFFFF`, raios e partículas; nunca corpo, rosto, mão ou voz desenhada |
Savana, imbondeiros, céu, estações, chuva, relâmpago distante e o fundo são cenário, sem folha. Sem figurantes, sem Olodumarê, sem orixás.

**Gameleira-branca de Tempo (ajustes sobre `P_iroko.png`)**: mesma espécie e mesma escala da Iroko (tronco largo, raízes tabulares enormes, copa alta e densa), com tronco mais claro, quase branco-acinzentado `#CFC9B8` e sulcado, mais raízes aéreas pendentes caindo da copa e dos galhos até o chão, folhas largas verde `#4F7F3A` com luz dourada nas pontas e brilho branco do vento nas bordas. Sem pano, sem laço, sem bandeira branca no mastro, sem oferenda, sem rosto na casca.

## 3. Lista de imagens
Novas (6), em `episodios/ep55/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_savana_amanhecer.png | P01 |
| B2_gameleira_vento.png | P02 (e P04) |
| B3_turbilhao_feixe.png | P03 |
| B5_copa_estacoes.png | P05 |
| B6_ventania_espiral.png | P06 |
| B7_raizes_tronco.png | P07 |
Reaproveitadas (2):
- P04 = REUSO da própria `B2_gameleira_vento.png` (mesma imagem do P2, enquadramento mais fechado, com o feixe de Nzambi e o vento se acalmando em código).
- P08 = REUSO `/mnt/project-files/canal-orixas/episodios/ep41/anime80/arte/cenarios/B8_iroko_por_do_sol.png` (a árvore sozinha ao pôr do sol com a vila ao longe; as folhas que caem e brotam são feitas em código).
Referências de cenário ligadas: `ep41/.../P_iroko.png` (árvore) em P1, P2, P3, P5, P6, P7; `ep41/.../B4_raizes_casa.png` (raízes tabulares) no P7; `ep41/.../B5_estacoes_vila.png` (copa verde e dourada) no P5. Sem folhas novas para gerar.

## 4. Cartelas
- Abertura: "NAÇÕES · PARTE 4" (dourado, 50) + "TEMPO," / "O SENHOR" / "DAS ÁRVORES" (branco, 70), nos primeiros 4 s do P1 (entra no 0,8 s de silêncio).
- Legendas douradas de nome: "Tempo" e "Quitembo" em L03; "Iroko" em L04; "Nzambi" em L06; "Iroko" de novo em L12.
- Final: "A SAGA CONTINUA" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Um dia curto demais   [L01, L02] · ~0,8 a 10,7 s (estimado)
Intenção: Abrir com o tempo passando depressa sobre uma savana de árvores, e dizer de que nação vem a história.
Narração: L01 "Um dia, alguém reclamou que as horas eram poucas demais." L02 "Essa história é contada na nação Angola do candomblé, de origem banto."
Imagem: NOVA B1_savana_amanhecer.png
Prompt da imagem: Amanhecer sobre uma savana de árvores, plano geral largo vertical: terra ocre e capim dourado até o horizonte, imbondeiros (baobás) de troncos grossos e acácias de copa chata esparsos, e no centro-esquerda, de tamanho médio e já reconhecível, uma gameleira-branca de tronco claro e copa verde `#4F7F3A`; o sol grande e baixo na borda esquerda do horizonte (em y 800), céu em degradê de rosa, dourado e azul-claro com nuvens finas e longas, névoa de pérola rente ao chão e pássaros pequenos; sem gente, sem casa, sem animais grandes. Árvores entre y 450 e 900; horizonte em y 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: gameleira → P_iroko.png (tronco mais claro). Sem pessoas, sem rito, sem pano nas árvores, sem preto.
Câmera (código): fixa e aberta: (0,5, 0,55, zoom 1,0) sem movimento (o movimento é o sol); 9,9 s.
Cel: nenhum.
Luz e efeitos: título nos primeiros 4 s; time-lapse em código: o sol (`glow_at` dourado) corre em arco da esquerda para a direita e a luz muda (rosa, dourado, azul-claro, dourado de tarde) durante os 9,9 s; as sombras claras das árvores giram; nuvens passando em `particles`; pássaros.
Som: savana ao amanhecer acelerada: vento, pássaros e um tique-taque suave e grave de tempo se acelerando (sem voz); música de mistério e curiosidade.
Continuidade: abre o episódio; a gameleira do centro é a do P2; leva ao P2 (aproximação).
Corte: seco.
Regras: sem gente; luminoso. Ok.

### P02, Tempo, o inquice   [L03, L04] · ~11,1 a 24,0 s (estimado)
Intenção: Apresentar Tempo (Quitembo) como inquice, e lembrar o Iroko do Ep. 41 como outra voz da mesma árvore.
Narração: L03 "Lá, as divindades se chamam inquices, e este é Tempo, também chamado Quitembo." L04 "O canal já contou Iroko, a árvore do tempo, na versão iorubá. Esta é outra voz."
Imagem: NOVA B2_gameleira_vento.png
Prompt da imagem: A gameleira-branca imensa ao centro-esquerda de uma savana de árvores em luz dourada de manhã, plano vertical: tronco largo e claro, quase branco-acinzentado, sulcado, raízes tabulares enormes abrindo-se pelo chão e raízes aéreas pendentes caindo dos galhos, copa alta e densa de folhas largas verde `#4F7F3A` com luz dourada nas pontas; o vento passa pela copa: folhas inclinadas todas para o mesmo lado e fios finos de vento brancos e verde-claros riscando o ar em curvas; ao fundo à direita, bem esmaecida e translúcida, a silhueta de outra árvore enorme em dourado pálido, em transparência de 30% (a Iroko do Ep. 41), sem detalhe; céu azul-claro, dourado e rosa com nuvens longas. Árvore entre x 80 e 620, y 300 e 1350; silhueta dourada entre x 600 e 960, y 450 e 1000. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: árvore → P_iroko.png (ajustes: tronco mais claro, raízes aéreas, folhas verdes). Sem pano, sem laço, sem bandeira branca, sem oferenda, sem rosto na casca, sem pessoas, sem preto.
Câmera (código): órbita aproximada em pan e zoom, em volta da copa: (0,3, 0,6, zoom 1,1) → (0,55, 0,45, zoom 1,35), ease in-out, 13,0 s; sem tremida.
Cel: opcional, `P_iroko.png` em dourado a 25% de alfa, no fundo à direita, com fade-in em L04.
Luz e efeitos: legendas douradas "Tempo", "Quitembo" (L03) e "Iroko" (L04); folhas da copa em seno forte ao vento; `particles` de folhas verdes soltas e fios brancos de vento; glints dourados nas pontas; `sweep` de luz do sol.
Som: vento forte nas folhas, ranger suave de galhos, um acorde de maravilha; música de respeito.
Continuidade: a gameleira do P1, agora em primeiro plano; volta no P4 (mesma imagem); leva ao P3.
Corte: seco, depois da pausa longa de 1,4 s (antes do P3).
Regras: Iroko só em silhueta esmaecida; sem pano na árvore; luminoso. Ok.

### P03, O feixe de Nzambi   [L05, L06] · ~25,4 a 37,9 s (estimado)
Intenção: Tempo, inquieto, quer fazer mil coisas num dia; o vento vira turbilhão e uma luz suave desce do alto: Nzambi, o criador, só luz.
Narração: L05 "Numa história contada, Tempo era inquieto e queria fazer mil coisas num só dia." L06 "Ele procurou Nzambi, o criador, e se queixou de que o dia era curto."
Imagem: NOVA B3_turbilhao_feixe.png
Prompt da imagem: Céu aberto de manhã dourada sobre a savana, plano vertical alto: no alto-esquerda, um turbilhão de folhas verdes `#4F7F3A` e nuvens brancas e pérola girando em espiral, com fios de vento brancos em volta, vivo e apressado; do alto-centro, saindo de uma abertura de luz entre as nuvens, desce um feixe largo e suave de luz dourada e branca, com raios finos e partículas brilhando, em linha reta até a copa da gameleira-branca, que está embaixo no centro-esquerda (tronco claro, copa verde, raízes aéreas); o feixe é só luz, sem forma, sem corpo, sem rosto, sem mãos; o turbilhão de folhas se curva em direção ao feixe, como quem fala com ele; savana ocre e imbondeiros ao longe. Turbilhão entre y 250 e 700 (x 80 a 500); feixe entre y 250 e 1050; árvore entre y 900 e 1350 (x 100 a 550). Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: árvore → P_iroko.png (ajustada); cenário ← B2_gameleira_vento.png. Nzambi só luz (sem forma humana), Tempo só vento e folhas (sem forma humana), sem pessoas, sem raio, sem preto.
Câmera (código): sobe pelo feixe, da árvore ao céu: (0,38, 0,82, zoom 1,1) → (0,45, 0,3, zoom 1,35), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Nzambi" em L06; o turbilhão gira em código (rotação lenta de 60°) e cada folha cai em `particles`; em L06 o feixe acende em `rays_layer` dourado e branco, e `glow_at` na copa; poeira de luz subindo pelo feixe.
Som: um turbilhão de folhas e vento rápido que, ao entrar o feixe, se acalma num acorde longo e quente; música de maravilha e escuta.
Continuidade: a gameleira do P2; o feixe leva ao P4 (a luz envolve a árvore).
Corte: seco.
Regras: Nzambi só luz; Tempo sem corpo; luminoso. Ok.

### P04, A luz envolve a árvore   [L07, L08] · ~38,3 a 47,8 s (estimado)
Intenção: Nzambi reconhece que fez Tempo apressado e lhe dá o comando do tempo, das estações e dos movimentos da natureza: o vento se acalma e a árvore é banhada de luz.
Narração: L07 "Nzambi reconheceu que o tinha feito apressado." L08 "Então lhe deu o comando do tempo, das estações e dos movimentos da natureza."
Imagem: REUSO da própria B2_gameleira_vento.png (mesma imagem do P2)
Prompt da imagem: (reuso, não gerar de novo; mesma imagem do P2, enquadrada em plano médio, mais fechada na copa e no tronco).
Câmera (código): plano médio, aproxima devagar: (0,3, 0,5, zoom 1,4) → (0,35, 0,42, zoom 1,2), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: um feixe de luz dourada e branca (`rays_layer`) entra do alto e envolve a copa em `glow_at`; as folhas e os fios de vento da imagem desaceleram (a amplitude do seno cai de 100% para 25%); `particles` de luz descendo devagar; em L08 três brilhos pequenos (tempo, estações, natureza) sobem pelo feixe e se espalham em volta da copa.
Som: o vento cai num sopro baixo e quente; um acorde longo e acolhedor; música de reconciliação.
Continuidade: a imagem e o feixe do P3; leva ao P5 (as estações).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: Nzambi só luz; sem pano na árvore; luminoso. Ok.

### P05, Calor, frio, seca e tempestade   [L09] · ~49,2 a 55,3 s (estimado)
Intenção: As estações passam sobre a copa: calor, secura, chuva forte, frio e um relâmpago distante, tudo luminoso.
Narração: L09 "Por isso Tempo rege o calor e o frio, a seca e a tempestade."
Imagem: NOVA B5_copa_estacoes.png
Prompt da imagem: Vista de baixo e de lado da copa imensa da gameleira-branca, plano vertical: a copa ocupa o centro-esquerda e está dividida pelo clima em dois lados, como dois momentos do ano no mesmo quadro: à esquerda, calor e seca, sol alto e dourado forte, folhas amareladas e ocres caindo, capim seco cor de mel; à direita, chuva e frio, nuvens de chuva pérola e lilás com chuva forte e brilhante em fios, folhas verde-azuladas com luz fria de pérola, um relâmpago dourado distante e pequeno entre as nuvens (só luz); no alto, o céu em transição entre o dourado e o lilás-pérola; raízes e tronco claros embaixo. Copa entre y 300 e 1000 (x 80 a 700). Canto inferior direito: capim e chão calmos, sem chuva forte. [ESTILO]. Referências ligadas: árvore → P_iroko.png (ajustada); copa verde e dourada ← ep41 B5_estacoes_vila.png (só a copa, sem a vila). Sem pessoas, sem vila, sem preto, sem relâmpago perto de ninguém.
Câmera (código): acompanha a copa, da esquerda para a direita: (0,3, 0,5, zoom 1,2) → (0,6, 0,48, zoom 1,3), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: as estações em código: filtro quente e forte (calor), ocre dessaturado (seca), chuva em `particles` e filtro azul-pérola (chuva e frio) e um flash dourado curto do relâmpago distante (sem estroboscopia); folhas secas caindo; copa em seno.
Som: calor com cigarras longe, silêncio seco, depois chuva forte e um trovão distante e baixo; música em movimento.
Continuidade: a copa do P2; leva ao P6 (o vento).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: relâmpago só como luz dourada distante; sem gente; luminoso. Ok.

### P06, Quitembu, a ventania   [L10] · ~55,6 a 60,8 s (estimado)
Intenção: O nome lembra o vento: uma rajada dobra as folhas e as leva em espiral.
Narração: L10 "O nome dele lembra o vento: em quimbundo, quitembu quer dizer ventania."
Imagem: NOVA B6_ventania_espiral.png
Prompt da imagem: Uma rajada de vento forte e bonita sobre uma savana de árvores em luz dourada de fim de manhã, plano vertical: a copa da gameleira-branca (tronco claro, folhas verde `#4F7F3A`) toda dobrada para a direita pelo vento, e do alto dela sobe e gira em espiral uma grande fita de folhas verdes e fios de vento brancos e verde-claros, cruzando o quadro em curva larga do centro-esquerda até o alto-direita; o capim se curva em ondas; nuvens longas e finas em dourado e pérola; poeira dourada no ar; luz nítida. Espiral entre x 150 e 900, y 300 e 1000. Canto inferior direito: capim e chão calmos. [ESTILO]. Referências ligadas: árvore → P_iroko.png (ajustada). Tempo só como vento (sem forma humana), sem pessoas, sem tempestade escura, sem preto.
Câmera (código): segue a espiral para cima e para a direita: (0,3, 0,6, zoom 1,2) → (0,65, 0,38, zoom 1,35), ease in-out, 5,2 s; tremida leve (amplitude 4 px) enquanto a rajada passa.
Cel: nenhum.
Luz e efeitos: `particles` de folhas em espiral e fios brancos de vento; o capim em seno rápido; glints dourados; `sweep` de luz.
Som: uma rajada larga e assobiada de vento, folhas em turbilhão; música de força e movimento.
Continuidade: a árvore do P5, agora de lado; leva ao P7.
Corte: seco, depois da pausa longa de 1,4 s (antes do P7).
Regras: Tempo só vento; luminoso. Ok.

### P07, As raízes fundas   [L11, L12] · ~62,2 a 73,5 s (estimado)
Intenção: A gameleira-branca de Tempo no Brasil, de raízes fundas; muitas casas o aproximam de Iroko, mas cada casa tem a sua leitura.
Narração: L11 "No Brasil, a árvore de Tempo é a gameleira-branca, de raízes fundas." L12 "Muitas casas o aproximam de Iroko, mas cada casa tem a sua leitura."
Imagem: NOVA B7_raizes_tronco.png
Prompt da imagem: Close em câmera baixa, rente ao chão, plano vertical, em luz dourada de manhã: o tronco largo e claro da gameleira-branca, quase branco-acinzentado e sulcado, subindo até sumir nas folhas verdes `#4F7F3A`; raízes tabulares enormes abrindo-se como paredes curvas de madeira clara pelo chão, e raízes aéreas pendentes caindo do alto até entrar fundo na terra ocre, mostrando raízes que se enterram; musgo verde macio, pequenas flores brancas e amarelas, feixes de luz dourada entrando entre as raízes; ao fundo à direita, deixar um espaço limpo e luminoso de céu e folhas desfocadas para a silhueta dourada em código. Tronco entre x 100 e 600; raízes entre y 700 e 1350; espaço limpo entre x 600 e 920, y 450 e 1000. Canto inferior direito: musgo e chão calmos. [ESTILO]. Referências ligadas: árvore → P_iroko.png (ajustada); raízes ← ep41 B4_raizes_casa.png (só as raízes, sem a casinha). Sem pano, sem laço, sem oferenda, sem rosto na casca, sem pessoas, sem preto.
Câmera (código): lenta, sobe pelo tronco: (0,35, 0,75, zoom 1,15) → (0,4, 0,45, zoom 1,35), ease in-out, 11,2 s; sem tremida.
Cel: `P_iroko.png` em dourado a 35% de alfa, no espaço limpo à direita (pé em (780, 1000), altura ~600 px, fora do canto da Libras), que entra por fade em L12 se sobrepõe levemente ao tronco, e se afasta para a direita até sumir.
Luz e efeitos: legenda dourada "Iroko" em L12; poeira dourada nos feixes; folhas em seno leve; glints no musgo; `sweep` de luz.
Som: um grave de terra funda, vento suave nas folhas, um tom longo e quente; música de respeito.
Continuidade: o tronco e as raízes da gameleira do P2; a silhueta é a mesma folha do P2; leva ao P8.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem pano; Iroko só silhueta; luminoso. Ok.

### P08, As folhas caem e brotam   [L13] · ~74,9 a 80,1 s (estimado) + cartela
Intenção: Fechar a série com a calma do tempo: as folhas caem e brotam, o vento passa, o pôr do sol dourado, e a saga continua.
Narração: L13 "As folhas caem e brotam, o vento passa, e a saga continua."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep41/anime80/arte/cenarios/B8_iroko_por_do_sol.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: pôr do sol dourado e rosa sobre uma planície ampla, a árvore enorme sozinha no centro-esquerda com a copa redonda recortada em contraluz dourado, a vila minúscula ao longe, céu rosa, dourado, lilás e azul-claro, sol baixo na linha do horizonte em y 1000, sem gente em primeiro plano).
Câmera (código): recua e sobe até o céu: (0,4, 0,7, zoom 1,3) → (0,5, 0,4, zoom 1,0), ease in-out, 5,2 s; depois cartela.
Cel: nenhum.
Luz e efeitos: em código, folhas douradas caindo e brotos verdes nascendo na copa (`particles` descendo e pontos de luz verde acendendo); fios de vento brancos passando; `sweep` dourado do pôr do sol; fade suave para dourado na cartela.
Som: vento suave nas folhas, um grilo ao longe e um sino distante; uma nota longa e calma; silêncio na cartela.
Continuidade: a imagem do Ep. 41 (o mesmo pôr do sol da Iroko) fecha a série; leva à cartela final "A SAGA CONTINUA".
Corte: fade para a cartela final.
Regras: sem gente, sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Cor de Tempo: o roteiro registra "verde e branco" e diz que são propostas; usei verde nas folhas e branco nos fios de vento e no tronco claro, nunca em pano (o pano branco amarrado e a bandeira no mastro são rito e ficaram de fora, como o roteiro avisa).
2. Se o dono cortar L05 a L08 (a lenda de fonte única, ver riscos do roteiro), os P3 e P4 caem e sobram 6 planos; a imagem B3 não será gerada.
3. A gameleira-branca é, no Brasil, a mesma árvore da Iroko; por isso o P8 reaproveita a imagem final do Ep. 41 (o roteiro quer o paralelo) e os P2 e P7 só ajustam o tronco mais claro e as raízes aéreas.

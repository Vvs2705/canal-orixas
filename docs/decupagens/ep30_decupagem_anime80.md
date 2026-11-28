# Decupagem anime80 · Ep. 30, A Criação, Parte 16: Oxumaré, o arco-íris

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep30/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de água, luz e cor, sem violência e sem rito: a "terra seca" é só ocre, rosa e dourada sob céu pálido, sem escuridão; Olodumarê é só um feixe de luz dourada e branca, sem forma, sem rosto e sem mão; Oxumaré aparece só como serpente grande, nobre e calma, de olhar tranquilo, sem presas à mostra, sem língua bifurcada à vista e sem nenhum jeito de "serpente do mal" ou do Éden (nada de árvore com fruto, nada de bote, nada de ameaça); a chuva é chuva mansa de luz; o arco-íris é um arco suave, translúcido e curvo de sete cores em névoa, nunca faixas retas e chapadas que lembrem uma bandeira. A "sombra enorme de asas" do roteiro vira, no P8, uma silhueta dourada de asas em contraluz que deixa a luz do reino pálida e perolada, sem escurecer.

## 1. Ficha do episódio
- Série: A Criação, Parte 16. Título: "Oxumaré, o arco-íris". Duração estimada: ~77,4 s de fala + 7 s de cartela = ~84,4 s (alvo 1:10 a 1:30). 162 palavras, 13 falas.
- 8 planos (o P1 do roteiro, com 3 falas e ~21 s, foi dividido em dois: P1 com L01 e L02, e P2 com L03, para a imagem acompanhar a história; os outros seguem o roteiro).
- Continuidade: segue o Ep. 28 (Parte 15, Oxum e a reunião dos orixás), cujo P7 termina com um traço de cor no céu e a pergunta "um caminho de volta ao céu" (este episódio responde); o Ep. 29 (Origens: Logunedé) terminou com a mesma pergunta. Retoma a "terra seca" do Ep. 24 P1. Obatalá não aparece. Olodumarê só luz. Abre a Parte 17 (Ep. 32, Oxóssi e o pássaro gigante): o gancho (L13) e a cartela falam disso, e a silhueta de asas do P8 prepara o pássaro gigante. Oxumaré não é a "pessoa alta e serena" da ficha 21 de `PERSONAGENS.md`: aqui só a serpente (o roteiro pede só ela).

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxumaré, forma de serpente (P4, P5, P6, P7) | `episodios/ep30/anime80/arte/cenarios/C_oxumare.png` | CRIAR FOLHA (ficha 4.20 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` seções 21 e 22 e `REFERENCIAS_VISUAIS.md` "Oxumaré"): serpente grande, nobre e esguia, de corpo longo e liso em faixas largas e suaves de verde `#2E8B57` e amarelo `#F2C230`, com reflexos de arco-íris que correm pelas escamas (luz, não cor chapada); cabeça elegante, olho grande, calmo e luminoso, boca fechada, sem presas à mostra, sem língua bifurcada; sem asas, sem chifre, sem coroa; nas cenas, o tamanho vai de serpente de rio a serpente do céu. Fundo cinza liso, em curvas abertas, de frente a três quartos. NUNCA: olhar de ameaça, bote, presas, língua bifurcada, árvore ou fruto, serpente de outra cor. No P7 a cabeça fica junto da cauda, sem morder |
| Olodumarê (P3) | sem folha | Só luz: feixe de luz dourada `#FFE6A3` e branca `#FFFFFF` descendo do céu, raios e partículas (feito em código, sobre a imagem reaproveitada). Nunca corpo, rosto, mão ou voz desenhada |
Terra recém-criada, rios, mar, nuvens, chuva, arco-íris, globo da terra e reino distante são cenário, sem folha. Sem Obatalá, Oxum, Oxóssi ou povo com rosto.

## 3. Lista de imagens
Novas (7), em `episodios/ep30/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_rios_ao_mar.png | P1 |
| B2_foz_ceu_vazio.png | P2 |
| B3_oxumare_emerge.png | P4 |
| B4_serpente_sobe.png | P5 |
| B5_arco_iris_chuva.png | P6 |
| B6_serpente_globo.png | P7 |
| B7_reino_asas.png | P8 |
Reaproveitada (1): P3 = `/mnt/project-files/canal-orixas/episodios/ep24/anime80/arte/cenarios/B1_terra_seca_alto.png` (a terra seca ocre, rosa e dourada vista do alto, com a faixa fina de mar à esquerda; o Ep. 24 gera primeiro; câmera em sentido contrário ao do Ep. 24, e o feixe de luz de Olodumarê é feito em código).
Referências de cenário ligadas: `ep24/.../B6_rios_vida.png` e `ep25/.../B5_rio_nasce.png` (os rios azul-claros e prata) em P1 e P2; `ep28/.../B7_rio_cheio_ceu.png` (o rio cheio e as nuvens luminosas) em P4, P5 e P6. Folhas a gerar antes das cenas: `C_oxumare.png`.

## 4. Cartelas
- Abertura: "PARTE 16" (dourado, 50) + "OXUMARÉ," / "O ARCO-ÍRIS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Olodumarê" em L05, "Oxumaré" em L06.
- Final: "NA PARTE 17" / "OXÓSSI E O PÁSSARO GIGANTE" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, De onde a água volta?   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: abrir com a pergunta, em uma terra nova e bonita, de rios correndo e céu limpo e vazio.
Narração: L01 "Como é que a água da terra volta para o céu?" L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_rios_ao_mar.png
Prompt da imagem: Terra recém-criada vista do alto e um pouco inclinada, ao amanhecer dourado, plano geral vertical: colinas verdes e douradas e campos de capim claro, com três rios de água azul-clara e prata descendo em curvas largas e brilhantes em direção ao mar, que ocupa o fundo da imagem num azul-petróleo claro e luminoso, com espuma branca na costa; o céu é limpo, enorme e quase vazio, de azul pálido a rosa e dourado, sem nenhuma nuvem, só uma luz dourada suave no horizonte. Sem pessoas, sem casas. Rios entre y 500 e 1500; mar entre y 350 e 650. Canto inferior direito: capim e rio calmos. [ESTILO]. Sem personagens. Sem escuridão. Referências de cenário ligadas: ep24/.../B6_rios_vida.png e ep25/.../B5_rio_nasce.png.
Câmera (código): segue a água do alto até a foz: (0,45, 0,85, zoom 1,25) → (0,55, 0,32, zoom 1,0), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; brilho de prata correndo pelos rios (sweep seguindo as curvas); glints no mar; partículas azul-claras e prateadas deslizando pela água; capim em seno leve; o céu vazio com um glow dourado que pulsa de leve no horizonte.
Som: água correndo, mar ao longe, um silêncio de céu sem vento; sino quando o título entra; nota de pergunta, que fica no ar.
Continuidade: é a terra do Ep. 24 P6, agora vista do alto; a água que corre para o mar leva ao P2.
Corte: seco (virada de cenário depois da pausa longa).
Regras: sem pessoas; luminoso. Ok.

### P02, A água que só vai embora   [L03] · ~13,8 a 21,2 s (estimado)
Intenção: dar o problema com uma imagem: a água entra no mar e nada sobe de volta.
Narração: L03 "Numa das versões, a água corria da terra para o mar e não voltava para o céu."
Imagem: NOVA B2_foz_ceu_vazio.png
Prompt da imagem: A foz de um rio azul-claro e prata entrando num mar azul-petróleo claro, câmera baixa rente à água, plano geral vertical, ao amanhecer dourado: no primeiro plano, a água do rio chegando à praia de areia clara e se misturando ao mar em espuma branca e brilhante, com pedras lisas e capim nas margens; o mar se estende até um horizonte baixo, em y 1000, e acima dele um enorme céu limpo e vazio, de azul pálido a rosa e dourado, sem nenhuma nuvem, só um brilho branco e dourado no horizonte; nada sobe da água. Sem pessoas, sem barcos. Foz entre y 1000 e 1500; céu entre y 200 e 1000. Canto inferior direito: areia e ondas calmas. [ESTILO]. Sem personagens. Sem escuridão. Referência de cenário ligada: ep24/.../B2_iemanja_mar.png (o mesmo mar).
Câmera (código): da água do rio sobe até o céu vazio: (0,5, 0,82, zoom 1,2) → (0,5, 0,3, zoom 1,05), ease in-out, 7,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: ondas e espuma em movimento; brilho de prata correndo para o mar; um grupo de gotas de luz tentando subir e caindo de volta, uma vez, em L03 (partículas que sobem 40 px e voltam); glow dourado no horizonte; capim em seno leve.
Som: o rio chegando ao mar, ondas calmas, gaivotas longe; um silêncio de céu; uma nota que cai e não se resolve.
Continuidade: a foz do P1; o céu vazio liga com a terra seca do P3.
Corte: seco.
Regras: só natureza; luminoso. Ok.

### P03, A luz escolheu alguém   [L04, L05] · ~21,6 a 29,8 s (estimado)
Intenção: o problema cresce (a terra pode secar de novo) e uma luz do alto aponta um escolhido.
Narração: L04 "Sem chuva nova, o mundo ia secar outra vez." L05 "A luz de Olodumarê escolheu alguém para essa tarefa."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep24/anime80/arte/cenarios/B1_terra_seca_alto.png` (a planície ocre, rosa e dourada de leitos secos, vista do alto, com a faixa fina de mar à esquerda; o Ep. 24 gera primeiro)
Câmera (código): sobe pelo feixe, em sentido contrário ao do Ep. 24: em L04 começa no chão seco: (0,45, 0,75, zoom 1,4); em L05 sobe seguindo o feixe até o céu: → (0,5, 0,2, zoom 1,0), ease in-out, 8,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Olodumarê" em L05; em L04, poeira dourada soprando e ondas de calor leves; em L05, um feixe de luz dourada `#FFE6A3` e branca em código (rays_layer + glow_at, uma coluna estreita descendo do céu até a faixa de mar do horizonte, à esquerda, e depois um pulso de brilho que "aponta"), sem forma e sem rosto, com partículas de luz subindo; sweep dourado.
Som: vento seco e baixo em L04; em L05, um zumbido grave e quente que cresce com o feixe (sem voz); um pulso suave; nota de escolha, aberta e firme.
Continuidade: é a mesma terra seca do Ep. 24 P1 (o tempo anterior à vida), agora retomada como ameaça; o feixe toca o horizonte, onde o P4 mostra Oxumaré saindo do rio.
Corte: seco.
Regras: Olodumarê só luz, sem forma; luminoso. Ok.

### P04, A serpente que se veste de cores   [L06, L07] · ~30,1 a 41,8 s (estimado)
Intenção: o momento-chave de apresentação: Oxumaré sai do rio, grande, calmo e colorido, e olha para o céu.
Narração: L06 "Escolheu Oxumaré, o orixá que se move como serpente e se veste de cores." L07 "Ele ia da terra ao céu, levando a água para o alto."
Imagem: NOVA B3_oxumare_emerge.png
Prompt da imagem: Câmera baixa, muito baixa, quase na altura da água, olhando para cima (contra-plongée), ao amanhecer dourado, plano geral vertical: do centro-esquerda de um rio azul-claro e prata, que corre em curva até o fundo entre margens de capim e pedras claras, emerge uma serpente enorme e nobre, de corpo longo e liso em faixas largas de verde #2E8B57 e amarelo #F2C230 com reflexos de arco-íris correndo pelas escamas, que sobe em uma curva alta e elegante e levanta a cabeça rumo ao céu; a cabeça é calma e bela, o olho grande e tranquilo e a boca fechada, sem presas, sem língua à mostra; a água escorre do corpo dela em gotas e fios de prata, e um fio de água do rio sobe junto com ela; atrás, um céu aberto de azul pálido, rosa e dourado, com um feixe de luz dourada e pálida chegando do alto. Cabeça entre y 350 e 650; curva do corpo entre y 600 e 1250 e x abaixo de 650; água entre y 1100 e 1500. Canto inferior direito: água calma. [ESTILO]. Referências ligadas: serpente → C_oxumare.png. Sem ameaça, sem bote, sem presas, sem árvore ou fruto, sem escuridão.
Câmera (código): contra-plongée sobe junto com a cabeça: em L06 começa na água e no corpo: (0,4, 0,75, zoom 1,2); em L07 sobe até a cabeça e o céu: → (0,45, 0,3, zoom 1,3), ease in-out, 11,7 s; sem tremida.
Cel: opcional, a cabeça da serpente (cel só da cabeça e do pescoço, a 12 fps) subindo devagar em curva, para dar vida; ou balanço lento do corpo por deformação em seno de 3 px.
Luz e efeitos: legenda dourada "Oxumaré" em L06; reflexos de arco-íris correndo pelas escamas em faixas de brilho (sweep de cor suave, só reflexo); gotas de água em arco, glints de prata, névoa dourada leve em volta; o fio de água subindo com ela em partículas azul-claras e prateadas; glow dourado no céu.
Som: água caindo do corpo, um som longo e deslizante (a serpente se movendo, sem sibilo e sem rugido), um acorde de cordas e sinos que sobe; nota calma e grandiosa.
Continuidade: o feixe do P3 aponta para este rio; o fio de água que sobe com ela leva ao P5.
Corte: seco.
Regras: serpente calma e nobre, sem presas, sem ameaça; luminoso. Ok.

### P05, A subida em espiral   [L08, L09] · ~42,1 a 52,0 s (estimado)
Intenção: mostrar a viagem da água: sobe com a serpente, vira nuvem e vira chuva.
Narração: L08 "Subia em curvas largas, e a água subia com ele." L09 "Lá em cima, a água virava nuvem, e a nuvem virava chuva."
Imagem: NOVA B4_serpente_sobe.png
Prompt da imagem: Uma composição vertical alta, da terra ao céu, ao fim de tarde dourado e rosa: embaixo, o rio azul-claro e prata e a terra verde e dourada; dele sobe, em grandes espirais largas e suaves, a serpente de corpo verde #2E8B57 e amarelo #F2C230, com reflexos de arco-íris nas escamas, calma e luminosa, subindo pelo ar em direção ao alto, e junto ao corpo dela sobe um fio de água azul-clara e prateada que a acompanha em espiral, brilhando; no alto, a cabeça da serpente chega a um mar de nuvens brancas, cheias de luz pérola e dourada, onde o fio de água se abre e vira uma grande nuvem fofa e luminosa, e dela cai, fina e mansa, uma chuva de gotas douradas e prateadas; sol baixo e dourado em um lado; céu azul-claro, rosa e dourado. Rio entre y 1100 e 1500; espirais entre y 500 e 1200; nuvem entre y 250 e 600. Canto inferior direito: terra e rio calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; cenário ← ep28/.../B7_rio_cheio_ceu.png. Sem presas, sem ameaça, sem raio, sem tempestade, sem escuridão.
Câmera (código): acompanha a subida: em L08 (0,45, 0,85, zoom 1,25) → (0,5, 0,55, zoom 1,2); em L09 chega às nuvens: → (0,5, 0,25, zoom 1,25), ease in-out, 9,9 s; sem tremida.
Cel: opcional, a cabeça da serpente e um trecho do corpo subindo devagar (cel a 12 fps) entre y 900 e 400 durante L08 e L09.
Luz e efeitos: o fio de água sobe em código (partículas azul-claras e prateadas em espiral em volta do corpo); em L09, as partículas se juntam em nuvem (glow branco-pérola crescendo) e começa a chuva de luz (partículas douradas e prateadas caindo em diagonal leve); brilho de arco-íris nas escamas; nuvens em seno leve; sweep dourado.
Som: um som longo e ascendente de cordas, o fio de água subindo (um tilintar de gotas); em L09 um "fff" macio que vira o som de chuva mansa; música que cresce e se enche de cor.
Continuidade: o mesmo rio e a mesma serpente do P4; as nuvens e a chuva do alto levam ao P6.
Corte: seco.
Regras: chuva mansa e dourada; serpente sem ameaça; luminoso. Ok.

### P06, O arco-íris   [L10] · ~52,4 a 57,6 s (estimado)
Intenção: o momento mais bonito: acaba a chuva, e ele se mostra no céu em todas as cores.
Narração: L10 "Quando a chuva acabava, ele se mostrava no céu em muitas cores."
Imagem: NOVA B5_arco_iris_chuva.png
Prompt da imagem: Um grande vale verde e dourado depois da chuva, plano geral vertical aberto, luz de fim de tarde com o sol baixo atrás; a chuva fina de luz ainda cai ao fundo à esquerda; do horizonte à esquerda até as nuvens de pérola e ouro à direita, no alto, desenha-se um enorme arco-íris suave, translúcido e curvo, de sete cores em névoa de luz (vermelho por fora e violeta por dentro, em ordem natural, com bordas macias e brilho, nada de faixas retas, nada de bandeira), e em cima do arco, bem pequena e entrelaçada nas cores, a serpente de verde e amarelo, com reflexos de arco-íris, deitada ao longo do arco com a cabeça erguida e calma; embaixo, o rio azul-claro e prata e os campos molhados brilhando, com gotas nas folhas. Arco entre y 250 e 1000; rio entre y 1000 e 1450. Canto inferior direito: campo e rio calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png (pequena, estilizada no arco). Sem presas, sem ameaça, sem tempestade, sem raio, sem escuridão, sem faixas retas de bandeira.
Câmera (código): panorâmica lenta da esquerda para a direita, acompanhando o arco: (0,25, 0,45, zoom 1,2) → (0,7, 0,4, zoom 1,2), ease in-out, 5,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o arco-íris aparece em código, em "revelação" suave da esquerda para a direita (máscara em 3 s) com glow e névoa; reflexos de cor correndo pela serpente; gotas dourando; partículas de brilho subindo; capim e folhas em seno leve; sweep de luz do sol baixo.
Som: gotas restantes de chuva, pássaros voltando um a um, um acorde luminoso e aberto, com sinos; um respiro de silêncio antes do arco aparecer.
Continuidade: a chuva do P5 caindo sobre o vale; o rio que sobe no P4 e o vale do P1; o arco leva ao P7, em que ele sustenta o mundo.
Corte: seco.
Regras: arco suave e translúcido, nunca bandeira; serpente calma; luminoso. Ok.

### P07, A que sustenta o mundo   [L11, L12] · ~57,9 a 69,2 s (estimado)
Intenção: a imagem-símbolo do episódio: a serpente enrolada em volta da terra, e o arco-íris como ponte.
Narração: L11 "Dizem que, enrolado como serpente, ele também sustenta o mundo." L12 "Por isso o arco-íris é visto como a ponte entre a terra e o céu."
Imagem: NOVA B6_serpente_globo.png
Prompt da imagem: Um céu dourado e pérola, suave e aberto, com pequenas estrelas de luz, plano médio-geral vertical: no centro, flutuando, um pequeno globo luminoso da terra, azul-petróleo claro de mar e verde e dourado de colinas, rios e mata, com nuvens finas em volta; em torno do globo, a serpente enorme e calma de verde #2E8B57 e amarelo #F2C230, com reflexos de arco-íris, enrolada em um grande círculo que o envolve e sustenta com cuidado, o corpo em uma curva larga e elegante, a cabeça repousando junto da própria cauda, a boca fechada (sem morder), o olhar tranquilo e luminoso, sem presas; do alto do globo sai e sobe para o céu um arco-íris suave, translúcido e curvo de sete cores em névoa, como uma ponte entre o globo e o alto; luz branco-dourada vinda de cima. Globo entre y 600 e 1150; serpente entre y 450 e 1300, x abaixo de 650; arco entre y 200 e 650. Canto inferior direito: céu e nuvens calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png. Sem presas, sem ameaça, sem escuridão, sem faixas retas de bandeira, sem figura humana.
Câmera (código): orbita devagar em volta do globo (pan lateral em arco com zoom): em L11 (0,35, 0,6, zoom 1,3) → (0,6, 0,58, zoom 1,25); em L12 sobe pelo arco-íris e abre: → (0,5, 0,35, zoom 1,0), ease in-out, 11,2 s; sem tremida.
Cel: opcional, a cauda da serpente (cel só do trecho final) deslizando devagar pelo círculo, a 12 fps.
Luz e efeitos: o globo gira devagar em código (rotação da textura); reflexos de arco-íris correndo pelas escamas; o arco-íris sobe e se acende de baixo para o alto em L12 (máscara de revelação em 3 s); partículas douradas e brancas flutuando; nuvens finas em paralaxe; glow quente no globo.
Som: um som grave e quente, longo e firme (a terra sustentada), com cordas e sinos; um arpejo suave que sobe quando o arco-íris acende; música grandiosa e calma.
Continuidade: a serpente e o arco-íris do P6, agora no sentido de "sustentar"; o céu dourado liga com o Orum dos episódios anteriores; leva ao reino distante do P8.
Corte: seco (a pausa longa vem antes de L13).
Regras: serpente sem presas e sem morder a própria cauda; só luz e símbolo; luminoso. Ok.

### P08, As asas sobre o reino   [L13] · ~70,9 a 77,4 s (estimado)
Intenção: o gancho: uma silhueta enorme de asas passa sobre uma festa distante.
Narração: L13 "Mas, em outro canto do mundo, um pássaro enorme escurecia a festa de um rei."
Imagem: NOVA B7_reino_asas.png
Prompt da imagem: Horizonte dourado de um reino distante ao fim da tarde, plano geral vertical aberto: uma cidade de casas de barro claro e telhados de palha em colinas, com um palácio de telhado alto e pátios cheios de panos coloridos, fitas e tendas de uma festa, com muitas pessoas bem pequenas (algodão cru, ocre e índigo desbotado) dançando ao longe sem rosto detalhado; no céu alto e dourado, passando diante do sol baixo, uma enorme silhueta de um pássaro de asas abertas, em contraluz dourado, só a forma das asas e do corpo sem detalhe, com a envergadura cobrindo grande parte do céu; a luz do reino fica pálida e perolada sob as asas (esfria sem escurecer, sem sombra preta); ao fundo, colinas e um rio claro. Pássaro entre y 250 e 700; reino entre y 750 e 1250. Canto inferior direito: terra e capim calmos. [ESTILO]. Referências ligadas: nenhuma folha (o pássaro gigante é só silhueta). Sem violência, sem rei em close, sem rito, sem escuridão, sem sangue.
Câmera (código): empurra devagar para a silhueta: (0,5, 0,55, zoom 1,0) → (0,5, 0,35, zoom 1,35), ease in-out, 6,5 s; depois cartela.
Cel: opcional, a silhueta do pássaro (cel de contorno em contraluz) abrindo e fechando as asas bem devagar a 12 fps, cobrindo o reino de luz perolada.
Luz e efeitos: glow dourado no sol baixo; a luz do reino esfria devagar para pérola em 3 s (overlay claro e frio, nunca preto); poeira dourada e fitas em seno leve; glints nos panos; fade suave para dourado na cartela.
Som: festa e tambores ao longe, que vão baixando; uma batida grave e lenta de asas (o vento, sem rugido); nota de mistério e de pergunta; silêncio na cartela.
Continuidade: abre a Parte 17 (Ep. 32, Oxóssi e o pássaro gigante); a cor de ouro é a do Orum e dos episódios anteriores; o arco-íris do P7 fica como lembrança.
Corte: fade para a cartela final.
Regras: pássaro só como silhueta de asas; nada de sombra preta ou escuridão; sem violência; luminoso. Ok.

## 5. Notas para o Vinicius
1. O arco-íris tem sete cores em névoa, com bordas macias, sempre curvo e translúcido; nunca em faixas retas e chapadas, para não lembrar uma bandeira. A ficha de `PERSONAGENS.md` (seção 21) já avisa disso.
2. A serpente é desenhada calma, de olhar tranquilo, sem presas e sem língua à vista; o "sustenta o mundo" (P7) usa a cabeça repousando junto à cauda, sem morder, para marcar a continuidade sem lembrar a imagem do Éden.
3. O P3 reaproveita a terra seca do Ep. 24 (P1), com o feixe de Olodumarê feito em código; se a imagem do Ep. 24 sair com muita coisa no céu, pedir uma versão nova "B3_terra_seca_feixe.png" sem mudar o plano.
4. A "sombra enorme de asas" do roteiro virou uma silhueta dourada em contraluz, com a luz do reino esfriando para pérola; a cor preta e o "escuro" ficam de fora.

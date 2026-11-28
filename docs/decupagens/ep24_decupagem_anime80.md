# Decupagem anime80 · Ep. 24, A Criação, Parte 13: Iemanjá, a mãe das águas

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep24/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes da última fala, L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de água e de vida: o "mar azul-petróleo" do roteiro vira mar azul-petróleo claro e luminoso com espuma branca, a "terra seca e muda" é terra ocre, rosa e dourada sob céu claro, e a "mata escura e fechada" do final vira mata densa mas cheia de luz dourada, com uma figura pequena em contraluz. Iemanjá é uma mãe, não uma sereia: nunca cauda, nunca manto azul de santa, nunca pele clara.

## 1. Ficha do episódio
- Série: A Criação, Parte 13 (arco "Reis e guerras"). Título: "Iemanjá, a mãe das águas". Duração estimada: ~74,0 s de fala + 7 s de cartela = ~81,0 s (alvo 1:10 a 1:30). 154 palavras, 13 falas.
- 8 planos, como no roteiro.
- Continuidade: segue o Ep. 22 (Parte 12), que fecha com a terra de Oyó vista do alto, com leitos de rio secos e a pergunta "de onde vieram os rios?" (`ep22/.../B8_orum_terra_seca.png`); o P1 daqui retoma esse mesmo olhar, de cima, sobre uma terra seca (só que sem cidade: é o tempo da criação). Abre a ponte para a Parte 14 (Ep. 26, Oxum e o mel que traz Ogum de volta): o P8 mostra Ogum sumindo na mata. Pareia com o Ep. 25 (Origens, Iemanjá e o rio que fugiu). Olodumarê aparece só como a luz do céu, sem forma. O roteiro cita Ellis (omitido o trecho violento e sexual): a narração só diz "da sua própria água nasceram os rios", e as imagens mostram só água e luz.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Iemanjá (P2, P4, P7) | `episodios/ep24/anime80/arte/cenarios/C_iemanja.png` | CRIAR FOLHA (ficha 4.16 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; descrição baseada em `PERSONAGENS.md` seção 18 e `REFERENCIAS_VISUAIS.md` "Iemanjá"): mulher madura de uns 45 anos, alta, corpo cheio e firme (porte de mãe), pele marrom-escura quente (nunca clara), rosto acolhedor de olhar profundo e calmo; cabelo preso em tranças enroladas sob o adê; adê (coroa) de prata com CHORÃO de contas azul-claro e de cristal transparente, fino, espaçado e translúcido, caindo até a altura do nariz (olhos, expressão e boca sempre legíveis; nunca véu fechado); vestido longo e leve branco `#FFFFFF` com um pano amplo azul-claro `#8FC3E6` amarrado na cintura e caindo atrás ao vento; fio longo de contas azul-claro e transparentes e gogré (colar curto) azul-claro; braceletes de prata; descalça; abebé prateado (leque-espelho redondo com moldura de ondas) na mão DIREITA, sempre baixo, junto ao quadril ou ao peito, nunca erguido como em rito. NUNCA: cauda de peixe, manto azul com coroa de estrelas, criança no colo, rosa branca, barquinho, palha da costa. "Azul-clara como o amanhecer" (L04) fica na roupa e na luz, não na pele |
| Ogum (P8, só de costas, pequeno, em contraluz) | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA no Ep. 10 (ficha 4.5): cabeça raspada, azul-escuro `#1F3A68`, mariô dourado, contas azul-escuras, braceletes de ferro, àdá na mão direita (em repouso, ponta para baixo; pode ficar fora do quadro) |
Sem povo, Oyó, Xangô ou Obatalá em cena. Os animais do P6 (pássaros, gazelas pequenas, borboletas) são cenário, sem folha.

## 3. Lista de imagens
Novas (8), em `episodios/ep24/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_terra_seca_alto.png | P1 |
| B2_iemanja_mar.png | P2 |
| B3_campos_secos.png | P3 |
| B4_iemanja_rosto.png | P4 |
| B5_fios_prata.png | P5 |
| B6_rios_vida.png | P6 |
| B7_iemanja_rio.png | P7 |
| B8_ogum_mata.png | P8 |
Reaproveitadas: nenhuma imagem pronta serve (Iemanjá, o mar e os rios são novos). Referência de cenário ligada: `ep22/.../B8_orum_terra_seca.png` (a terra seca vista do alto) no P1; `ep10/.../B7_ogum_avanca.png` (a mata de luz dourada) no P8. Folhas a gerar antes das cenas: `C_iemanja.png` (e `C_ogum.png`, do Ep. 10).

## 4. Cartelas
- Abertura: "PARTE 13" (dourado, 50) + "IEMANJÁ," / "A MÃE" / "DAS ÁGUAS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Iemanjá" em L03.
- Final: "NA PARTE 14" / "OXUM E O MEL QUE TROUXE OGUM DE VOLTA" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A terra sem rios   [L01, L02] · ~0,0 a 10,4 s (estimado)
Intenção: abrir com a pergunta que fecha a Parte 12: de onde vieram os rios?
Narração: L01 "De onde vieram os rios do mundo?" L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_terra_seca_alto.png
Prompt da imagem: Terra seca vista do alto, quase em plano zenital inclinado, ao amanhecer dourado: uma planície imensa e quieta de terra ocre, rosa e dourada, com colinas baixas e pedras claras espalhadas, rachaduras finas e capim ralo amarelado, sem nenhuma água, sem estrada, sem casa e sem pessoa; à esquerda, ao fundo, uma faixa fina de mar azul-petróleo claro no horizonte, quase invisível; céu limpo de azul pálido a dourado, com uma luz dourada suave do alto (só luz, sem corpo, sem rosto). Leitos secos e pálidos de vale riscando a planície em curvas. Planície entre y 400 e 1500. Canto inferior direito: terra calma. [ESTILO]. Sem personagens. Referência de cenário ligada: ep22/.../B8_orum_terra_seca.png.
Câmera (código): desce em direção ao chão: (0,5, 0,35, zoom 1,0) → (0,45, 0,72, zoom 1,5), ease in-out, 10,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; poeira dourada soprando (partículas); ondas de calor leves no horizonte; glow do sol baixo; uma luz do alto que desce suave sobre a planície no fim de L01.
Som: vento largo e seco, um silêncio de terra, nenhum som de água; sino quando o título entra; nota de mistério.
Continuidade: retoma o olhar do alto do Ep. 22 P8; o mar quase invisível à esquerda liga ao P2.
Corte: seco (virada de cenário depois da pausa longa).
Regras: Olodumarê só luz; sem pessoas; luminoso. Ok.

### P02, A senhora do mar   [L03, L04] · ~12,1 a 24,2 s (estimado)
Intenção: apresentar a mãe das águas: acolhedora, luminosa, dona do mar e dos peixes.
Narração: L03 "Numa das versões, o mar tinha uma senhora, Iemanjá, a mãe das águas." L04 "Ela era azul-clara como o amanhecer e cuidava de todos os peixes do mar."
Imagem: NOVA B2_iemanja_mar.png
Prompt da imagem: Praia ao amanhecer, plano médio-geral baixo, luz clara e dourada. No centro-esquerda, Iemanjá em pé na beira do mar, de corpo inteiro e três quartos, olhando para o horizonte de mar à direita com serenidade, o queixo erguido: mulher madura alta de corpo cheio, pele marrom-escura, adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), vestido longo branco e pano amplo azul-claro #8FC3E6 voando ao vento, contas azul-claro, braceletes de prata, descalça com os pés na espuma, o abebé prateado na mão direita junto ao quadril; ao redor dela, a água do mar azul-petróleo claro brilhando em prata, com ondas suaves; na água perto dela, uns peixes pequenos de prata saltando e passando em cardume, dois deles passando em arco no ar. Céu em gradiente de azul-claro, rosa e dourado. Rosto entre y 400 e 750. Canto inferior direito: areia e mar calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png. Sem sereia, sem cauda, sem rosa branca, sem barquinho, sem oferenda.
Câmera (código): orbita baixa e lenta: em L03 plano médio: (0,35, 0,55, zoom 1,1); em L04 sobe para o rosto e os peixes: → (0,4, 0,4, zoom 1,35), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Iemanjá" em L03; pano e vestido ao vento (seno leve, 12 fps); ondas e espuma em movimento; glints de prata no mar e nos peixes; sweep azul-claro e prateado do amanhecer; partículas de gotas e brilho.
Som: ondas calmas, gaivotas ao longe, vento, tilintar leve de prata; sino régio e doce na entrada; música acolhedora com um acorde aberto.
Continuidade: o mar do P1 (à esquerda, ao fundo); Iemanjá fica de olho na terra do P3.
Corte: seco.
Regras: sem cauda; abebé baixo, nunca em rito; pele escura; luminoso. Ok.

### P03, Os campos mudos   [L05, L06] · ~24,5 a 35,8 s (estimado)
Intenção: o vazio do mundo: a terra pronta, mas sem água para viver.
Narração: L05 "A terra já existia, mas estava seca, quieta e sem um único riacho." L06 "Faltava a água que corre e dá vida a todos os seres."
Imagem: NOVA B3_campos_secos.png
Prompt da imagem: Campos secos e quietos ao pôr do sol, plano geral vertical: no primeiro plano, a terra de barro ocre e rosa rachada, com pedras claras e um tufo de capim seco; no meio, colinas baixas em camadas douradas e rosadas, com árvores pequenas e retorcidas e sem folhas, de galhos claros; no fundo à esquerda, bem distante, a faixa do mar azul-petróleo claro sob o horizonte; leitos de vale secos e vazios cruzam a terra. Céu limpo em degradê de azul-claro a dourado e rosa. Um pássaro pequeno e solitário voando bem alto. Sem pessoas, sem ossos, sem animais mortos. Colinas entre y 500 e 1100. Canto inferior direito: terra calma. [ESTILO]. Sem personagens. Referência de cenário: B1_terra_seca_alto.png (mesma terra).
Câmera (código): panorâmica lenta da esquerda para a direita e depois para cima: (0,3, 0,65, zoom 1,05) → (0,7, 0,5, zoom 1,25), ease in-out, 11,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada; capim seco em seno leve; glow do sol baixo; glints nas pedras; pássaro (cel pequeno, a 12 fps) cruzando o céu uma vez.
Som: vento seco e baixo, um silêncio largo, uma nota longa e fraca de saudade da água.
Continuidade: a mesma terra do P1; o pássaro e a luz ligam ao P4.
Corte: seco.
Regras: sem pessoas, sem ossos, sem animais mortos; luminoso. Ok.

### P04, A compaixão de Iemanjá   [L07] · ~36,1 a 39,6 s (estimado)
Intenção: o centro emocional do episódio: o olhar de mãe que decide cuidar.
Narração: L07 "Iemanjá olhou para aquela terra e sentiu compaixão."
Imagem: NOVA B4_iemanja_rosto.png
Prompt da imagem: Close do rosto de Iemanjá em três quartos, no centro-esquerda do quadro (olhos em y 480 a 620), olhando para a direita ao longe com ternura e compaixão, olhos brilhantes e úmidos, as sobrancelhas levemente erguidas no meio, a boca firme e doce, o queixo erguido; pele marrom-escura, adê de prata com chorão de contas azul-claro e cristal, fino, espaçado e translúcido, até a altura do nariz (olhos legíveis), contas e gogré azul-claro no pescoço, vestido branco e pano azul-claro ao vento; luz dourada de recorte nas bordas do rosto e do pano, e um reflexo azul-claro de mar nas contas. Fundo desfocado: a terra seca ocre, rosa e dourada ao longe sob céu claro. Canto inferior direito: terra desfocada calma. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png. Sem lágrima exagerada, sem pose de oração, sem manto azul de santa.
Câmera (código): empurra devagar para o olhar: (0,4, 0,42, zoom 1,0) → (0,4, 0,38, zoom 1,4), ease in-out, 3,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: contas e chorão balançando levemente (seno leve); brilho nos olhos; partículas azul-claras e prateadas sutis (gotas de luz) subindo ao redor do rosto; glow dourado no recorte.
Som: o mar distante, uma respiração suave, uma nota quente que sobe.
Continuidade: o mesmo rosto do P2, mais perto; o olhar leva para os fios de prata do P5.
Corte: seco.
Regras: sem rito; sem cauda; luminoso. Ok.

### P05, Os rios nascem   [L08, L09] · ~39,9 a 49,4 s (estimado)
Intenção: o milagre: da água dela nascem fios de prata que correm em todas as direções.
Narração: L08 "Então, da sua própria água, nasceram os rios." L09 "Eles brotaram e correram em todas as direções, brilhando como fitas de prata."
Imagem: NOVA B5_fios_prata.png
Prompt da imagem: Vista aérea vertical de uma terra seca ocre, rosa e dourada ao amanhecer, quase zenital: do centro-esquerda, de um ponto de brilho branco e azul-claro que surge no chão (o primeiro olho de água), partem em todas as direções dezenas de fios de prata e azul-claro, finos e luminosos, serpenteando e ramificando-se pela terra seca como fitas de prata, alguns largos, outros delgados, cada um com um brilho de luz refletida do céu; nas bordas dos fios a terra já escurece e tem um verde bem pálido nascendo; ao fundo à esquerda, a faixa do mar azul-petróleo claro ligando-se ao ponto de brilho por um primeiro fio; céu rosa e dourado refletido. Fios entre y 350 e 1500. Canto inferior direito: terra e fios calmos. [ESTILO]. Sem personagens (o foco é a água). Referências de cenário: B1_terra_seca_alto.png (mesma terra) e B3_campos_secos.png.
Câmera (código): acompanha de cima, descendo e depois voando sobre os fios: (0,4, 0,45, zoom 1,0) → (0,6, 0,7, zoom 1,45), ease in-out, 9,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: os fios crescem em código (máscara de revelação que sai do ponto de brilho para as pontas, em 6 s, a 12 fps); brilho prateado correndo pelos fios (faixas de luz que seguem as curvas); gotas e partículas azul-claras subindo; glow branco-azulado no ponto de origem; leve tom de verde que cresce nas margens.
Som: um borbulhar crescente de água, um arpejo de notas límpidas, riacho correndo ao fundo; música que abre.
Continuidade: a terra do P3; o ponto de brilho nasce junto ao mar do P2; os fios levam ao P6.
Corte: seco.
Regras: só água e luz, sem pessoas; luminoso. Ok.

### P06, A vida no caminho da água   [L10, L11] · ~49,8 a 58,8 s (estimado)
Intenção: a água dá vida: pedra, capim, árvore e bicho, em um crescimento suave.
Narração: L10 "Abriram caminho entre as pedras e chegaram aos campos." L11 "Onde passavam, nascia capim, depois árvores, depois bichos de toda cor."
Imagem: NOVA B6_rios_vida.png
Prompt da imagem: Paisagem vertical ao amanhecer dourado, plano geral: um rio largo de água azul-claro e prata, com margens de pedras claras e redondas, serpenteando do primeiro plano até o fundo, com cachoeirinhas pequenas e espuma; as margens cobertas de capim verde-vivo e flores pequenas, árvores novas de copas verde-claras e frondosas nascendo ao longo da água, e em cima, no ar e nas margens, bichos de toda cor, pequenos e dignos: pássaros azuis, vermelhos e amarelos, borboletas, uma gazela pequena bebendo, patos na água e um camaleão num galho (todos tranquilos, sem caça, sem sangue); ao longe, os campos verdes se abrindo em colinas verdes. Céu azul-claro e dourado, luz quente. Rio entre y 400 e 1300. Canto inferior direito: capim e água calmos. [ESTILO]. Sem pessoas, sem pesca, sem oferenda. Referência de cenário: B5_fios_prata.png (os rios).
Câmera (código): sobe pelo rio em direção ao horizonte: em L10 acompanha o rio entre as pedras: (0,45, 0,75, zoom 1,05); em L11 sobe sobre as árvores e os bichos: → (0,5, 0,35, zoom 1,35), ease in-out, 9,0 s; sem tremida.
Cel: opcional, pássaros e borboletas cruzando o céu (cels pequenos a 12 fps).
Luz e efeitos: "time-lapse suave" em código: começa com a imagem dessaturada e amarelada (saturação 40 %, mais de ocre) e vai para a cor cheia ao longo de 7 s; brilho prateado correndo pelo rio; partículas verdes e douradas; capim e folhas em seno leve; glints na água.
Som: água correndo e borbulhando, cachoeirinha, depois pássaros e insetos entrando um a um; música que cresce e se enche de cor.
Continuidade: o rio do P5, agora com vida; Iemanjá aparece no P7 à beira de um deles.
Corte: seco.
Regras: bichos tranquilos, sem caça nem sangue; luminoso. Ok.

### P07, A mãe de tudo que bebe água   [L12] · ~59,2 a 64,8 s (estimado)
Intenção: o fecho emocional da lenda: ela sorri, e a vida vem dela.
Narração: L12 "Por isso muitos chamam Iemanjá de mãe: tudo que bebe água vem dela."
Imagem: NOVA B7_iemanja_rio.png
Prompt da imagem: Margem de um rio claro ao fim da tarde dourada, plano médio-geral. No centro-esquerda, Iemanjá de corpo inteiro em três quartos, de pé na margem de capim verde, sorrindo com ternura e olhando para a água e os bichos à frente, o abebé prateado baixo na mão direita, o pano azul-claro e o vestido branco ao vento; ao redor dela e do rio, bichos pequenos bebendo água e pássaros pousados em árvores novas, borboletas e flores; luz dourada quente de pôr do sol, com brilho de prata no rio, e céu rosa e dourado. Rosto entre y 450 e 800. Canto inferior direito: rio e capim calmos. [ESTILO]. Referências ligadas: Iemanjá → C_iemanja.png; cenário ← B6_rios_vida.png. Sem cauda, sem rito, sem criança no colo.
Câmera (código): recua devagar abrindo para o rio e o campo: (0,4, 0,5, zoom 1,4) → (0,45, 0,5, zoom 1,0), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: vestido e pano em seno leve; brilho dourado de pôr do sol (sweep); glints de prata no rio; partículas douradas e azul-claras; borboletas passando (cels pequenos).
Som: rio calmo, pássaros e insetos suaves, vento leve; música calorosa e aberta com um acorde maior.
Continuidade: o mesmo rio e a mesma luz do P6, agora com Iemanjá; é o fecho do arco da água.
Corte: seco (a pausa longa vem antes de L13).
Regras: sem sereia; abebé baixo; luminoso. Ok.

### P08, Quem sumiu na mata   [L13] · ~66,6 a 74,0 s (estimado)
Intenção: o gancho: a vida está pronta, mas o mais forte dos orixás desaparece na mata.
Narração: L13 "Mas um dia o mais forte dos orixás sumiu na mata. Isso fica para a próxima Parte."
Imagem: NOVA B8_ogum_mata.png
Prompt da imagem: A orla de uma mata densa e alta ao entardecer dourado e violeta-claro, vista de frente em plano geral vertical: troncos grossos e folhagem verde-profundo com muita luz dourada atravessando em feixes e uma clareira brilhante ao fundo; no centro-esquerda, bem pequeno, Ogum de costas e em contraluz, entrando na mata pela trilha, os ombros largos e a cabeça raspada, azul-escuro e mariô dourado na luz, o àdá em repouso na mão direita, ponta para baixo, afastando-se sem olhar para trás; a silhueta tem contorno dourado e fica distinta do verde; mais nada em cena. Claro o bastante para ver, sem escuridão fechada. Figura entre y 500 e 900, trilha entre y 600 e 1300. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png (só de costas e pequeno); cenário ← ep10/.../B7_ogum_avanca.png. Sem violência, sem arma erguida, sem escuridão total.
Câmera (código): empurra para a trilha e a figura entrando: (0,4, 0,58, zoom 1,0) → (0,45, 0,5, zoom 1,4), ease in-out, 7,4 s; depois cartela.
Cel: nenhum.
Luz e efeitos: feixes de sol na mata (rays_layer); folhas em seno leve; poeira e vagalumes dourados; a figura de Ogum some aos poucos num glow dourado nos últimos 2 s; fade suave para dourado na cartela.
Som: vento nas copas, passos que se afastam, um pássaro, uma nota de mistério que se abre; silêncio na cartela.
Continuidade: a mesma natureza viva do P6, agora na mata; liga com a Parte 14 (Ep. 26), em que Oxum traz Ogum de volta.
Corte: fade para a cartela final.
Regras: Ogum só de costas, sem arma erguida; mata luminosa, nunca fechada; luminoso. Ok.

## 5. Notas para o Vinicius
1. "Azul-clara como o amanhecer" (L04): no desenho, o azul-claro `#8FC3E6` fica na roupa, nas contas e na luz do mar, e a pele de Iemanjá continua marrom-escura (regra do canal: sem pele clara).
2. "Mata escura e fechada" (P8 do roteiro) virou mata densa com luz dourada entre os troncos e Ogum em contraluz, de costas e pequeno. O roteiro fala em "sombra de uma figura"; aqui é uma silhueta dourada, nunca sombria.
3. Se o `C_ogum.png` do Ep. 10 ainda não existir, o P8 fica só com a silhueta em contraluz (sem detalhe de traje) até gerar a folha.

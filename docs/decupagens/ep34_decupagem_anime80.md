# Decupagem anime80 · Ep. 34, A Criação, Parte 18: Ossaim e o segredo das folhas

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep34/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de mata, de folhas que brilham e de um pedido que não é atendido, sem conflito violento: a "penumbra" do roteiro vira luz pérola e dourada filtrada pelas copas; as folhas são só o tema (brilhos de cor, nunca receita, nunca manuseio de erva em rito, nunca Ifá); a cabaça é um objeto simples (sem fitas, sem búzios, sem arranjo), pendurada no alto; os orixás aparecem preocupados, nunca zangados; Ossaim é tratado com dignidade total e a cabaça nunca é "aberta" aqui. O vento do fim é só vento e luz (sem folhas arrancadas à força).

## 1. Ficha do episódio
- Série: A Criação, Parte 18 (arco "A mata e as folhas", 2 de 3). Título: "Ossaim e o segredo das folhas". Duração estimada: ~74,5 s de fala + 7 s de cartela = ~81,5 s (alvo 1:10 a 1:30), estimada. 156 palavras, 12 falas.
- 9 planos. O roteiro tem 8 planos; o P1 dele (L01 a L03) vira dois aqui (P1: L01, L02; P2: L03, as duas folhas que "curam" e "dão coragem"), para dar uma imagem a cada ideia: 9 planos. A pausa longa de 1,4 s cai depois de L02 e antes de L12.
- Continuidade: A Criação contínua, Parte 18, depois da Parte 17 (Ep. 32, Oxóssi), cujo P9 termina olhando a mata, e logo depois do Origens do Ep. 33 (Oxóssi, o senhor das matas): a mata do P1 daqui é a mesma do fim do Ep. 33 e do P9 do Ep. 32. Fecha com o vento do gancho da Parte 19 (O vento que espalhou as folhas). Obatalá (opaxorô) entra no P6 com os outros orixás; Olodumarê não aparece. O Ep. 35 (Origens, Ossaim) reaproveita a folha de Ossaim e, em flash, a cabaça e os orixás do P4 a P8 daqui.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ossaim (P3, P4, P5 pequeno, P7) | `episodios/ep34/anime80/arte/cenarios/C_ossaim.png` | CRIAR FOLHA (ficha 4.21 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` ficha 24 e `REFERENCIAS_VISUAIS.md`): homem esguio de meia-idade, uns 50 anos, sereno e atento, pele marrom-escura, rosto fino de olhar atento e brando, dreads grossos presos para trás com uma tira de folha; pano longo verde-mata `#5A9A3C` e branco `#F4F2EA` por cima do ombro e caindo até quase os pés, contas verdes e brancas no pescoço; apoiado, com a mão DIREITA, na haste de Ossaim: cajado alto de ferro escuro com um pequeno pássaro de ferro no topo cercado de 7 pontas curtas e curvas como galhos (a insígnia pública, como cajado de apoio; nunca arranjo de assentamento, sem lanças); um cesto de palha trançada vazio na mão ESQUERDA, só como adorno do personagem. Tradição: uma perna só, tratada com dignidade: o pano longo cobre uma perna dobrada, só uma perna descalça aparece, firme, e o cajado dá o apoio; corpo inteiro e saudável, SEM aleijão exposto, sem caricatura, sem susto. Olhos: ambos abertos e atentos (ver dúvida). Nunca com receita de ervas, nunca com fumaça, nunca em rito |
| Cabaça de Ossaim (P4, P5, P7, P8) | `episodios/ep34/anime80/arte/cenarios/P_cabaca.png` | CRIAR FOLHA (objeto; `PERSONAGENS.md` ficha 24 e a cabaça do Obatalá): cabaça grande, de duas bolhas (formato de oito), casca lisa de cor creme-dourada `#D8C08A`, tampa pequena de palha amarrada com uma fibra simples, uma alça de corda de fibra clara no pescoço para pendurar; sem fitas, sem búzios, sem pano, sem pintura, sem oferenda, sem arranjo. Fundo cinza liso, de frente |
| Obatalá (P6, de relance, à frente do grupo) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1): todo branco `#F8F6EF` e prata, adê com chorão fino e translúcido (olhos legíveis), opaxorô de 3 níveis com sininhos e pomba na mão direita, em repouso |
| Orixás em silhueta colorida (P6, P8) | refs de cor: `ep19/.../C_oxum.png` (amarelo-ouro), `ep10/.../C_ogum.png` (azul-escuro), `ep24/.../C_iemanja.png` (azul-claro), `ep14/.../C_xango.png` (vermelho e branco), `ep16/.../C_oya.png` (se existir) | folhas já previstas por outros episódios; aqui só a COR e o contorno do corpo (contraluz), sem detalhe de rosto nos P6; no P8 três rostos de perto (Obatalá, Oxum, Ogum), sem marcas em Xangô, sem armas à vista, todos de expressão inquieta e respeitosa, nunca zangada |
Sem Oxóssi, sem Oyá visível (o vento do P9 é só vento), sem Olodumarê. Árvores e folhas são cenário.

## 3. Lista de imagens
Novas (9), em `episodios/ep34/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_mata_folhas_brilham.png | P01 |
| B2_duas_folhas.png | P02 |
| B3_ossaim_ouve.png | P03 |
| B4_ossaim_cabaca.png | P04 |
| B5_cabaca_alta.png | P05 |
| B6_orixas_clareira.png | P06 |
| B7_ossaim_nega.png | P07 |
| B8_orixas_inquietos.png | P08 |
| B9_mata_vento_folha.png | P09 |
Reaproveitadas: nenhuma imagem pronta serve (a mata das folhas, Ossaim e a cabaça são novos). Referência de cenário ligada: `ep32/.../B9_praca_dourada_mata.png` e `ep33/.../B7_oxossi_mata_fim.png` (a mesma mata dourada) no P1 e P9. Folhas a gerar antes das cenas: `C_ossaim.png`, `P_cabaca.png`.

## 4. Cartelas
- Abertura: "PARTE 18" (dourado, 50) + "OSSAIM E O" / "SEGREDO" / "DAS FOLHAS" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Ossaim" em L04.
- Final: "NA PARTE 19" / "O VENTO QUE ESPALHOU AS FOLHAS" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, A mata das folhas   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: Abrir com o mistério: uma mata em luz suave, onde as folhas começam a brilhar uma a uma.
Narração: L01 "Cada folha da mata tinha um poder, e só um orixá conhecia todos." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_mata_folhas_brilham.png
Prompt da imagem: Mata densa e acolhedora em luz suave e filtrada, hora dourada de fim de tarde com tons de pérola, plano geral vertical: troncos grossos de árvores altas, galhos cruzados em camadas, copas e samambaias em muitos tons de verde; as folhas, uma a uma, acendem um brilho dourado fraco e gentil, espalhadas pelo quadro como pontinhos de luz (algumas maiores, nítidas, no centro-esquerda); raios finos de luz dourada e pérola descem das copas; no fundo, a mata se abre em uma claridade branca-dourada. Sem pessoas. Folhas brilhantes entre y 350 e 1300. Canto inferior direito: folhagem calma e sem brilho. [ESTILO]. Sem personagens, sem escuridão. Referência de cenário ligada: `ep32/.../B9_praca_dourada_mata.png`.
Câmera (código): desliza entre os galhos, da esquerda para a direita e levemente para baixo: (0,3, 0,4, zoom 1,2) → (0,65, 0,55, zoom 1,2), ease in-out, 13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; as folhas acendem em sequência em código (glow dourado fraco, uma a uma, a cada 0,5 s, a 12 fps); raios de luz (`rays_layer`); partículas douradas flutuando; folhas em seno leve.
Som: mata de fim de tarde: vento suave nas folhas, insetos, pássaros; um sino quando o título entra; a cada folha que acende, uma nota de cristal bem baixa.
Continuidade: é a mata em que o Ep. 32 P9 e o Ep. 33 P8 terminam; a folha em foco do centro-esquerda é a do P2.
Corte: seco (a pausa longa vem antes de L03).
Regras: só mata e luz; sem personagens; luminoso. Ok.

### P02, Uma cura, uma coragem   [L03] · ~14,7 a 20,4 s (estimado)
Intenção: Dar um sentido às folhas: cada uma guarda uma força diferente, mostrada só como cor e luz.
Narração: L03 "Numa das versões, cada folha guardava uma força: uma curava, outra dava coragem."
Imagem: NOVA B2_duas_folhas.png
Prompt da imagem: Close de duas grandes folhas de formas diferentes, em primeiro plano, na mata em luz dourada e pérola: à esquerda, uma folha larga verde-clara e macia, em formato de coração alongado, com um brilho verde-dourado suave de dentro para fora (a que cura), e à direita, uma folha pontuda e firme de verde mais escuro com nervuras fortes, com um brilho âmbar-dourado quente (a que dá coragem); gotinhas de orvalho brilhando nas pontas; ao fundo, desfocados, galhos, troncos e pontinhos de luz dourada. Folhas entre y 450 e 1100. Canto inferior direito: folhagem desfocada e calma. [ESTILO]. Sem personagens, sem mãos, sem receita nem preparo, sem rito.
Câmera (código): aproxima e desliza de uma folha para a outra: (0,3, 0,5, zoom 1,1) → (0,65, 0,5, zoom 1,4), ease in-out, 5,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: glow verde-dourado pulsando devagar na primeira folha em L03 (a que cura) e glow âmbar na segunda (a que dá coragem); glints no orvalho; poeira dourada; folhas em seno leve.
Som: cada brilho com uma nota própria (uma suave e verde, a outra firme e quente); vento leve; música calorosa e curiosa.
Continuidade: a folha do centro-esquerda do P1, agora de perto; a mata do P1; leva ao P3 (quem as conhece).
Corte: seco.
Regras: folhas só como tema e luz; sem receita de uso, sem preparo, sem rito; luminoso. Ok.

### P03, Ossaim escuta a folha   [L04, L05] · ~20,7 a 31,9 s (estimado)
Intenção: Apresentar o guardião: um homem sereno que escuta cada folha como quem escuta um amigo.
Narração: L04 "Quem conhecia todas elas era Ossaim, o guardião da mata." L05 "Ele passava os dias entre as árvores, ouvindo cada folha como quem ouve um amigo."
Imagem: NOVA B3_ossaim_ouve.png
Prompt da imagem: Entre as árvores altas da mata em luz dourada e pérola, plano médio vertical: no centro-esquerda, Ossaim, homem esguio de meia-idade, pele marrom-escura, dreads grossos presos para trás com uma tira de folha, rosto sereno e atento, a cabeça inclinada para uma folha grande e brilhante em um galho baixo, como quem escuta um amigo, quase um sorriso; pano longo verde-mata e branco por cima do ombro e caindo até os pés (cobrindo uma perna dobrada, uma só perna descalça firme à mostra), contas verdes e brancas no pescoço, apoiado com a mão direita num cajado alto de ferro escuro com um pequeno pássaro de ferro no topo cercado de 7 pontas curtas e curvas, um cesto de palha vazio na mão esquerda; a folha tem um brilho dourado leve; ao redor, árvores, samambaias e pontinhos de luz. Rosto entre y 400 e 750. Canto inferior direito: samambaias calmas. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png. Postura digna, sem caricatura, sem susto, sem receita, sem rito.
Câmera (código): orbita devagar, deslizando para a direita e aproximando: (0,35, 0,5, zoom 1,1) → (0,45, 0,45, zoom 1,3), ease in-out, 11,2 s; sem tremida.
Cel: opcional, Ossaim (recorte, `C_ossaim.png`) com respiração lenta e inclinação de cabeça a 12 fps.
Luz e efeitos: legenda dourada "Ossaim" em L04; glow dourado na folha escutada; raios de luz; folhas em seno; pano em seno leve; poeira dourada.
Som: mata calma, a folha que "sussurra" como um vento suave e musical (só música/efeito, sem palavras), passarinhos; música calorosa e íntima.
Continuidade: a mata do P1; a folha do P2; leva ao P4 (ele junta as folhas na cabaça).
Corte: seco.
Regras: Ossaim tratado com dignidade, perna única só sugerida pelo pano; sem receita, sem rito, sem Ifá; luminoso. Ok.

### P04, A cabaça das folhas   [L06] · ~32,3 a 38,4 s (estimado)
Intenção: O gesto do guardião: reunir as folhas numa cabaça, num gesto calmo, com o rosto voltado para a árvore alta.
Narração: L06 "Ossaim reunia as folhas numa cabaça e a pendurava no alto de uma árvore."
Imagem: NOVA B4_ossaim_cabaca.png
Prompt da imagem: Clareira da mata em luz dourada de fim de tarde, plano médio vertical: no centro-esquerda, Ossaim de frente e em três quartos, de pé, apoiado no cajado com a mão direita, segurando junto ao peito com a mão esquerda uma cabaça grande de duas bolhas, casca lisa creme-dourada, tampa de palha simples; folhas luminosas verde-douradas flutuam no ar ao redor dele em redemoinho suave e entram devagar na boca da cabaça; o rosto sereno, a cabeça erguida e o olhar voltado para o alto de uma grande árvore ao lado (sua copa à direita, acima do quadro); pano longo verde-mata e branco, contas verdes e brancas; ao fundo, troncos e samambaias em luz pérola. Rosto entre y 400 e 750. Canto inferior direito: samambaias calmas. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; cabaça → P_cabaca.png. Cabaça sem fitas, sem búzios, sem oferenda, sem arranjo; postura parada olhando para cima, sem pose de rito; sem receita.
Câmera (código): empurra devagar da cabaça para o rosto e para o alto: (0,4, 0,6, zoom 1,2) → (0,45, 0,42, zoom 1,25), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: folhas em partículas verdes e douradas fazendo espiral para dentro da cabaça (12 fps); glow dourado na boca da cabaça; raios finos; pano e folhas em seno leve; glints.
Som: o frescor de folhas se juntando (um fio de sons bem suaves), vento leve; uma nota de cristal quando a última folha entra; música quente.
Continuidade: o Ossaim do P3; a cabaça é a do P5 (mesma folha de objeto) e dos P7 e P8.
Corte: seco.
Regras: cabaça só como objeto da história, sem arranjo, sem rito; sem violência; luminoso. Ok.

### P05, No alto da árvore   [L07] · ~38,7 a 43,5 s (estimado)
Intenção: A decisão: a cabaça pendurada onde ninguém alcança, e ele não dá uma folha a ninguém.
Narração: L07 "Ali ninguém alcançava, e ele não dava uma folha a ninguém."
Imagem: NOVA B5_cabaca_alta.png
Prompt da imagem: Vista de baixo para cima de uma árvore enorme e antiga da mata, em luz dourada e pérola de fim de tarde: o tronco largo sobe pelo lado esquerdo, e, num galho alto e grosso quase no topo do quadro, balança de leve pendurada por uma corda de fibra a cabaça grande de duas bolhas, casca lisa creme-dourada, com um brilho verde-dourado suave saindo pelas frestas da tampa de palha; ao redor, copas verdes em camadas, raios de luz dourada entre as folhas, pássaros pequenos; bem embaixo, à esquerda, pequeno e de costas, Ossaim olhando para cima, apoiado no cajado. Cabaça entre y 300 e 600; Ossaim entre y 1100 e 1450 (à esquerda). Canto inferior direito: tronco e folhas calmos. [ESTILO]. Referências ligadas: cabaça → P_cabaca.png; Ossaim → C_ossaim.png (pequeno, de costas). Cabaça sem fitas, sem búzios, sem oferenda; sem rito.
Câmera (código): tilt para cima, do chão até a cabaça e a copa: (0,35, 0,85, zoom 1,05) → (0,5, 0,25, zoom 1,35), ease in-out, 4,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a cabaça balança de leve em pêndulo (seno lento, 3 px); brilho verde-dourado pulsando pelas frestas; raios de luz entre as copas; folhas em seno; poeira dourada.
Som: vento alto nas copas, o ranger suave da corda, pássaros ao longe; nota longa e misteriosa mas calorosa.
Continuidade: a cabaça do P4, agora pendurada; é a mesma que balança no P8; Ossaim pequeno de costas.
Corte: seco.
Regras: cabaça só como objeto; sem rito; luminoso. Ok.

### P06, Os orixás na clareira   [L08] · ~43,9 a 48,2 s (estimado)
Intenção: A necessidade: os orixás vêm até a mata, em grupo, pedir o que precisam.
Narração: L08 "Os orixás precisavam delas e foram até a mata pedir."
Imagem: NOVA B6_orixas_clareira.png
Prompt da imagem: Grande clareira da mata em luz dourada de fim de tarde, plano geral vertical: do fundo para a frente, o grupo dos orixás chegando devagar pela trilha; à frente e no centro-esquerda, Obatalá (ancião alto, magro, de barba curta branca, adê de contas brancas com chorão fino e translúcido (olhos legíveis), vestes brancas, opaxorô de três níveis com sininhos e pomba na mão direita, em repouso, o rosto calmo e levantado); atrás dele, em contraluz dourado, cinco silhuetas coloridas de outros orixás caminhando juntos (uma de amarelo-ouro, uma de azul-escuro, uma de azul-claro, uma de vermelho e branco, uma de vermelho-coral e marrom), sem detalhe de rosto, sem armas à vista; raios de luz entre as árvores e poeira dourada; ao fundo, a árvore grande com a cabaça pendurada, pequena, no alto. Obatalá entre y 500 e 1100. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Obatalá → `ep01/.../C_obatala.png`; cores dos orixás ← `C_oxum.png`, `C_ogum.png`, `C_iemanja.png`, `C_xango.png`. Sem rito, sem cortejo religioso, sem armas em punho, sem violência.
Câmera (código): empurra devagar do grupo para Obatalá: (0,5, 0,6, zoom 1,05) → (0,4, 0,5, zoom 1,25), ease in-out, 4,3 s; sem tremida.
Cel: opcional, as cinco silhuetas coloridas andando devagar para a frente (recorte, 12 fps), em fila solta.
Luz e efeitos: poeira dourada levantando dos passos; raios finos entre as árvores; sinos do opaxorô com glints; folhas em seno; pano branco em seno leve.
Som: passos de muita gente na terra e na folhagem, sininhos suaves do opaxorô, murmúrio calmo, pássaros; música de expectativa, respeitosa.
Continuidade: a clareira do P4 e P5; Obatalá é o de sempre; leva ao P7 (Ossaim diante deles).
Corte: seco.
Regras: cortejo de caminhada comum, sem rito; opaxorô em repouso; sem armas em punho; luminoso. Ok.

### P07, Ossaim responde   [L09] · ~48,5 a 55,1 s (estimado)
Intenção: A negativa serena: cada folha tem o seu tempo, e a cabaça continua fechada.
Narração: L09 "Ossaim respondeu que cada folha tinha o seu tempo certo, e não abriu a cabaça."
Imagem: NOVA B7_ossaim_nega.png
Prompt da imagem: Clareira da mata em luz dourada e pérola, plano médio vertical: no centro-esquerda, Ossaim de frente, firme e sereno, apoiado no cajado, balançando a cabeça devagar em sinal de calma, o rosto brando e sem raiva, as mãos relaxadas no cajado; pano longo verde-mata e branco; atrás dele e acima, na árvore, a cabaça grande pendurada e fechada, pequena e desfocada; em primeiro plano, à direita e de costas, Obatalá com o opaxorô baixo e três silhuetas de outros orixás, em contraluz, ouvindo; luz dourada e pérola, poeira dourada. Rosto de Ossaim entre y 400 e 750. Canto inferior direito: chão de folhas calmo. [ESTILO]. Referências ligadas: Ossaim → C_ossaim.png; Obatalá → `ep01/.../C_obatala.png` (de costas); cabaça → P_cabaca.png. Sem raiva, sem gesto agressivo, sem rito.
Câmera (código): plano médio quase fixo com empurrar lento: (0,4, 0,5, zoom 1,15) → (0,4, 0,45, zoom 1,3), ease in-out, 6,5 s; sem tremida.
Cel: opcional, Ossaim (recorte) balançando a cabeça devagar (2 poses a 12 fps).
Luz e efeitos: glow dourado de recorte; a cabaça ao fundo com um brilho verde bem baixo e estável (fechada); poeira dourada; folhas em seno.
Som: um silêncio atento na clareira, vento fino, a corda da cabaça rangendo de leve; música calma e tensa de leve.
Continuidade: Ossaim do P3 e P4; a cabaça fechada do P5; Obatalá de costas, do P6.
Corte: seco.
Regras: negativa serena, sem confronto nem raiva; sem rito; luminoso. Ok.

### P08, Rostos inquietos   [L10, L11] · ~55,4 a 67,1 s (estimado)
Intenção: A preocupação cresce: sem as folhas o mundo fica sem remédio, e alguém precisa convencer Ossaim ou fazer a cabaça se abrir sozinha.
Narração: L10 "Os orixás ficaram inquietos, pois sem as folhas muita coisa no mundo ficava sem remédio." L11 "Alguém precisava convencer Ossaim, ou fazer a cabaça se abrir sozinha."
Imagem: NOVA B8_orixas_inquietos.png
Prompt da imagem: Plano médio vertical, em luz dourada e pérola de fim de tarde, na clareira: no centro-esquerda, três rostos de orixás lado a lado, um pouco inclinados para o alto e olhando preocupados na direção da copa da árvore (fora do quadro, acima à direita): Obatalá (ancião de barba curta branca, adê de contas brancas com chorão fino e translúcido, olhos e preocupação legíveis através dele, vestes brancas), Oxum (mulher de pele marrom-escura, coroa de latão com chorão dourado fino e translúcido até o queixo, olhos legíveis, sobrancelhas levantadas em inquietação) e Ogum (homem forte de cabeça raspada, mariô dourado, mandíbula cerrada de preocupação), todos com expressão respeitosa e inquieta, sem raiva, sem gesto de ameaça, as mãos vazias; no canto superior direito, desfocada e pequena, a cabaça pendurada num galho, balançando de leve. Rostos entre y 400 e 800. Canto inferior direito: folhagem calma. [ESTILO]. Referências ligadas: Obatalá → `ep01/.../C_obatala.png`; Oxum → `ep19/.../C_oxum.png`; Ogum → `ep10/.../C_ogum.png`; cabaça → P_cabaca.png. Sem armas à vista, sem raiva, sem rito.
Câmera (código): plano de detalhe que passa de rosto em rosto e sobe para a cabaça: (0,25, 0,5, zoom 1,25) → (0,55, 0,45, zoom 1,3), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a cabaça balança de leve em pêndulo (seno lento) com um brilho verde-dourado tênue; poeira dourada; sweep de luz suave sobre os rostos; glints nas contas.
Som: murmúrios baixos e preocupados sem palavras, o ranger da corda, vento; música tensa mas morna, com uma nota que fica pendurada.
Continuidade: os mesmos orixás do P6; a cabaça do P5 e P7; leva ao P9 (o vento).
Corte: seco (a pausa longa vem antes de L12).
Regras: expressão de inquietação sem raiva; armas fora de cena; sem rito; luminoso. Ok.

### P09, Um vento a caminho   [L12] · ~68,8 a 74,5 s (estimado)
Intenção: O gancho: sem aviso, uma folha se solta e gira, e as copas ondulam como se algo se aproximasse.
Narração: L12 "O que eles não sabiam era que um vento já estava a caminho."
Imagem: NOVA B9_mata_vento_folha.png
Prompt da imagem: Panorama vertical da mata em luz dourada e pérola de fim de tarde, plano geral visto de baixo: as copas das grandes árvores ondulando de um lado, como num vento que se aproxima, linhas finas e translúcidas de luz pérola e dourada riscando o ar em curvas amplas (a forma do vento); no centro-esquerda, uma única folha verde-clara e luminosa solta do galho, girando no ar em espiral, deixando um rastro de pontinhos dourados; ao fundo, no alto à direita, a árvore grande com a cabaça pendurada e fechada, pequena e firme; céu rosa, dourado e azul-claro entre as copas; nenhuma pessoa. Folha entre y 450 e 800. Canto inferior direito: copas calmas. [ESTILO]. Sem personagens, sem escuridão, sem destruição, sem tempestade violenta (só vento suave e crescente).
Câmera (código): sobe devagar pelas copas acompanhando o giro da folha: (0,4, 0,75, zoom 1,15) → (0,55, 0,3, zoom 1,0), ease in-out, 5,7 s; depois cartela.
Cel: nenhum.
Luz e efeitos: folha girando em código (trajetória em espiral, 12 fps) com rastro dourado; copas em seno mais forte da esquerda para a direita; linhas de vento em pérola (sweep); poeira dourada e folhas pequenas soltas; fade suave para dourado na cartela.
Som: o vento crescendo devagar: primeiro uma brisa, depois um sopro maior nas copas, um assobio musical; silêncio de suspense; silêncio na cartela.
Continuidade: a mata e a cabaça do P5; o vento abre a Parte 19 (Ep. 36, O vento que espalhou as folhas).
Corte: fade para a cartela final.
Regras: só vento e luz, sem destruição; luminoso. Ok.

## 5. Notas para o Vinicius
1. O roteiro (P1) tinha L01 a L03 num plano só; aqui são dois planos (P1: L01, L02; P2: L03) por tempo de tela (~21 s seria longo demais para uma só imagem).
2. Perna e olho de Ossaim: a ficha manda uma perna só e um olho só. Aqui a perna é sugerida pelo pano longo e pelo cajado (dignidade, sem destaque) e os dois olhos ficam abertos e atentos, porque "olho fechado" no gerador pode virar defeito ou piada. Se o Vinicius quiser o olho fechado em repouso, é um ajuste só na folha `C_ossaim.png`.
3. Cor de Ossaim: verde e branco, a referência pública (ficha 4.21 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11); o creme da proposta antiga virou branco e o cajado de galho virou a haste de ferro com pássaro e 7 pontas.

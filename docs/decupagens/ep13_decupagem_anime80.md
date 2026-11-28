# Decupagem anime80 · Ep. 13, Origens: Oxaguiã, o inventor do pilão

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep13/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. Nota: o roteiro marca a pausa longa "após L03"; aqui ela vai depois de L02 ("Essa história vem do povo iorubá..."), que é a virada de cenário, como nos outros episódios; o tempo total é o mesmo (ver dúvida 2 no relatório).

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Ejigbô e o pátio sempre em luz de dia ou de fim de tarde dourado; vapor do inhame em dourado claro.

## 1. Ficha do episódio
- Série: Origens: Oxaguiã (Oxalá jovem). Título: "Oxaguiã, o inventor do pilão". Duração estimada: ~74,5 s de fala + 7 s de cartela = ~81,9 s (alvo 1:10 a 1:30). 156 palavras.
- 9 planos (L07 e L08 do roteiro, "escava" e "soca", viram dois planos: cada um tem a sua imagem-chave).
- Continuidade: Origens ímpar. Depois do Ep. 11 (Ogum), repete a assinatura da série (título "ORIGENS", herói no fim sozinho olhando o horizonte). Abre mostrando o Obatalá velho (Ep. 1 a 10) que se dissolve no jovem. Fecha com cartela da saga: "A saga da criação continua na Parte 8" (Ep. 14, Oyó).

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxaguiã | `episodios/ep13/anime80/arte/cenarios/C_oxaguia.png` | CRIAR FOLHA (ficha pronta em `PERSONAGENS_ANIME80.md` 4.6). Homem de ~25 anos, atlético, cabelo curto crespo preto, SEM barba, linhas finas de Ifé discretas, saia curta e faixa marfim #F3EEE3 com debrum azul-claro #8FA9C7, 2 voltas de contas brancas e azul-claras, prata, descalço, mão de pilão na mão direita e escudo redondo de metal branco (prata) com pequeno elefante em relevo no braço ESQUERDO, em repouso junto ao corpo. O branco domina; o azul-claro fica só no debrum e nas contas. Sem espada, sem armadura |
| Obatalá (P2) | `ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1): todo branco e prata, adê com chorão fino e translúcido, opaxorô; a folha de fundo cinza liso serve de cel |
| Povo de Ejigbô (P8, P4 ao fundo) | `ep06/.../C_homem_barro.png` e `C_mulher_barro.png` | CRIAR FOLHA (Ep. 6); vestidos de cru, ocre, índigo, em silhuetas de contorno dourado |
| Pilão (odó), mão de pilão, inhame | cenário/objeto | sem ficha; tronco escavado de madeira clara e bastão de madeira clara polida |

Nota de ficha: a folha põe a mão de pilão na direita de Oxaguiã. Nos P3 e P4 (antes da invenção) a mão está vazia; a mão de pilão só entra do P5 em diante. É escolha narrativa, não contradição.

## 3. Lista de imagens
Novas (8), em `episodios/ep13/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_pilao_vapor.png | P1 |
| B2_oxaguia_ejigbo.png | P3 |
| B3_inhame_maos.png | P4 |
| B4_escava_tronco.png | P5 |
| B5_soca_inhame.png | P6 |
| B6_massa_pilao.png | P7 |
| B7_povo_pilao.png | P8 |
| B8_oxaguia_horizonte.png | P9 |
Reaproveitada: P2 = fundo `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B3_luz.png` (luz branca e dourada) + cels `C_obatala.png` (Obatalá, REFAZER FOLHA) e `C_oxaguia.png` (Oxaguiã). Se o B3_luz parecer forte demais atrás de um orixá (é a luz do Olodumarê), trocar por fundo novo de luz marfim (+1 imagem, 9 novas).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OXAGUIÃ, O INVENTOR" / "DO PILÃO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oxalá" e "Oxaguiã" em L03, "Ejigbô" em L04.
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 8" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O primeiro pilão   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: abrir com o objeto da história, quente e cheiroso, antes de contar quem o fez.
Narração: L01 "Um orixá jovem inventou algo que se usa até hoje: o pilão." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_pilao_vapor.png
Prompt da imagem: Close de um pilão de madeira clara: um tronco grosso escavado com uma cova funda e redonda, cheio de massa de inhame branco-dourada fumegando; uma mão de pilão (bastão de madeira polida) encostada na borda. Vapor dourado claro sobe em fios. Fundo desfocado em branco e dourado (luz de manhã num quintal). Pilão no centro-esquerda (y 600 a 1100); canto inferior direito: chão de terra calmo. [ESTILO]. Sem pessoas.
Câmera (código): gira devagar em volta do pilão (pan lateral com leve zoom): (0,35, 0,5, zoom 1,2) → (0,65, 0,5, zoom 1,35), ease in-out, 12,5 s.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; vapor em partículas subindo; glints dourados na madeira.
Som: borbulhar leve, madeira estalando de leve, vento; sino quando o título entra.
Continuidade: o pilão volta nos P5 a P8; o fundo claro anuncia a luz marfim do P2.
Corte: seco (virada após a pausa longa).
Regras: alimento comum, sem arranjo de oferenda (sem velas, flores ou pratos em fila). Luminoso. Ok.

### P02, Do velho ao jovem   [L03] · ~14,3 a 20,8 s (estimado)
Intenção: ligar o Obatalá que o público já conhece ao Oxaguiã novo: mesma luz branca, outra idade.
Narração: L03 "Obatalá, também chamado de Oxalá, tem muitas faces. Uma é a do jovem guerreiro, Oxaguiã."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B3_luz.png` como fundo + CEL `C_obatala.png` (Obatalá, REFAZER FOLHA) e CEL `C_oxaguia.png` (Oxaguiã)
Câmera (código): empurra leve: (0,5, 0,5, zoom 1,0) → (0,5, 0,46, zoom 1,15), ease in-out, 6,5 s.
Cel: `C_obatala.png` entra no começo de L03 com o pé em (420, 1480), altura ~1100 px (cabeça em y ~380), parado, com sobe-e-desce de 4 px a 12 fps; na metade da fala ("Uma é a do jovem guerreiro") dissolve em 0,8 s com flash branco para `C_oxaguia.png`, pé em (440, 1480), mesma altura, mão de pilão na direita (aqui a mão de pilão ainda pode aparecer: é só retrato); nada dentro de x 678 a 930, y 1164 a 1500.
Luz e efeitos: raios do fundo (B3_luz); flash branco no dissolve; glints nas contas e na prata; partículas douradas.
Som: harmonia de sinos suaves; um som de "tchan" cristalino no dissolve.
Continuidade: Obatalá velho dos Ep. 1 a 10; Oxaguiã é o mesmo branco marfim, agora jovem (debrum azul-claro). Legenda dourada: "Oxalá" e "Oxaguiã".
Corte: seco.
Regras: Obatalá sem túnica de Jesus nem auréola; Oxaguiã sem barba. Luminoso. Ok.

### P03, O jovem rei de Ejigbô   [L04, L05] · ~21,1 a 32,8 s (estimado)
Intenção: mostrar quem ele é: jovem guerreiro, firme, e já aparece o problema do inhame.
Narração: L04 "Numa das versões, ele era rei de Ejigbô e defendia o seu povo com coragem." L05 "Mas havia um problema que a coragem não resolvia: o inhame."
Imagem: NOVA B2_oxaguia_ejigbo.png
Prompt da imagem: Oxaguiã de pé, corpo inteiro em três quartos, em câmera baixa heroica, no centro-esquerda, diante da cidade de Ejigbô: muros claros e baixos de barro ocre, um portão arqueado, telhados de palha, uma colina com uma grande árvore ao fundo, céu azul com luz dourada. Homem jovem (~25 anos), atlético, cabelo curto crespo preto, sem barba, pele marrom-escura, olhar firme, mão direita fechada ao lado do corpo (sem objeto), escudo redondo de metal branco com pequeno elefante em relevo no braço esquerdo, em repouso junto ao corpo, saia curta e faixa cruzada marfim com debrum azul-claro (o branco domina), contas brancas e azul-claras, braçadeiras de prata, descalço. A seus pés, ao lado, um prato simples de barro com inhame cozido (refeição comum, sem arranjo). Cabeça entre y 400 e 800. Canto inferior direito: terra e capim calmos. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png. Sem espada, sem armadura (o escudo só em repouso).
Câmera (código): sobe heroica: (0,5, 0,65, zoom 1,1) → (0,5, 0,42, zoom 1,3), ease in-out, 11,7 s.
Cel: nenhum.
Luz e efeitos: glow dourado de recorte no pano; glints nas contas e na prata; partículas de poeira; sweep de luz suave.
Som: vento, cidade ao longe, sino heroico suave em L04; nota intrigante curta em L05 ("o inhame").
Continuidade: primeira aparição de Oxaguiã em cenário; mão direita vazia (a invenção vem depois).
Corte: seco.
Regras: sem arma; sem rito; luminoso. Ok.

### P04, O inhame duro   [L06] · ~33,2 a 38,8 s (estimado)
Intenção: o problema pequeno e doméstico: o alimento que ele ama não se deixa comer.
Narração: L06 "Ele adorava inhame, mas cozido, o inhame ficava duro e difícil de comer."
Imagem: NOVA B3_inhame_maos.png
Prompt da imagem: Close na altura de uma mesa baixa de madeira: as mãos jovens e marrom-escuras de Oxaguiã, com braceletes de prata lisos, segurando um inhame cozido de casca dura e cortando-o com uma faca simples de cozinha; os pedaços ficam duros e esbranquiçados. No terço de cima, desfocado, o rosto dele de três quartos com ar de dificuldade (sobrancelha franzida, quase um sorriso de quem não desiste). Sem sangue, objetos de cozinha só. Mãos no centro-esquerda (y 800 a 1100). Canto inferior direito: tábua da mesa calma. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png.
Câmera (código): na altura da mesa, empurra: (0,4, 0,6, zoom 1,1) → (0,5, 0,5, zoom 1,35), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: glints na faca e na prata; vapor fino dos pedaços; partículas de luz da janela.
Som: faca na casca (toc, toc), um "hm" sem fala; luz de cozinha, galinhas ao longe.
Continuidade: o mesmo prato de inhame do P3; a mão direita ainda sem a mão de pilão.
Corte: seco.
Regras: faca é utensílio de cozinha; sem violência. Luminoso. Ok.

### P05, Escavar a cova   [L07] · ~39,2 a 45,7 s (estimado)
Intenção: a ideia nasce do trabalho: um tronco, paciência, uma cova funda e redonda.
Narração: L07 "Um dia, o jovem rei escavou um tronco até fazer uma cova funda e redonda."
Imagem: NOVA B4_escava_tronco.png
Prompt da imagem: Quintal ao lado de uma casa de barro de Ejigbô, de manhã. Oxaguiã agachado, de perfil, no centro-esquerda, escavando com uma ferramenta de cavar de cabo curto (enxó de ferro) um tronco grosso de madeira clara em pé; no topo do tronco já se vê uma cova redonda e funda. Lascas de madeira e poeira dourada voando. Expressão concentrada e alegre, rosto entre y 450 e 800, mesmos traje e traços; o escudo redondo de metal branco encostado no tronco ao lado, em repouso (as duas mãos trabalham). Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png.
Câmera (código): lateral, empurra com a cova no centro: (0,4, 0,55, zoom 1,1) → (0,52, 0,5, zoom 1,4), ease in-out, 6,5 s.
Cel: nenhum.
Luz e efeitos: lascas e poeira de madeira em partículas douradas; glints na ferramenta; luz da manhã.
Som: raspar de madeira, batidas ritmadas e abafadas (toc, toc), pássaros.
Continuidade: a casa e o quintal reaparecem no P6 e no P8; Oxaguiã sem a mão de pilão ainda.
Corte: seco.
Regras: ferramenta de trabalho; sem violência. Luminoso. Ok.

### P06, Socar o inhame   [L08] · ~46,0 a 51,7 s (estimado)
Intenção: o clímax alegre: a ideia funcionando, ritmo vivo.
Narração: L08 "Pegou um bastão pesado e começou a socar o inhame cozido lá dentro."
Imagem: NOVA B5_soca_inhame.png
Prompt da imagem: Oxaguiã de pé, de perfil, no centro-esquerda, com um bastão pesado de madeira clara polida (a mão de pilão) erguido nas duas mãos acima do pilão (o tronco escavado) cheio de inhame cozido fumegando, no instante antes de socar; o escudo redondo de metal branco pendurado nas costas. Sorriso curto de quem descobriu algo, corpo inclinado, músculos de atleta. Traço de movimento de anime no ar atrás do bastão. Poeira e vapor dourados. Cabeça entre y 400 e 800. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png.
Câmera (código): lateral, ritmo mais vivo: (0,35, 0,5, zoom 1,15) → (0,6, 0,48, zoom 1,3), ease in-out, 5,7 s; tremida de 4 px a cada soco (3 vezes).
Cel: nenhum.
Luz e efeitos: faíscas douradas e vapor em partículas a cada soco; sweep de luz no bastão; glints.
Som: pof! macio do pilão três vezes, risada curta sem voz articulada, vento.
Continuidade: o pilão escavado no P5, agora cheio; mão de pilão na mão direita (como na folha).
Corte: seco.
Regras: é só comida; sem violência. Luminoso. Ok.

### P07, A massa macia   [L09] · ~52,0 a 57,2 s (estimado)
Intenção: a recompensa sensorial: macia, quente, cheirosa, e que dá para todos.
Narração: L09 "A massa ficou macia, quente e cheirosa, e deu para todos comerem."
Imagem: NOVA B6_massa_pilao.png
Prompt da imagem: Vista de cima do pilão: no fundo da cova redonda, a massa de inhame macia e lisa, amarelo-clara e dourada, com marcas do bastão; vapor dourado subindo em espirais; a ponta da mão de pilão apoiada. Em volta do pilão, a madeira clara e, nas bordas do quadro, algumas mãos pequenas de pessoas do povo se estendendo com pratos de barro simples para receber a comida (gesto cotidiano). Massa no centro-esquerda (y 600 a 1000); canto inferior direito: borda de madeira calma. [ESTILO]. Sem rostos.
Câmera (código): de cima, aproximação: (0,5, 0,5, zoom 1,0) → (0,48, 0,5, zoom 1,5), ease in-out, 5,2 s.
Cel: nenhum.
Luz e efeitos: vapor dourado em espiral (partículas); glow quente; glints na massa.
Som: vapor chiando macio, sino alegre curto; vozes alegres ao longe sem fala.
Continuidade: o mesmo pilão do P1 (o vapor e a madeira clara fecham o círculo).
Corte: seco.
Regras: refeição comum, não oferenda. Luminoso. Ok.

### P08, Cada casa com o seu   [L10, L11] · ~57,6 a 69,2 s (estimado)
Intenção: a invenção se espalha: de um quintal para a cidade toda.
Narração: L10 "Foi o primeiro pilão. O povo aprendeu, e a ideia passou de casa em casa." L11 "Assim, o guerreiro que protegia o povo também aprendeu a alimentá-lo."
Imagem: NOVA B7_povo_pilao.png
Prompt da imagem: Pátio de Ejigbô no fim da tarde, vista de cima levemente inclinada: em cada quintal de casa de barro há um pilão, com pessoas do povo (silhuetas com contorno dourado, em algodão cru, ocre e índigo desbotado) socando e conversando, em grupos de três a cinco, cabeças viradas para o centro. No centro-esquerda da praça, Oxaguiã jovem de pé, sorrindo, com a mão de pilão na mão direita e o escudo redondo de metal branco no braço esquerdo, de branco marfim com debrum azul-claro. Luz de fim de tarde dourada, fios de fumaça, sem escuridão. Cabeça dele entre y 500 e 800. Canto inferior direito: chão da praça calmo. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png; povo → C_homem_barro.png e C_mulher_barro.png (variações vestidas, sem vermelho, sem azul-escuro).
Câmera (código): sobe e abre o plano: (0,5, 0,75, zoom 1,4) → (0,5, 0,4, zoom 1,0), ease in-out, 11,7 s.
Cel: nenhum.
Luz e efeitos: luz de fim de tarde; partículas douradas e fumaça subindo dos quintais; glints; pequenos vapores por pilão em sequência (código).
Som: vários pilões em ritmos diferentes (pof, toc), vozes e risos ao longe, vento.
Continuidade: a cidade do P3 ao entardecer; o pilão do P1 repetido em cada casa.
Corte: seco.
Regras: vida cotidiana, sem rito; luminoso. Ok.

### P09, O jovem e o horizonte   [L12] · ~71,0 a 74,5 s (estimado)
Intenção: o herói sozinho, satisfeito: protegeu e alimentou.
Narração: L12 "A saga da criação continua na Parte 8."
Imagem: NOVA B8_oxaguia_horizonte.png
Prompt da imagem: Oxaguiã de costas e em três quartos, de pé no alto de uma colina, no centro-esquerda, olhando o horizonte dourado ao pôr do sol. Mão de pilão apoiada na vertical na mão direita; escudo redondo de metal branco no braço esquerdo, em repouso. Atrás e abaixo, bem pequena, a cidade de Ejigbô com fumaças finas. Pano branco marfim com debrum azul-claro balançando no vento. Luz dourada e céu rosa e azul-claro, luminoso. Cabeça entre y 450 e 750. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Oxaguiã → C_oxaguia.png.
Câmera (código): recua: (0,5, 0,45, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow dourado do horizonte; panos ao vento (deslocamento senoidal a 12 fps); partículas douradas; fade suave para dourado na cartela.
Som: vento leve, nota longa e quente; silêncio na cartela.
Continuidade: repete a assinatura da série Origens (herói sozinho olhando o horizonte, como no Ep. 11).
Corte: fade para a cartela final.
Regras: sem arma; luminoso, nunca sombrio. Ok.

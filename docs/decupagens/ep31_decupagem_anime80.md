# Decupagem anime80 · Ep. 31, Origens: Oxumaré, a serpente do céu

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep31/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s extra nas pausas longas do roteiro: antes de L03, L07, L11 e L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de água, luz e cor, sem conflito: a chuva é mansa, o lago de Nanã é só água lilás e branca (sem corpo, sem rosto), Olodumarê é só um feixe de luz sem forma e Oxumaré é uma serpente grande, nobre, de olhar calmo e sem presas. A "lama" do roteiro vira barro claro e água lilás-pérola; a "sombra de asas" do fim é uma sombra suave em lilás-pérola num céu ainda dourado, nunca escuridão.

## 1. Ficha do episódio
- Série: Origens: Oxumaré. Título: "Oxumaré, a serpente do céu". Duração estimada: ~80,2 s de fala + 7 s de cartela = ~87,2 s (alvo 1:10 a 1:30), estimada. 162 palavras, 13 falas.
- 7 planos. Os 7 planos são os do roteiro (P1 a P7), um por grupo de falas; as pausas longas do roteiro caem na troca para P2, P4, P6 e P7. O roteiro pede "início com 0,8 s de silêncio": o título entra nesse silêncio.
- Continuidade: Origens ímpar, depois do Ep. 30 (Parte 16, Oxumaré, o arco-íris); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Oxumaré em forma de serpente, de costas e pequena, com a cabeça erguida sobre as nuvens, olhando o horizonte dourado de um reino distante). É a mesma serpente do Ep. 30, a mesma folha; aqui ela só aparece como serpente (a forma humana não é mostrada). Pareia com o Ep. 32 (Parte 17, Oxóssi e o pássaro gigante): o P7 daqui é o gancho (a sombra de asas sobre um reino) e a cartela final fala da Parte 17.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Oxumaré, serpente (P3 em contorno de luz, P4, P5, P6, P7) | `episodios/ep30/anime80/arte/cenarios/C_oxumare.png` (nome previsto; a folha nasce no Ep. 30, conferir com a decupagem dele) | CRIAR FOLHA no Ep. 30 (ficha 4.20 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; baseada em `PERSONAGENS.md` fichas 21 e 22): serpente grande e nobre, escamas lisas em faixas verdes `#2E8B57` e amarelo-ouro `#F2C230`, barriga mais clara, reflexos de arco-íris nas escamas, cabeça elegante e olho calmo e luminoso, SEM presas à mostra, SEM língua dupla agressiva, SEM olho vermelho; nunca ar de cobra do mal nem serpente do Éden. Escala enorme (cósmica). Folha de corpo inteiro enrolado em voltas largas, fundo cinza liso |
| Nanã (P2, P3, só como o lago) | sem folha (ver `ep06/.../C_nana.png` só para a cor) | O lago é a presença dela: água lilás `#9B7DB8` e branca `#F2EEF5`, com um círculo de luz branco-lilás subindo da superfície. SEM corpo, SEM rosto, SEM mãos (decisão do roteiro: não exige modelo) |
Obatalá não aparece. Olodumarê é só luz (feixe dourado `#FFE6A3` e branco no P3). Sem Oyá, Ogum ou outros orixás. Sem povo (o reino do P7 é só uma cidade distante).

## 3. Lista de imagens
Novas (7), em `episodios/ep31/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_ceu_depois_chuva.png | P01 |
| B2_lago_nana.png | P02 |
| B3_feixe_escamas.png | P03 |
| B4_serpente_sobe.png | P04 |
| B5_arcoiris_nasce.png | P05 |
| B6_ponte_terra_ceu.png | P06 |
| B7_horizonte_reino.png | P07 |
Reaproveitadas: nenhuma imagem pronta serve (o lago, a serpente e o céu são novos). Referências de estilo/cenário ligadas se já existirem: `ep30/.../` (arco-íris e a serpente, para manter a mesma cor e o mesmo traço) nos P4 a P7; `ep06/.../` (o lago de Nanã) no P2. Folha a gerar antes das cenas: `C_oxumare.png` (Ep. 30).

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OXUMARÉ," / "A SERPENTE" / "DO CÉU" (branco, 70), nos primeiros 4 s do P1 (a voz só entra depois dos 0,8 s de silêncio).
- Legendas douradas de nome: "Oxumaré" em L03, "Nanã" em L04, "Olodumarê" em L05.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 17" / "SIGA O CANAL". Entra ~0,4 s depois de L13 (a própria L13 não diz o número; a cartela dá o gancho; o roteiro pede a cartela de Origens, sem "NA PARTE").

---

### P01, O céu depois da chuva   [L01, L02] · ~0,0 a 11,2 s (estimado)
Intenção: Abrir com a pergunta: no céu limpo depois da chuva, uma curva de cores quase invisível, e embaixo um lago calmo à espera.
Narração: L01 "Como é que uma serpente foi parar no céu?" L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_ceu_depois_chuva.png
Prompt da imagem: Céu logo depois de uma chuva mansa, ao fim da tarde dourada, plano geral vertical: no alto, nuvens brancas e cinza-pérola de bordas douradas que se abrem, e entre elas, no alto à esquerda, uma curva de cores muito fraca e translúcida (sete faixas pálidas, quase invisível, só uma promessa de arco-íris); mais abaixo as nuvens descem em camadas suaves e, no terço de baixo, um lago largo e calmo de superfície lilás-pérola e branca, de margens de barro claro com juncos, refletindo o céu em dourado; gotas pequenas ainda caindo com brilho. Sem pessoas. Elementos entre y 300 e 1300. Canto inferior direito: água calma. [ESTILO]. Sem personagens.
Câmera (código): desce das nuvens até o lago: (0,45, 0,2, zoom 1,3) → (0,45, 0,75, zoom 1,05), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; gotas de chuva fina em código (partículas prateadas descendo, a 12 fps); glow dourado entre as nuvens; a curva fraca de cores pulsa de leve (aparece e some); glints no lago.
Som: 0,8 s de silêncio, depois chuva mansa que termina, pingos, um sino quando o título entra; nota de mistério e frescor.
Continuidade: o lago do P1 é o lago do P2 visto de longe; a curva fraca é o arco-íris do P5, ainda sem a serpente.
Corte: seco (a pausa longa vem antes de L03).
Regras: só céu, água e luz; sem pessoas; luminoso. Ok.

### P02, O lago de Nanã   [L03, L04] · ~13,0 a 23,3 s (estimado)
Intenção: Mostrar de onde Oxumaré vem: o lago de Nanã, lilás e branco, calmo e antigo, com a presença dela só na água.
Narração: L03 "Numa das versões, vive no mundo um orixá chamado Oxumaré." L04 "Ele é filho de Nanã, a senhora das águas paradas e da lama."
Imagem: NOVA B2_lago_nana.png
Prompt da imagem: Superfície de um lago largo e calmo de águas lilás `#9B7DB8` e branco `#F2EEF5`, vista bem rente à água, ao entardecer dourado, plano médio-aberto vertical: ondas lentas e concêntricas espalhando-se, margens de barro claro e liso com juncos e capim, uma bruma bem leve de pérola rente à água (só um véu fino, nada de neblina espessa); no centro-esquerda, sobre a água, um círculo de luz branco-lilás suave subindo da superfície como a presença de uma avó das águas, SEM corpo, SEM rosto e SEM mãos, só luz e ondas; ao fundo, colinas baixas verde-azuladas e um céu rosa e dourado depois da chuva. Sem pessoas. Luz entre y 500 e 900. Canto inferior direito: água calma. [ESTILO]. Sem personagens. Referência de cor/estilo ligada: `ep06/.../` (lago de Nanã), se existir.
Câmera (código): desliza rente à superfície, da esquerda para a direita: (0,2, 0,62, zoom 1,2) → (0,7, 0,6, zoom 1,2), ease in-out, 10,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Oxumaré" em L03 e "Nanã" em L04; ondas concêntricas em código (anéis lentos, a 12 fps); o círculo de luz lilás pulsa devagar; bruma em camada fina (parallax, sem volumétrico); glints; partículas lilás.
Som: água parada com marolas lentas, um vento suave, grilos e pássaros de fim de tarde; nota grave e acolhedora, quase uma voz de avó sem palavras (só música).
Continuidade: o mesmo lago do P1, agora de perto; é nele que o feixe do P3 vai cair.
Corte: seco.
Regras: Nanã só como lago e luz, sem corpo; sem rito; "lama" mostrada como barro claro; luminoso. Ok.

### P03, O feixe e as escamas   [L05, L06] · ~23,7 a 35,8 s (estimado)
Intenção: A tarefa nasce da luz: um feixe dourado acorda o lago e um fio de água começa a subir.
Narração: L05 "Ele era muito belo, e a luz de Olodumarê lhe deu uma tarefa." L06 "Era levar a água da terra até o céu, para que a chuva voltasse."
Imagem: NOVA B3_feixe_escamas.png
Prompt da imagem: O mesmo lago lilás-pérola visto de cima e de lado, ao entardecer: do alto do quadro desce um feixe largo de luz dourada `#FFE6A3` e branca, sem forma, tocando a água no centro-esquerda; sob a superfície translúcida, no ponto onde o feixe toca, acendem-se escamas verdes `#2E8B57` e douradas `#F2C230` de uma forma longa ainda indefinida; do lago sobe em espiral um fio fino de água brilhante e prateada rumo às nuvens do alto, no centro do quadro; ao redor, juncos e margens de barro claro, gotículas no ar com brilho. Sem pessoas, sem rosto de luz. Feixe e fio entre y 250 e 1400. Canto inferior direito: água calma. [ESTILO]. Olodumarê só como luz, sem figura. Referências ligadas: lago ← B2_lago_nana.png.
Câmera (código): acompanha o fio de água subindo: (0,45, 0,8, zoom 1,2) → (0,5, 0,3, zoom 1,0), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Olodumarê" em L05; o feixe entra em código (máscara de revelação de cima para baixo em 1 s) e pulsa; raios finos (`rays_layer`) em dourado; as escamas acendem por glow verde e dourado sob a água; o fio de água sobe em partículas prateadas; poeira dourada.
Som: uma nota clara e longa quando o feixe desce, água que desperta, um arpejo suave; vento leve no junco.
Continuidade: o lago do P2; o fio de água leva ao P4 (a serpente que sobe).
Corte: seco (a pausa longa vem antes de L07).
Regras: Olodumarê só luz, sem corpo, rosto ou mãos; sem rito; luminoso. Ok.

### P04, A serpente se desenha   [L07, L08] · ~37,5 a 47,4 s (estimado)
Intenção: A metamorfose: uma forma de luz vira a serpente verde e dourada, que ergue a cabeça e sobe sem pressa.
Narração: L07 "Para ir tão longe, ele tomou a forma de uma serpente." L08 "Uma serpente de pele verde e dourada, que sobe sem pressa."
Imagem: NOVA B4_serpente_sobe.png
Prompt da imagem: Contra-plongée (câmera baixa, olhando para cima), ao entardecer dourado: do lago lilás-pérola, embaixo à esquerda, ergue-se uma grande serpente de escamas lisas em faixas verdes `#2E8B57` e amarelo-ouro `#F2C230`, com reflexos de arco-íris, cabeça elegante e olho calmo e luminoso, sem presas à mostra, subindo em curvas lentas e largas rumo às nuvens do alto; na parte de baixo do corpo, perto da água, o contorno ainda se desfaz em partículas de luz dourada, como se a forma tivesse acabado de se desenhar; o fio de água prateado sobe junto ao corpo; céu rosa, dourado e pérola, nuvens de bordas douradas. A cabeça entre y 450 e 800. Canto inferior direito: lago e juncos calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png (Ep. 30). Sem presas, sem olho vermelho, sem ar ameaçador, sem pessoas.
Câmera (código): tilt para cima: (0,4, 0,7, zoom 1,1) → (0,45, 0,35, zoom 1,35), ease in-out, 9,9 s; sem tremida.
Cel: opcional, a serpente recortada (`C_oxumare.png`) subindo devagar com leve balanço de onda a 12 fps, por cima do cenário.
Luz e efeitos: metamorfose em código: partículas douradas e verdes que se condensam no contorno do corpo (de baixo para cima) em L07; glow verde e dourado; brilho que corre pelas escamas (faixa de luz seguindo o corpo); gotas prateadas; poeira dourada.
Som: um som de luz que se junta (varredura suave e brilhante), água escorrendo, depois o deslizar lento e macio do corpo; nota longa que sobe, calma.
Continuidade: a serpente que nasceu do feixe do P3; ela segue subindo no P5.
Corte: seco.
Regras: serpente nobre, sem presas nem olho vermelho; sem ar de mal ou de Éden; luminoso. Ok.

### P05, O arco-íris no lugar do corpo   [L09, L10] · ~47,8 a 57,7 s (estimado)
Intenção: O milagre: a chuva termina, a serpente passa pelas nuvens e o céu se enche de cores onde ela passou.
Narração: L09 "Quando a chuva termina e ele passa, o céu se enche de cores." L10 "É assim, dizem, que a serpente se torna arco-íris."
Imagem: NOVA B5_arcoiris_nasce.png
Prompt da imagem: Panorama vertical do céu depois da chuva, fim de tarde dourado: uma chuva fina e brilhante que acaba de terminar, caindo à esquerda; no alto, entre nuvens de bordas douradas, a cabeça verde e dourada da grande serpente passando devagar, serena, e em lugar do corpo dela, atrás, estende-se um enorme arco-íris de sete faixas nítidas e luminosas (vermelho `#D93A3A`, laranja `#F08A24`, amarelo `#F2C230`, verde `#2E8B57`, azul `#2F7FC1`, anil `#4B4BA8`, violeta `#8B55B8`) que desce curvando até a terra verde e molhada embaixo; gotículas brilhando no ar; um pedaço de lago lilás e colinas ao fundo. Sem pessoas. Cabeça da serpente entre y 350 e 650; arco entre y 300 e 1300. Canto inferior direito: terra e céu calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; lago ← B2_lago_nana.png; arco-íris ← `ep30/.../` (o arco-íris da Parte 16), se existir.
Câmera (código): panorâmica lenta da esquerda para a direita: (0,3, 0,4, zoom 1,15) → (0,65, 0,4, zoom 1,15), ease in-out, 9,9 s; sem tremida.
Cel: opcional, a cabeça da serpente (recorte) avançando devagar da esquerda para a direita; o arco-íris é revelado por máscara atrás dela.
Luz e efeitos: o arco-íris cresce em código (máscara de revelação seguindo a cabeça, em 4 s, a 12 fps); chuva fina em partículas que diminui e some; glow em cada faixa; glints nas gotas; raios de luz dourada entre as nuvens.
Som: a chuva afinando até parar, um arpejo ascendente quando as cores abrem, pássaros voltando; música que abre, calorosa.
Continuidade: a serpente do P4, agora no alto; o arco-íris do P5 é o mesmo que a curva fraca do P1, agora inteiro.
Corte: seco (a pausa longa vem antes de L11).
Regras: só serpente, chuva e luz; sem pessoas; luminoso. Ok.

### P06, A ponte entre a lama e as nuvens   [L11, L12] · ~59,4 a 72,4 s (estimado)
Intenção: Dar o sentido: o arco-íris liga o fundo do lago, embaixo, ao alto das nuvens, e o filho de Nanã é as duas coisas.
Narração: L11 "Por isso, na tradição, ele é ao mesmo tempo da terra e do céu." L12 "E assim o filho de Nanã liga o fundo da lama ao alto das nuvens."
Imagem: NOVA B6_ponte_terra_ceu.png
Prompt da imagem: Vista vertical em grande altura ao entardecer dourado: embaixo, no terço de baixo, o lago lilás-pérola e branco de Nanã com seu círculo de luz suave e margens de barro claro; dali sobe uma enorme curva de arco-íris de sete faixas luminosas, que atravessa o quadro de baixo para cima, ligando o lago às nuvens douradas do alto do quadro; ao longo do arco, bem pequena e translúcida, a serpente verde e dourada repousa como um fio de luz dentro das faixas; gotas de luz sobem e descem pelo arco como numa ponte; céu rosa, dourado e pérola. Sem pessoas. Arco entre y 250 e 1450 (mais fino perto da base). Canto inferior direito: lago e nuvens calmos. [ESTILO]. Referências ligadas: lago ← B2_lago_nana.png; arco ← B5_arcoiris_nasce.png; serpente → C_oxumare.png.
Câmera (código): sobe seguindo a curva do lago às nuvens: (0,35, 0,85, zoom 1,2) → (0,55, 0,2, zoom 1,05), ease in-out, 13,0 s; sem tremida.
Cel: nenhum.
Luz e efeitos: faixa de luz (`sweep`) correndo pelo arco de baixo para cima; partículas douradas subindo e gotas descendo pelo arco; glow suave no círculo do lago; faixas do arco pulsando de leve; glints.
Som: o mesmo arpejo do P5 mais calmo; água no lago e vento nas nuvens ao mesmo tempo (o fundo e o alto juntos); música que cresce e se acomoda.
Continuidade: o arco-íris do P5 inteiro; o lago do P2; liga com o P7 (a serpente erguida, olhando o horizonte).
Corte: seco (a pausa longa vem antes de L13).
Regras: só água, luz e serpente; Nanã só como lago; luminoso. Ok.

### P07, O horizonte do reino   [L13] · ~74,1 a 80,2 s (estimado)
Intenção: A assinatura de Origens: o herói sozinho olhando o horizonte, e no horizonte o gancho: uma sombra de asas se aproximando de um reino.
Narração: L13 "Na saga, um pássaro gigante estava prestes a cobrir o céu de um reino."
Imagem: NOVA B7_horizonte_reino.png
Prompt da imagem: Céu alto ao entardecer dourado, plano geral vertical: no centro-esquerda, em primeiro plano, a grande serpente verde e dourada vista de costas e de lado, pequena na composição, com o pescoço e a cabeça erguidos sobre uma nuvem alta de bordas douradas, olhando serena e atenta para o horizonte à frente, o arco-íris fino e translúcido ainda atrás dela; no horizonte, ao fundo, um reino distante e luminoso: muralhas e telhados altos de barro claro, uma praça pequena, banhado em luz dourada; sobre esse reino, vinda do lado direito do céu, uma enorme sombra suave em forma de asas abertas, lilás-pérola e translúcida, cobrindo só parte do céu (o céu continua claro e dourado ao redor, sem escuridão). Cabeça da serpente entre y 450 e 800; horizonte em y 800. Canto inferior direito: nuvens calmas. [ESTILO]. Referências ligadas: serpente → C_oxumare.png. Sem pessoas em primeiro plano, sem escuridão, sem criatura visível (só a sombra).
Câmera (código): recua devagar abrindo para o horizonte: (0,45, 0,45, zoom 1,3) → (0,5, 0,5, zoom 1,0), ease in-out, 6,1 s; depois cartela.
Cel: nenhum.
Luz e efeitos: a sombra de asas desliza muito devagar da direita para o reino (máscara em lilás-pérola, 40% de opacidade); nuvens em parallax lento; glow dourado no horizonte; partículas douradas; fade suave para dourado na cartela.
Som: vento alto e suave, uma nota longa e interrogativa, um batimento de asas ao longe (grave, uma só vez, sem susto); silêncio na cartela.
Continuidade: a serpente do P4 a P6, agora em repouso e atenta; o reino é o do Ep. 32 (a cidade do rei, antes da festa); abre a Parte 17.
Corte: fade para a cartela final.
Regras: a sombra é só sombra suave, sem criatura, sem escuridão, sem ameaça gráfica; olhando o horizonte, não rezando; luminoso. Ok.

## 5. Notas para o Vinicius
1. A forma humana de Oxumaré não é mostrada (a ficha pede não explicar a alternância de gênero); o episódio fica todo na serpente, com a forma de luz do P4 como a única "mudança".
2. Dependência: `C_oxumare.png` nasce no Ep. 30. Se a decupagem do Ep. 30 usar outro nome ou outra folha para a serpente, trocar o nome aqui; não criar uma segunda folha.
3. A sombra de asas do P7 é o pássaro do Ep. 32, ainda sem aparecer: o roteiro pede "sombra enorme de asas". Mantida suave e perolada para não virar escuridão.

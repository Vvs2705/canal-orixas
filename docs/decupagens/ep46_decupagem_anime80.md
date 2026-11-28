# Decupagem anime80 · Ep. 46, A Criação, Parte 24: O desafio de Olokun e o camaleão

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep46/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Fábula de beleza, não de briga: o "desafio" de Olokun é só orgulho sereno (queixo erguido, braços soltos, panos nos braços), sem raiva, sem gesto agressivo, sem punho. Todo o fundo do mar brilha por luz própria (pérolas, corais, palácio) e pela luz dourada de cima: nunca preto nem sombrio. Olodumarê é SÓ luz dourada `#FFE6A3` e branca (feixe, esfera, partículas): sem corpo, rosto, mãos nem silhueta dentro da luz. Olokun é MULHER, a mesma do Ep. 45 (coroa baixa de prata com contas brancas e azul-profundo, manto azul-profundo `#1C3F78` com forro branco `#F5F5F0`, colar de contas brancas, azul-profundo e pérolas): o manto e a coroa NÃO mudam, só os panos que ela mostra mudam; sem cauda, tridente, tentáculos, sem búzios, sem potes, sem altar, sem pintura branca no corpo. Os panos são tecidos mostrados (caindo do braço e do ombro ou pendurados em arcos), nunca em arranjo de oferenda. O camaleão é pequeno, calmo e simpático, olhos grandes e independentes, sem olho vermelho, sem língua à mostra.

## 1. Ficha do episódio
- Série: A Criação, Parte 24. Título: "O desafio de Olokun e o camaleão". Duração estimada: ~82,5 s de fala + 7 s de cartela = ~89,5 s (alvo 1:10 a 1:30), estimada. 180 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: pareia com o Ep. 45 (Origens: Olokun), que vem antes e cria a folha da Olokun; este reaproveita a folha e o palácio do fundo do mar. Vem depois do Ep. 44 (Parte 23). Mesma série "A Criação" (título "PARTE 24"). O P8 abre o gancho para a Parte 25 (os filhos de Oduduwa partem de Ifé): a luz dourada sobe do mar para a terra.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12', 'L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Olokun (P1, P4, P5, P6, P7, P8) | `episodios/ep45/anime80/arte/cenarios/C_olokun.png` | folha criada no Ep. 45 (CRIAR FOLHA lá); reaproveitada aqui, sem mudar manto, coroa, colar (ficha 4.29: azul-profundo `#1C3F78` e branco `#F5F5F0`, prata) |
| Camaleão (P2 a P7) | `episodios/ep46/anime80/arte/cenarios/C_camaleao.png` | **CRIAR FOLHA** (ficha abaixo e ficha 4.31 do `PERSONAGENS_ANIME80.md`); reaproveitada no Ep. 47 |
| Olodumarê (P2, P8) | sem folha | só luz dourada; nunca corpo, rosto, mãos ou voz desenhada |
| Panos (P4 a P7) | sem folha | azul-real `#2A5DAA` bordado de estrelas-do-mar douradas e pérola; dourado `#D9A441` com bordado fino; coral-rosa `#E07A5F`; verde-água `#3FA796`; violeta `#7A5CA8`; creme-pérola `#F3EEE3` (só tecidos, sem búzios nem contas soltas em arranjo) |

**Camaleão (agẹmọ)** (ficha 4.31 do `PERSONAGENS_ANIME80.md`; base: `PERSONAGENS.md` ficha 31 e 4; sem iconografia pública de culto, é animal de fábula): camaleão pequeno e ágil, de perfil de lado, andar lento e cuidadoso de quem balança de um lado para o outro, olhos grandes cônicos que giram independentes, cauda enrolada em espiral, cabeça com crista discreta, pés em pinça; pele lisa verde-clara `#7DB86A` com sombra cinza-oliva `#8A8F6A` e barriga mais clara; pode ter um leve brilho dourado de recorte. Muda de cor em transição suave (nos planos, cor inteira do pano, mantendo o desenho do bordado). Nunca olho vermelho, língua longa e pegajosa, aspecto repulsivo, mimetizar o corpo de Olokun, ou rosto humano. Prompt da folha: usar o bloco de folha de modelo de `PERSONAGENS_ANIME80.md` seção 1, adaptado: "Folha de modelo: animal inteiro, de perfil (de lado), em pé sobre as quatro patas, cabeça, patas e cauda enrolada dentro do quadro vertical 9:16, ocupando bem a largura, fundo cinza liso #808080 sem cenário e sem sombra no chão, sem texto, sem moldura. Um camaleão pequeno, simpático e calmo, pele lisa verde-clara #7DB86A com sombra cinza-oliva #8A8F6A, barriga clara, olhos grandes e redondos cônicos, cabeça com crista discreta, cauda enrolada em espiral, patas de pinça, boca fechada." + bloco de estilo base.

## 3. Lista de imagens
Novas (7), em `episodios/ep46/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_olokun_degraus.png | P01 |
| B2_luz_dourada_desce.png | P02 |
| B3_camaleao_desce.png | P03 |
| B4_pano_azul.png | P04 |
| B5_pano_dourado.png | P05 |
| B6_panos_cores.png | P06 |
| B7_olokun_camaleao_frente.png | P07 |
Reaproveitadas (1): P08 = REUSO `/mnt/project-files/canal-orixas/episodios/ep45/anime80/arte/cenarios/B3_olokun_palacio.png` (Olokun no trono, palácio de pedra e coral, luz pérola). Folhas a gerar antes das cenas: `C_camaleao.png` (e `C_olokun.png` do Ep. 45).

## 4. Cartelas
- Abertura: "PARTE 24" (dourado, 50) + "O DESAFIO DE OLOKUN" / "E O CAMALEÃO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: nenhuma nova (Olokun e Olodumarê já apresentados); opcional "Olodumarê" em L04.
- Final (do roteiro): "NA PARTE 25" / "OS FILHOS DE ODUDUWA E OS REINOS IORUBÁS" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A rainha desafia   [L01, L02] · ~0,0 a 13,8 s (estimado)
Intenção: Abrir com o orgulho sereno de Olokun: rica, bela e tão segura que decide medir-se com a própria luz do céu.
Narração: L01 "Olokun era tão rica e tão bela que um dia resolveu desafiar o próprio Olodumarê." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_olokun_degraus.png
Prompt da imagem: Plano vertical, câmera baixa olhando um pouco para cima, no grande palácio do fundo do mar feito de pedra clara e coral rosa e laranja, colunas curvas cobertas de pérolas, arcos de algas douradas, água azul-petróleo luminosa em volta, luz pérola e dourada vinda das próprias pérolas e corais, peixes dourados passeando, bolhas; no centro-esquerda, de pé no alto dos largos degraus de pedra clara, de frente para o espectador, Olokun: mulher madura e majestosa, pele marrom-escura com brilho cobre, rosto sereno e seguro, queixo levemente erguido, tranças longas presas, coroa baixa de prata em rede de contas brancas e azul-profundo com franja curta de contas brancas, manto pesado azul-profundo `#1C3F78` com forro branco `#F5F5F0` ondulando na corrente, colar de contas brancas, azul-profundo e pérolas, braços soltos ao lado do corpo, descalça; nos degraus e ao lado dela, tesouros brilhando (pérolas em ostras abertas, coral, ouro velho). Olokun entre y 450 e 1350, rosto entre y 450 e 750. Canto inferior direito: degraus e areia clara calmos. [ESTILO]. Referências ligadas: Olokun → `episodios/ep45/anime80/arte/cenarios/C_olokun.png`; cenário ← ep45 `B3_olokun_palacio.png`. Sem tridente, sem cauda, sem búzios, sem pote, sem altar, sem preto.
Câmera (código): sobe devagar dos degraus ao rosto: (0,45, 0,75, zoom 1,1) → (0,45, 0,40, zoom 1,35), ease in-out, ~13,8 s; sem tremida.
Cel: opcional: Olokun (recorte `C_olokun.png`) com o manto ondulando a 12 fps.
Luz e efeitos: título de abertura nos primeiros 4 s; glow pérola nas riquezas pulsando devagar; bolhas subindo; feixes de luz pérola; peixes cruzando em partículas; glints nas pérolas.
Som: mar profundo e calmo, nota grave longa e sinos de água suaves; um sino grave quando o título entra; música majestosa e de mistério.
Continuidade: mesma Olokun, manto e coroa do Ep. 45 (não mudam até o fim); leva ao P2 (a luz do alto).
Corte: fusão curta para o alto da água.
Regras: sem raiva, sem gesto agressivo; luminoso. Ok.

### P02, A luz não responde   [L03, L04] · ~14,2 a 25,8 s (estimado)
Intenção: Olodumarê é só luz: uma coluna dourada desce, calma, e o único mensageiro é um camaleão minúsculo.
Narração: L03 "Numa das versões, o desafio era sobre quem tinha os panos mais bonitos." L04 "Olodumarê, que é só luz, não respondeu. Mandou o camaleão, pequeno e calmo."
Imagem: NOVA B2_luz_dourada_desce.png
Prompt da imagem: Plano aberto vertical dentro do mar luminoso: no alto, a superfície como um teto de luz dourada, de onde desce uma grande coluna de luz dourada `#FFE6A3` e branca, larga e suave, em feixes que se abrem, atravessando a água azul-turquesa e azul-petróleo até o fundo; a luz é só luz, sem forma, sem silhueta, sem rosto, sem mão; no pé da coluna, sobre uma rocha de coral clara no centro-esquerda, um camaleão minúsculo, verde-claro, de perfil, calmo e parado, banhado pela luz dourada; bem ao fundo, embaixo e difuso, o brilho pérola do palácio de Olokun; bolhas e partículas douradas subindo, peixes prateados. Coluna de luz em x 350 a 650; camaleão em y 950 a 1100, x 250 a 450. Canto inferior direito: água e areia calmas. [ESTILO]. Referências ligadas: camaleão → `C_camaleao.png` (pequeno). Sem Olodumarê em corpo, sem olhos, sem mãos na luz, sem preto.
Câmera (código): desce acompanhando a luz: (0,5, 0,15, zoom 1,0) → (0,40, 0,80, zoom 1,3), ease in-out, ~11,7 s; sem tremida.
Cel: opcional: camaleão (recorte `C_camaleao.png`) parado, só olhos girando.
Luz e efeitos: a coluna de luz pulsa devagar (glow dourado); partículas douradas descendo; bolhas; sweep de luz; sem forma dentro da luz.
Som: mar suave, um acorde de luz alto e calmo (sem voz) ao "não respondeu"; um sininho de água ao "camaleão"; música serena.
Continuidade: a luz vem do alto do mar do P1; o camaleão é o da folha e desce no P3; leva ao P3.
Corte: seco.
Regras: Olodumarê só luz, sem corpo, rosto, mãos ou voz; luminoso. Ok.

### P03, Um passo de cada vez   [L05] · ~26,2 a 32,3 s (estimado)
Intenção: A calma do camaleão contra o orgulho: um passo, depois outro, descendo ao reino dela.
Narração: L05 "O camaleão desceu devagar até o fundo do mar, um passo de cada vez."
Imagem: NOVA B3_camaleao_desce.png
Prompt da imagem: Câmera baixa, de lado, rente ao chão do fundo do mar: um camaleão pequeno, verde-claro `#7DB86A`, de perfil, caminha devagar sobre areia clara com uma pegada fresca atrás, uma pata levantada no meio do passo, cauda enrolada, olhos grandes girando; em volta, pedras claras, coral rosa e laranja, algas douradas ondulando, pequenas bolhas; do alto cai um filete fino de luz dourada que o acompanha; ao fundo, difuso e luminoso, o palácio pérola de Olokun com colunas de coral. Camaleão entre x 120 e 520, y 850 a 1150. Canto inferior direito: areia lisa calma. [ESTILO]. Referências ligadas: camaleão → `C_camaleao.png`; cenário ← B2_luz_dourada_desce.png. Sem monstro, sem olho vermelho, sem língua, sem preto.
Câmera (código): acompanha o passo para a direita, rente ao chão: (0,30, 0,62, zoom 1,2) → (0,55, 0,60, zoom 1,3), ease in-out, ~6,1 s; sem tremida.
Cel: CEL `C_camaleao.png`, pé em (300, 1100) até (480, 1100), altura 280 px, balanço lento a 12 fps (sobe e desce 6 px a cada passo).
Luz e efeitos: filete de luz dourada em partículas; poeira de areia nos passos; bolhas; glints no coral.
Som: passos leves e lentos na areia (um a cada ~0,8 s), bolhas, um sino de água muito suave; música calma e curiosa.
Continuidade: o camaleão do P2, agora no fundo do mar; o palácio ao fundo é o dos P1 e P8; leva ao P4 (primeiro dia).
Corte: seco.
Regras: animal pequeno e calmo; luminoso. Ok.

### P04, O pano azul   [L06, L07] · ~32,6 a 44,3 s (estimado)
Intenção: Primeiro dia: a beleza do pano azul de Olokun e a calma do camaleão, azul igual, sem perder um fio.
Narração: L06 "No primeiro dia, Olokun apareceu com um pano azul, bordado de pequenas estrelas do mar." L07 "O camaleão ficou azul também, sem perder uma linha do bordado."
Imagem: NOVA B4_pano_azul.png
Prompt da imagem: Plano duplo vertical no salão do palácio de pedra clara e coral, luz pérola e dourada: à esquerda, de pé e em três quartos, Olokun (mulher madura, majestosa, pele marrom-escura com brilho cobre, rosto sereno e orgulhoso, tranças presas, coroa baixa de prata com contas brancas e azul-profundo, manto azul-profundo com forro branco, colar de contas brancas e azul-profundo), com um pano azul-real `#2A5DAA` bordado de pequenas estrelas-do-mar douradas e pérola caindo do seu braço direito e do ombro até o chão, as duas mãos segurando o pano com calma, braços ao lado do corpo; à direita, sobre uma rocha alta de coral, o camaleão pequeno e totalmente azul-real com os mesmos bordados de estrelas-do-mar desenhados na pele, de perfil, olhando para ela; peixes dourados e bolhas ao fundo. Olokun entre x 60 e 500, y 450 a 1350, rosto y 450 a 750; camaleão em x 480 a 700, y 900 a 1100. Canto inferior direito: chão de areia clara calmo. [ESTILO]. Referências ligadas: Olokun → `C_olokun.png`; camaleão → `C_camaleao.png` (só o desenho, cor trocada para azul-real). Sem búzios, sem oferenda, sem pote, sem preto.
Câmera (código): desliza da Olokun para o camaleão: (0,30, 0,60, zoom 1,2) → (0,60, 0,60, zoom 1,2), ease in-out, ~11,7 s; sem tremida.
Cel: opcional: Olokun (recorte) com o manto e o pano ondulando; camaleão (recorte) com mudança de cor em código, de verde para azul-real em 1 s (hue shift) quando entra L07.
Luz e efeitos: glow azul suave em volta do pano e do camaleão em L07; glints dourados nos bordados; bolhas.
Som: tecido pesado roçando, bolhas, sino de água; um acorde suave e brilhante quando o camaleão muda de cor; música alegre e elegante.
Continuidade: Olokun do P1 (manto e coroa iguais), camaleão do P3; leva ao P5 (segundo dia).
Corte: seco.
Regras: pano só como tecido mostrado, sem arranjo de oferenda; luminoso. Ok.

### P05, O pano dourado   [L08] · ~44,6 a 50,3 s (estimado)
Intenção: Segundo dia: o brilho dourado do pano e a resposta imediata, em ouro, do camaleão.
Narração: L08 "No segundo dia, Olokun trouxe um pano dourado, e o camaleão brilhou dourado."
Imagem: NOVA B5_pano_dourado.png
Prompt da imagem: Close dos dois, plano vertical, no palácio luminoso de coral e pérolas: à esquerda, Olokun em meio-corpo e três quartos, rosto sereno e confiante e um pequeno sorriso, tranças presas, coroa baixa de prata com contas brancas e azul-profundo, manto azul-profundo com forro branco, colar de contas brancas e azul-profundo, com um pano dourado `#D9A441` de bordado fino em volta dos ombros e caindo do braço, brilhando; à direita, sobre uma rocha clara de coral, o camaleão todo dourado, com o mesmo brilho e o mesmo bordado fino na pele, olhos grandes voltados para ela; luz dourada de recorte nos dois, bolhas e faíscas douradas. Rosto de Olokun entre x 100 e 450, y 400 a 750; camaleão em x 450 a 700, y 800 a 1000. Canto inferior direito: água e areia calmas. [ESTILO]. Referências ligadas: Olokun → `C_olokun.png`; camaleão → `C_camaleao.png` (cor trocada para dourado). Sem búzios, sem oferenda, sem preto.
Câmera (código): empurra devagar para os dois: (0,40, 0,50, zoom 1,1) → (0,50, 0,45, zoom 1,35), ease in-out, ~5,7 s; sem tremida.
Cel: opcional: camaleão (recorte) com hue shift de azul para dourado em 0,8 s no começo.
Luz e efeitos: brilho dourado pulsando no pano e no camaleão; faíscas e partículas douradas; sweep de luz; bolhas.
Som: tecido, um acorde dourado crescente na mudança de cor; música animada e luminosa.
Continuidade: mesma Olokun do P4; o camaleão dourado leva ao P6 (vários dias, várias cores).
Corte: seco (ou corte com flash branco curto, 2 quadros).
Regras: luminoso. Ok.

### P06, Dia após dia   [L09] · ~50,6 a 57,1 s (estimado)
Intenção: O ritmo da disputa: cada dia um pano novo, cada dia o mesmo espelho, as cores girando.
Narração: L09 "Dia após dia, Olokun trocava de pano, e dia após dia o camaleão o copiava."
Imagem: NOVA B6_panos_cores.png
Prompt da imagem: Plano vertical no salão luminoso de pedra clara e coral: em arcos de pedra, pendurados e caindo em longas cascatas, panos de várias cores vivas e bem separadas, bordados finos: coral-rosa `#E07A5F`, verde-água `#3FA796`, violeta `#7A5CA8`, creme-pérola `#F3EEE3`, ao lado do azul-real e do dourado dos dias anteriores; no centro-direita, sobre uma rocha clara de coral, o camaleão pequeno com a pele em faixas suaves de todas essas cores se misturando, de perfil, olhando para os panos; à esquerda, em primeiro plano e por cima do ombro, Olokun de três quartos, rosto sereno, com mais um pano rosa no braço, manto azul-profundo com forro branco e coroa baixa de prata com contas brancas e azul-profundo; bolhas e peixes dourados. Camaleão em x 450 a 700, y 800 a 1000; panos entre y 450 e 1150. Canto inferior direito: chão de areia clara calmo. [ESTILO]. Referências ligadas: Olokun → `C_olokun.png`; camaleão → `C_camaleao.png` (cores variadas). Sem búzios, sem oferenda, sem pote, sem preto.
Câmera (código): quatro movimentos rápidos de ~1,3 s sobre a mesma imagem, um por pano: (0,25, 0,40, zoom 1,4) → (0,70, 0,40, zoom 1,4), depois (0,70, 0,65) e (0,35, 0,65); em cada corte o camaleão (cel) muda de cor por hue shift em 0,3 s; ~5,5 s ao todo.
Cel: camaleão (recorte `C_camaleao.png`) com hue shift ciclando coral → verde-água → violeta → creme.
Luz e efeitos: flash branco curto (2 quadros) entre os quatro cortes; glints nos bordados; bolhas; poeira dourada.
Som: tecidos passando, um sininho a cada troca de cor (quatro notas subindo), bolhas; música rítmica e viva.
Continuidade: as cores dos panos nascem aqui e voltam no P7 (pilha de panos); leva ao P7.
Corte: seco.
Regras: montagem só de panos e cores; luminoso. Ok.

### P07, Sem mais nenhum pano   [L10, L11] · ~57,5 a 68,7 s (estimado)
Intenção: A virada: Olokun de mãos vazias, cabeça inclinada, entendendo que o mensageiro da luz traz todas as cores.
Narração: L10 "Até que Olokun já não tinha mais nenhum pano novo para mostrar." L11 "Então entendeu que o mensageiro da luz trazia todas as cores do mundo."
Imagem: NOVA B7_olokun_camaleao_frente.png
Prompt da imagem: Plano médio vertical, no salão luminoso de pedra clara e coral: no centro-esquerda, Olokun sentada num banco largo de pedra e coral, de frente, as mãos vazias pousadas nos joelhos, a cabeça levemente inclinada, o rosto sereno e pensativo passando a compreensão, quase um sorriso; manto azul-profundo com forro branco, coroa baixa de prata com contas brancas e azul-profundo, colar de contas brancas e azul-profundo; no chão, a seus pés, uma pilha de panos dobrados e coloridos (azul, dourado, coral, verde-água, violeta, creme); à sua frente, sobre uma pedra baixa de coral, o camaleão de pele multicolorida em manchas suaves, de frente para ela, olhos grandes girando, em paz; luz dourada que desce do alto sobre os dois, bolhas e peixes dourados. Rosto de Olokun entre x 150 e 500, y 450 a 750; camaleão em x 480 a 700, y 950 a 1100. Canto inferior direito: chão claro calmo. [ESTILO]. Referências ligadas: Olokun → `C_olokun.png`; camaleão → `C_camaleao.png`. Sem búzios, sem oferenda (os panos são só tecido dobrado no chão), sem pote, sem preto.
Câmera (código): aproxima devagar: (0,45, 0,60, zoom 1,1) → (0,45, 0,50, zoom 1,4), ease in-out, ~11,2 s; sem tremida.
Cel: opcional: Olokun (recorte) respirando devagar; camaleão (recorte) com cores girando suaves.
Luz e efeitos: feixe dourado descendo e pulsando; partículas; glints nos panos; bolhas; as cores do camaleão em fade lento.
Som: o mar calmo, uma nota longa e serena; silêncio breve ao "nenhum pano novo"; um acorde de compreensão em L11; música terna.
Continuidade: mesma Olokun, agora sentada; os panos do P6 estão dobrados aos pés dela; leva ao P8.
Corte: seco.
Regras: sem rito (mãos pousadas nos joelhos, olhar no camaleão); luminoso. Ok.

### P08, A paz de Olokun, e Ifé cresce   [L12, L13] · ~69,1 a 82,5 s (estimado)
Intenção: Olokun em paz com o seu lugar; e a luz dourada que sobe do mar para a terra abre o gancho da Parte 25.
Narração: L12 "Olokun desistiu do desafio e voltou para as profundezas, em paz com o seu lugar." L13 "Mas a terra de Ifé crescia, e logo os filhos de Oduduwa partiriam para longe."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep45/anime80/arte/cenarios/B3_olokun_palacio.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: salão de palácio de pedra clara e coral no fundo do mar, luz pérola e dourada, Olokun majestosa sentada no trono alto de pedra e coral, manto azul-profundo, coroa baixa de prata com contas brancas e azul-profundo, mãos nos braços do trono, canto inferior direito calmo.)
Câmera (código): recua e sobe devagar do trono ao teto de luz: (0,40, 0,55, zoom 1,3) → (0,50, 0,20, zoom 1,0), ease in-out, ~13,4 s; depois cartela.
Cel: opcional: Olokun (recorte) respirando, o manto ondulando.
Luz e efeitos: uma coluna de luz dourada sobe do trono até a superfície em L13 (a "terra de Ifé" lá em cima), pulsando; bolhas subindo; glints; fade suave para dourado na cartela.
Som: mar calmo e pleno; nota grave majestosa e depois uma nota clara que sobe em L13 (mistério e esperança); silêncio na cartela.
Continuidade: Olokun do P7 de volta ao trono do Ep. 45 (P3); a luz que sobe leva à Parte 25 (Ifé e os filhos de Oduduwa).
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Olokun mantém o manto e a coroa do Ep. 45 em todos os planos; só os panos mudam. As cores dos panos são escolha de roteiro (o roteiro só fixa azul bordado e dourado); nenhuma é cor de culto.
2. O desafio e a "derrota" são suaves: ninguém vence com grito ou golpe; ela entende e volta em paz.
3. O camaleão é animal de fábula, sem culto; a folha dele (CRIAR FOLHA) vem de `PERSONAGENS.md` fichas 4 e 31, cor base verde-clara (a ficha dá `#7DB86A` e `#8A8F6A`).
4. P8 reaproveita a imagem do trono do Ep. 45; se o dono preferir, vale uma imagem nova de "mar calmo visto de baixo" (8ª nova).

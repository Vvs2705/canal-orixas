# Decupagem anime80 · Ep. 54, Nações, Parte 3: Kaiala, a senhora do mar

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep54/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas pausas longas do roteiro, 0,8 s de silêncio no início); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Esta é a versão Angola do mar de Iemanjá (Ep. 24 e 25) e uma APRESENTAÇÃO da inquice, não um itã: não há personagem em ação, só o mar, a luz e a presença dela. Traduções do roteiro: o "luar" e a "noite" do P3 e do P8 viram luz pérola de fim de tarde (lua pálida num céu lilás e dourado, mar prata e pérola), nunca preto; as "silhuetas" são recortes com luz de borda, nunca sombra fechada. Kaiala SEM rosto, SEM sereia, SEM cauda, SEM manto de santa (sem Nossa Senhora dos Navegantes). Sem rito, sem oferenda, sem barquinho com flores, sem festa de janeiro, sem pessoas no mar. A caravela do P7 é só um navio pequeno e distante, sem gente e sem violência.

## 1. Ficha do episódio
- Série: Nações, Parte 3. Título: "Kaiala, a senhora do mar". Duração estimada: ~79,2 s de fala (inclui 0,8 s de silêncio inicial) + 7 s de cartela = ~86 s (alvo 1:10 a 1:30), estimada. 161 palavras contadas pela decupagem (o roteiro diz 156; a diferença é de contagem), 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas (1,4 s) nas trocas para P2, P5, P7 e antes da L13, como no roteiro.
- Continuidade: segue o Ep. 53 (Parte 2, Dan), cujo P8 mostra o mar do gancho; este episódio é o contraponto dos Ep. 24 e 25 (Iemanjá), cujo mar azul-claro aparece só como referência. O P8 abre o gancho da Parte 4 (Tempo, Ep. 55): a árvore na costa.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Kaiala (P3, silhueta de luz e água, sem rosto; P2 e P4 só como brilho) | `episodios/ep54/anime80/arte/cenarios/C_kaiala.png` | CRIAR FOLHA (ficha abaixo) |
| Iemanjá (só citada em L06) | `ep24/anime80/arte/cenarios/C_iemanja.png` | não aparece em imagem; só referência de cor |
Mar, ondas, espuma, costa, linha de luz, luzes pequenas, caravela e árvore são cenário, sem folha. Sem figurantes, sem Olodumarê, sem Nzambi.

**Kaiala (inquice do mar na nação Angola)**, ficha 4.36 do `PERSONAGENS_ANIME80.md`; base na referência pública da nação (Kaiala é aproximada de Iemanjá, "sem torná-las iguais") e em `PERSONAGENS_ANIME80.md` 4.16 só para cor e adorno. Regra do dono aplicada: cor pública da inquice (azul-claro, branco, prata e cristal), nunca a paleta do canal; a proposta do roteiro (azul-profundo `#2A6FA6` e branco-espuma `#F4F8FB`) fica só para o MAR, não para o figurino. Como o roteiro pede "presença no mar, silhueta de luz e água, sem rosto", a folha é a de uma figura feita de água e luz:
- Figura: mulher alta e majestosa, de corpo cheio de mãe, feita de água translúcida e luz pérola e branco-espuma, contornos finos de luz prateada; rosto SEM traços (só luz suave, sem olhos, sem boca, sem nariz).
- Adê (só contorno): coroa de prata com chorão de fios finos de contas azul-claro e cristal (franja de linhas de luz, translúcida, caindo até o nariz; não é véu fechado).
- Roupa: vestido longo leve branco `#FFFFFF` de água e luz, com pano amplo azul-claro `#8FC3E6` amarrado na cintura que cai atrás e se desfaz em ondas na borda de baixo (sem pernas definidas, SEM cauda de peixe, sem sereia); fio longo de contas azul-claro e cristal, braceletes de prata (contorno de luz).
- Ferramenta: nenhuma (sem abebé nesta figura; mãos soltas, uma sobre a outra junto à cintura).
- Postura: ereta, serena, os braços recolhidos; olhando o mar, de frente em três quartos.
- NUNCA: rosto desenhado, cauda de peixe, sereia, manto azul de santa com coroa de estrelas, criança no colo, rosa branca, barquinho de oferenda, pele clara (a luz é translúcida, não pele clara), imagem de Iemanjá do Ketu.
- Prompt da folha (ligar `C1_recebendo.png` só como traço e luz, não usar como referência de personagem nem de figurino; ligar `C_iemanja.png` só para cor e adorno do adê):
```
Folha de modelo: corpo inteiro, de frente a três quartos, em pé, cabeça e base inteiras dentro do quadro vertical 9:16, figura centralizada ocupando quase toda a altura, fundo cinza liso #808080 sem cenário e sem sombra no chão, sem texto, sem letras, sem moldura. Kaiala, presença do mar: uma mulher alta e majestosa, de corpo cheio de mãe, feita de água translúcida e luz pérola e branco-espuma, com contornos finos de luz prateada; o rosto é só luz suave, sem olhos, sem boca, sem nariz. Coroa de prata com um chorão de fios finos de contas azul-claro e cristal, em linhas de luz translúcidas; vestido longo e leve branco, pano amplo azul-claro #8FC3E6 amarrado na cintura que cai atrás e se desfaz em ondas na borda de baixo, fio longo de contas azul-claro e cristal, braceletes de prata em contorno de luz; as mãos soltas, uma sobre a outra junto à cintura. Sem cauda de peixe, sem sereia, sem manto de santa, sem coroa de estrelas, sem abebé. Estilo anime de TV dos anos 80, cel shading: cores chapadas com sombras em blocos nítidos de lilás suave, traço limpo com contorno marrom-escuro fino, paleta quente e luminosa, luz dourada de recorte nas bordas do corpo e do pano, visual luminoso e digno, nunca sombrio.
```

## 3. Lista de imagens
Novas (7), em `episodios/ep54/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_mar_amanhecer.png | P01 |
| B2_ondas_largas.png | P02 (e P04) |
| B3_kaiala_silhueta.png | P03 |
| B5_calunga_circulo.png | P05 |
| B6_linha_dois_mundos.png | P06 |
| B7_caravela_por_do_sol.png | P07 |
| B8_mar_perola_arvore.png | P08 |
Reaproveitada (1): P04 = REUSO da própria `B2_ondas_largas.png` (mesma imagem do P2, com enquadramento mais aberto e brilhos de contas de luz em código). Referências de cenário ligadas: `ep01/.../B1_orum_mar.png` (a luz do mar calmo) no P1; `ep24/.../B2_iemanja_mar.png` e `ep25/.../B8_iemanja_mar.png` só para ver a diferença de cor (aqui o mar é azul-profundo, não azul-claro). Folha a gerar antes das cenas: `C_kaiala.png`.

## 4. Cartelas
- Abertura: "NAÇÕES · PARTE 3" (dourado, 50) + "KAIALA," / "A SENHORA" / "DO MAR" (branco, 70), nos primeiros 4 s do P1 (entra no 0,8 s de silêncio).
- Legendas douradas de nome: "Kaiala" em L04; "Iemanjá" em L06; "Calunga" em L08.
- Final: "NA PARTE 4" / "TEMPO, O SENHOR DAS ÁRVORES" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, O mar é uma linha entre dois mundos   [L01, L02] · ~0,8 a 13,3 s (estimado)
Intenção: Abrir com a imensidão do mar ao amanhecer como fronteira, e dizer de que povo vem a história.
Narração: L01 "Para alguns povos da África Central, o mar era uma linha entre dois mundos." L02 "Essa história vem do povo banto, e é contada na nação Angola do candomblé."
Imagem: NOVA B1_mar_amanhecer.png
Prompt da imagem: Mar aberto ao amanhecer, plano geral vertical: água azul-profundo luminoso `#2A6FA6` com ondas longas e lisas e espuma branco-espuma `#F4F8FB`, uma linha reta de luz dourada e pérola no horizonte (em y 700) onde o céu encontra o mar, céu em degradê de rosa, dourado e azul-claro com nuvens suaves e a luz do sol nascendo; um caminho de brilho dourado sobre a água vindo do horizonte até perto do quadro; sem terra, sem barco, sem gente, sem ave grande. Horizonte em y 700. Canto inferior direito: mar calmo. [ESTILO]. Referência de luz ← ep01 B1_orum_mar.png. Sem pessoa, sem barco, sem preto.
Câmera (código): avança sobre a água em direção ao horizonte: (0,5, 0,75, zoom 1,0) → (0,5, 0,5, zoom 1,3), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título nos primeiros 4 s; `sweep` de luz dourada percorrendo a água; glints; ondas em seno leve; névoa fina de pérola rente à água.
Som: mar largo e calmo, ondas longas, vento fino, um sino grave quando o título entra; música de mistério e respeito.
Continuidade: abre o episódio; o mar do gancho do Ep. 53, agora azul-profundo; leva ao P2 (a água se abre).
Corte: seco, depois da pausa longa de 1,4 s (antes da L03).
Regras: sem gente; luminoso. Ok.

### P02, O mar se abre   [L03, L04] · ~14,7 a 22,9 s (estimado)
Intenção: Dizer o nome da nação e da inquice: lá se dizem inquices, e uma delas é Kaiala.
Narração: L03 "Lá, as divindades não se chamam orixás, e sim inquices." L04 "Uma delas é Kaiala, a senhora do mar."
Imagem: NOVA B2_ondas_largas.png
Prompt da imagem: Câmera baixa, rente à água, plano vertical: ondas largas e altas de azul-profundo `#2A6FA6` com a luz do sol baixo atravessando a água translúcida e criando faixas de verde-azulado e turquesa por dentro das ondas; espuma branco-espuma nas cristas; no fundo, a linha do horizonte dourada e rosa em y 650; gotas de água brilhando no ar e pérolas de luz na espuma; sem barco, sem gente, sem costa. Ondas entre y 450 e 1300; horizonte em y 650. Canto inferior direito: água calma. [ESTILO]. Sem pessoa, sem sereia, sem preto, sem tempestade.
Câmera (código): desliza rente à água para a frente e sobe um pouco: (0,5, 0,78, zoom 1,2) → (0,5, 0,55, zoom 1,4), ease in-out, 8,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Kaiala" em L04; ondas em seno; glints; gotas em `particles` subindo e caindo; brilho prateado sutil na água em L04.
Som: ondas largas quebrando em câmera baixa, espuma; música de maravilha.
Continuidade: o mar do P1; a mesma imagem volta no P4; leva ao P3 (a espuma e a presença).
Corte: seco.
Regras: sem gente; luminoso. Ok.

### P03, A presença no mar   [L05, L06] · ~23,3 a 36,6 s (estimado)
Intenção: O nome que quer dizer oceano, e a aproximação (sem igualar) com Iemanjá: uma presença de luz e água, sem rosto.
Narração: L05 "O nome vem do quicongo e quer dizer oceano, o vasto mar." L06 "O canal já contou Iemanjá na versão iorubá; aqui, a nação Angola aproxima as duas, sem torná-las iguais."
Imagem: NOVA B3_kaiala_silhueta.png
Prompt da imagem: Fim de tarde lilás e dourado, hora de luz pérola, plano vertical: em primeiro plano embaixo, close da espuma branco-espuma e da água azul-profundo `#2A6FA6` com uma lua pálida e grande de pérola refletida em fios de prata sobre as ondas; do mar, no centro-esquerda, ergue-se uma presença: uma mulher alta e majestosa feita de água translúcida e luz pérola e branco-espuma, da cintura para cima, de frente, sem rosto (só luz suave onde estaria o rosto), coroa de prata com chorão de fios finos de contas azul-claro e cristal em linhas de luz, vestido de água branco, pano amplo azul-claro `#8FC3E6` que se desfaz em ondas na borda de baixo, mãos recolhidas uma sobre a outra junto à cintura; ela é translúcida, o mar e o céu aparecem através do corpo; a lua pálida no céu lilás atrás dela. Cabeça entre y 400 e 650; corpo entre y 400 e 1100. Canto inferior direito: água e espuma calmas. [ESTILO]. Referências ligadas: figura → C_kaiala.png. Sem rosto, sem cauda de peixe, sem sereia, sem manto de santa, sem preto, sem gente.
Câmera (código): sobe do mar até a presença: (0,45, 0,8, zoom 1,1) → (0,42, 0,45, zoom 1,4), ease in-out, 13,4 s; sem tremida.
Cel: opcional, `C_kaiala.png` em transparência de 70%, `glow_at` pérola em volta, subindo devagar do mar a 12 fps e se mantendo.
Luz e efeitos: legenda dourada "Iemanjá" em L06; o pano em seno; glints de prata na espuma; partículas de água subindo da figura; o halo pérola respira.
Som: ondas suaves, um sino de água, um acorde grave muito baixo de ambiente (sem voz, sem canto); música de reverência.
Continuidade: o mar do P1 e P2, agora ao fim de tarde (a luz muda com o tempo); leva ao P4.
Corte: seco.
Regras: Kaiala sem rosto; sem sereia; luminoso. Ok.

### P04, A generosa divindade das águas   [L07] · ~37,0 a 41,8 s (estimado)
Intenção: Acalmar e acolher: o mar como generosidade, com brilhos como contas de luz.
Narração: L07 "Quem a cultua a descreve como uma divindade generosa das águas."
Imagem: REUSO da própria B2_ondas_largas.png (mesma do P2)
Prompt da imagem: (reuso, não gerar de novo; mesma imagem do P2, com enquadramento mais aberto).
Câmera (código): recua devagar para o plano aberto: (0,5, 0,5, zoom 1,4) → (0,5, 0,6, zoom 1,0), ease in-out, 4,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: `particles` de pontos de luz azul-claro, branco e cristal (contas de luz) subindo da água em fios curtos; glints em onda; `sweep` suave de prata.
Som: ondas calmas, um acorde quente e longo; música acolhedora.
Continuidade: o mar do P2; leva ao P5 (visão do alto).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem gente; luminoso. Ok.

### P05, O círculo e a linha d'água   [L08, L09] · ~43,2 a 54,8 s (estimado)
Intenção: O grande mar e a ideia bacongo do mundo: um círculo cortado por uma linha de água.
Narração: L08 "Para os bantos, o grande mar também se chama Calunga." L09 "No pensamento do povo bacongo, o mundo é um círculo cortado por uma linha de água."
Imagem: NOVA B5_calunga_circulo.png
Prompt da imagem: Vista de grande altura, de cima para baixo, em luz dourada de fim de tarde, plano vertical: um grande oceano azul-profundo luminoso `#2A6FA6` em forma de círculo perfeito, cercado por uma costa de praia clara, mata verde e colinas douradas; uma única linha reta de luz dourada e branca cruza o círculo de lado a lado, como um caminho de sol sobre a água, dividindo-o em duas metades (a de cima mais clara, a de baixo mais funda); ondas e espuma desenhadas em arcos finos; é uma paisagem, não um desenho no chão; sem cruzes, sem símbolos, sem figuras, sem barco. Círculo entre x 80 e 1000, y 450 e 1330; linha em y 890. Canto inferior direito: mar calmo. [ESTILO]. Sem pessoa, sem desenho ritual, sem símbolo riscado, sem preto.
Câmera (código): órbita aproximada em pan e zoom: (0,35, 0,5, zoom 1,1) → (0,65, 0,55, zoom 1,35), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Calunga" em L08; `sweep` dourado correndo ao longo da linha de luz em L09; ondas em seno; glints; névoa fina de pérola nas bordas.
Som: vento alto e largo, mar distante; uma nota longa e grave de profundidade; música de maravilha.
Continuidade: o mar visto de longe; a linha de luz leva ao P6 (os dois mundos).
Corte: seco.
Regras: sem rito, sem cosmograma desenhado; paisagem; luminoso. Ok.

### P06, Vivos em cima, antepassados embaixo   [L10] · ~55,2 a 59,1 s (estimado)
Intenção: A linha que separa os vivos (acima) e os antepassados (abaixo), em luz, sem gente.
Narração: L10 "Acima dela ficam os vivos, e abaixo, os antepassados."
Imagem: NOVA B6_linha_dois_mundos.png
Prompt da imagem: Plano vertical dividido por uma linha d'água luminosa horizontal em y 800, como uma superfície de mar vista de lado, em luz dourada de fim de tarde: acima da linha, um céu rosa, dourado e azul-claro e uma costa de colinas verdes, praia clara e palmeiras pequenas ao longe, calma e viva; abaixo da linha, a água vista por dentro, um mar fundo em degradê de azul-profundo `#2A6FA6` a azul-marinho luminoso, com feixes de luz dourada descendo da superfície e dezenas de luzes pequenas e suaves em pérola e dourado, suspensas na profundidade como estrelas, em fileiras soltas (a lembrança dos antepassados; só luzes, sem formas humanas, sem rostos, sem esqueletos). Linha em y 800. Luzes entre y 900 e 1350. Canto inferior direito: água calma, sem luz forte. [ESTILO]. Sem pessoa, sem figura, sem caveira, sem preto, sem monstro.
Câmera (código): desce lentamente cruzando a linha: (0,5, 0,35, zoom 1,2) → (0,5, 0,72, zoom 1,25), ease in-out, 3,9 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a linha de luz pulsa; as luzes pequenas piscam devagar em ordem; bolhas subindo; `sweep` dourado na linha.
Som: o ambiente do mar abafa ao descer, bolhas, um sino de água; música reverente.
Continuidade: a linha de luz do P5; leva ao P7.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: antepassados só como pontos de luz; sem gente; luminoso. Ok.

### P07, O mar guarda memória   [L11, L12] · ~60,5 a 73,0 s (estimado)
Intenção: Lembrar com respeito a travessia: o mar como passagem e memória, nunca fim. Só um navio distante, sem pessoas e sem violência.
Narração: L11 "Por isso o mar guarda memória: foi por ele que milhões de africanos chegaram ao Brasil." L12 "Nessa visão, o mar de Kaiala é passagem e lembrança, nunca fim."
Imagem: NOVA B7_caravela_por_do_sol.png
Prompt da imagem: Pôr do sol dourado e rosa sobre o mar aberto, plano geral vertical: o mar azul-profundo luminoso `#2A6FA6` com um largo caminho de luz dourada e rosa sobre a água, o céu em dourado, rosa, lilás e azul-claro com nuvens suaves, o sol baixo na linha do horizonte (em y 800); bem pequena e distante, no horizonte, um navio antigo de velas cruzando devagar, só o contorno claro com luz de borda dourada nas velas, sem detalhe, sem bandeira, sem canhão, sem gente visível; ondas longas e calmas. Navio entre x 520 e 700, y 720 e 810 (pequeno). Canto inferior direito: mar calmo. [ESTILO]. Sem pessoa, sem correntes, sem violência, sem naufrágio, sem preto, sem corpos.
Câmera (código): panorâmica lenta da esquerda para a direita, seguindo o navio: (0,3, 0,6, zoom 1,2) → (0,7, 0,58, zoom 1,2), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: `sweep` de luz dourada no caminho do sol; glints; o navio avança 120 px em código, bem devagar; em L12 uma luz branco-pérola sobe do mar em fade (a presença de Kaiala, sem forma); partículas douradas.
Som: mar largo, vento nas velas distantes, um grave longo e solene; música reverente e triste-serena.
Continuidade: o mar do P1 ao fim do dia; leva ao P8 (o mar em paz, a árvore).
Corte: seco, depois da pausa longa de 1,4 s (antes do P8).
Regras: navio sem pessoas, sem detalhe de violência; luminoso e digno. Ok.

### P08, A árvore na costa   [L13] · ~74,4 a 79,2 s (estimado) + cartela
Intenção: O gancho: uma árvore na costa, ao fim da tarde, anuncia a Parte 4 (Tempo).
Narração: L13 "Na próxima parte, uma árvore ensina o que é o tempo."
Imagem: NOVA B8_mar_perola_arvore.png
Prompt da imagem: Fim de tarde de luz pérola e lilás, plano geral vertical: o mar em prata e pérola com ondas longas e espuma branco-espuma, uma lua pálida de pérola no céu lilás e dourado, o último brilho dourado do sol na borda do horizonte; à direita, numa costa de pedra clara e capim, uma grande árvore sozinha, de copa larga e tronco claro, em contraluz com luz dourada de borda nas folhas verde-azuladas (nunca preta, só recortada de luz); gaivotas pequenas ao longe; céu calmo. Árvore entre y 450 e 950 (x 560 a 960); horizonte em y 900. Canto inferior direito: capim e rocha calmos, sem detalhe. [ESTILO]. Sem gente, sem rito, sem pano na árvore, sem oferenda, sem preto. A árvore não é a Iroko do Ep. 41 nem a gameleira do Ep. 55: só um gancho, sem detalhe de espécie.
Câmera (código): recua e sobe para o céu: (0,6, 0,6, zoom 1,25) → (0,5, 0,45, zoom 1,0), ease in-out, 4,8 s; depois cartela.
Cel: nenhum.
Luz e efeitos: folhas da árvore em seno leve; `particles` de gaivotas e pétalas de luz; glints prateados na água; fade suave para dourado na cartela.
Som: mar calmo ao fim do dia, vento nas folhas; uma nota longa e suave; silêncio na cartela.
Continuidade: o mar dos P1 a P7 em luz pérola; abre a Parte 4 (Ep. 55).
Corte: fade para a cartela final.
Regras: sem gente, sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Cor de Kaiala: o roteiro propõe azul-profundo `#2A6FA6` e branco-espuma `#F4F8FB` para a figura. Pela regra do dono (cor pública, não do canal) a figura usa azul-claro, branco, prata e cristal, como a Iemanjá com quem é aproximada, e o azul-profundo ficou só no mar. Se preferir o contrário, é só trocar o prompt da folha.
2. O roteiro fala em "luar" e "mar à noite": pela regra de luz, ficou fim de tarde com lua pálida em luz pérola.
3. O P7 (travessia) é o plano mais sensível do episódio: só o navio, pequeno e distante, sem pessoas e sem detalhe. Se preferir não mostrar navio, a alternativa é o mesmo pôr do sol só com o caminho de luz.

# Decupagem anime80 · Ep. 19, Origens: Obá e a coroa de Xangô

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep19/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". O tom do episódio é de delicadeza e dignidade: nada é descrito de forma crua; a "luz que esfria" do roteiro vira luz pérola clara, nunca escura.

## 1. Ficha do episódio
- Série: Origens: Obá. Título: "Obá e a coroa de Xangô". Duração estimada: ~80,9 s de fala + 7 s de cartela = ~87,9 s (alvo 1:10 a 1:30). 170 palavras, 13 falas.
- 8 planos, como no roteiro.
- Continuidade: Origens ímpar, depois do Ep. 17 (Oyá) e do Ep. 18 (Parte 10); mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Obá na margem do rio, olhando Oyó ao longe). Pareia com o Ep. 20 (Parte 11) pelo gancho do raio no palácio. Xangô, o palácio e a Oyó são os do Ep. 14 em diante. Oyá não aparece.
- **Cor da Obá: decidida pelo Vinicius em 25/11:** vermelho-tijolo #B5352A com bordas ocre #D9A441, top ocre (ficha 4.12 do `PERSONAGENS_ANIME80.md`).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Obá (todos os planos) | `episodios/ep19/anime80/arte/cenarios/C_oba.png` | CRIAR FOLHA (ficha 4.12; cor decidida pelo Vinicius em 25/11): guerreira de ~35 anos, ombros e braços fortes, pele marrom-escura, ojá vermelho-tijolo #B5352A cobrindo as DUAS orelhas por inteiro, coroa baixa de cobre sobre o ojá com chorão de contas vermelho-tijolo e ocre, fino, espaçado e translúcido, até a altura do nariz (olhos e expressão legíveis), saia vermelho-tijolo com faixa larga e bordas ocre #D9A441, top ocre, braçadeiras de cobre, uma volta de contas vermelho-tijolo e ocre, descalça; escudo redondo de cobre sobre couro com aro de madeira e bossa de cobre, sem emblema, no braço ESQUERDO; alfanje curto de lâmina cor de cobre e cabo de madeira escura na mão DIREITA, ponta para baixo, em repouso junto à coxa (nunca erguido, nunca contra alguém). Nunca enquadrar a orelha, faca, sangue ou panela |
| Xangô (P1, P5, P8 ao longe) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7): sem marcas faciais, oxê só em repouso |
| Oxum (P3, P7 só como rio) | `episodios/ep19/anime80/arte/cenarios/C_oxum.png` | CRIAR FOLHA (ficha 4.13): ~24 anos, esbelta, pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia amarelo-ouro #E8B422, top creme #FFF1B8, contas douradas, pulseiras de latão nos dois punhos, abebé na mão direita. Graciosa, nunca vilã nem caricata |
| Povo de Oyó (P2 ao fundo) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14); sem vermelho puro, sem azul-escuro |

## 3. Lista de imagens
Novas (8), em `episodios/ep19/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_oba_xango_campo.png | P1 |
| B2_oba_patio_oyo.png | P2 |
| B3_oxum_oba_conselho.png | P3 |
| B4_oba_cozinha.png | P4 |
| B5_xango_mesa.png | P5 |
| B6_oba_pano_estrada.png | P6 |
| B7_rios_encontro.png | P7 |
| B8_oba_margem_horizonte.png | P8 |
Reaproveitadas: nenhuma imagem pronta serve (Obá, cozinha e rios são novos). Referência de cenário ligada: `ep14/.../B3_xango_trono.png` ou `B2_xango_patio.png` (mesmo palácio) no P2 e P5; `ep14/.../B1_oyo_ceu.png` (Oyó) no P8.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OBÁ E A COROA" / "DE XANGÔ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Obá" em L03, "Xangô" em L03, "Oxum" em L05, "Oyó" em L13.
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 11" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A rainha valente   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: apresentar a heroína forte e ao lado do rei, em pé de igualdade.
Narração: L01 "Havia uma rainha tão valente que lutava ao lado do rei." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_oba_xango_campo.png
Prompt da imagem: Campo aberto de capim claro ao pôr do sol dourado, plano médio-geral. No centro-esquerda, Obá de pé em três quartos, olhando para longe, guerreira alta e forte, queixo erguido, olhar firme; ojá vermelho-tijolo #B5352A cobrindo a cabeça e as duas laterais, orelhas totalmente cobertas; sobre o ojá, coroa baixa de cobre com chorão de contas vermelho-tijolo e ocre, fino, espaçado e translúcido, até a altura do nariz, olhos e expressão legíveis; saia vermelho-tijolo com faixa larga e bordas ocre #D9A441, top ocre, braçadeiras de cobre, uma volta de contas vermelho-tijolo e ocre; o escudo redondo de cobre sobre couro com aro de madeira e bossa de cobre no braço esquerdo; na mão direita o alfanje curto de lâmina cor de cobre, ponta para baixo, em repouso junto à coxa. Ao lado dela, um passo à direita e um pouco atrás, Xangô de três quartos olhando na mesma direção: coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, oxê apoiado no ombro direito em repouso, sem marcas faciais; os dois lado a lado, em pé de igualdade. Capas e panos ao vento; céu de nuvens com topos dourados. Rosto de Obá entre y 400 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Obá → C_oba.png; Xangô → C_xango.png. Sem luta, sem sangue, sem arma erguida (alfanje só em repouso, ponta para baixo).
Câmera (código): orbita lenta: (0,35, 0,5, zoom 1,05) → (0,55, 0,45, zoom 1,25), ease in-out, 12,1 s.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; panos e capas ao vento a 12 fps; capim ondulando; glints no cobre e no escudo; partículas de poeira dourada; sweep tijolo-dourado no ojá.
Som: vento largo, passos suaves, tilintar de cobre; sino quando o título entra; música digna e calorosa.
Continuidade: primeira aparição de Obá; o escudo no braço esquerdo, o alfanje curto em repouso na mão direita, a coroa baixa de cobre com chorão fino e o ojá cobrindo as orelhas valem em todo o episódio.
Corte: seco (virada de cenário após a pausa longa).
Regras: sem combate mostrado; escudo só como parte do traje; luminoso. Ok.

### P02, A rainha de Oyó   [L03, L04] · ~13,8 a 24,6 s (estimado)
Intenção: a posição e o jeito dela: orgulhosa, forte, e com um ponto fraco simples e humano.
Narração: L03 "Numa das versões, Obá era a primeira esposa de Xangô, a rainha de Oyó." L04 "Corajosa em combate, ela tinha pouco jeito para a cozinha."
Imagem: NOVA B2_oba_patio_oyo.png
Prompt da imagem: Pátio do palácio de Oyó, de manhã, luz dourada, câmera baixa, plano médio-geral. No centro-esquerda, Obá caminhando de frente em três quartos, em passo reto e digno, com o ojá vermelho-tijolo cobrindo cabeça e as duas laterais (orelhas cobertas) sob a coroa baixa de cobre com chorão fino e translúcido (olhos legíveis), saia vermelho-tijolo com bordas ocre, cobre e contas vermelho-tijolo e ocre, escudo redondo de cobre no braço esquerdo, alfanje curto na mão direita, ponta para baixo, em repouso. À direita e atrás, algumas pessoas do povo de Oyó (algodão cru, ocre e índigo desbotado) olham respeitosas e algumas sorriem com carinho; ao fundo à esquerda, uma porta larga de barro de onde sai uma fumaça fina de cozinha, e ela olha para lá com um leve ar de quem se acha fora do lugar (sem exagero, sem humilhar). Colunas de madeira entalhada e muros claros. Rosto entre y 400 e 800. Canto inferior direito: chão do pátio calmo. [ESTILO]. Referências ligadas: Obá → C_oba.png; cenário ← ep14/.../B2_xango_patio.png; povo → C_povo_oyo_*.png. Nada de panela à vista.
Câmera (código): acompanha o passo dela da esquerda para a direita e aproxima da porta da cozinha em L04: (0,35, 0,55, zoom 1,1) → (0,6, 0,5, zoom 1,3), ease in-out, 10,8 s.
Cel: nenhum.
Luz e efeitos: poeira dourada; glints no cobre; panos em seno leve; fio de fumaça subindo (partículas); legendas douradas "Obá" e "Xangô" em L03.
Som: passos, vozes de pátio ao fundo, tilintar de cobre; fogo de cozinha ao longe em L04; música leve.
Continuidade: o mesmo palácio do Ep. 14; a porta da cozinha liga ao P4.
Corte: seco.
Regras: sem humilhar; luminoso. Ok.

### P03, O conselho de Oxum   [L05, L06] · ~25,0 a 36,6 s (estimado)
Intenção: a semente do engano: um olhar de lado, uma voz suave e uma confiança.
Narração: L05 "Oxum, outra esposa do rei, percebeu isso e sentiu ciúme." L06 "Então deu a Obá um conselho falso, dizendo ser o segredo do prato favorito do rei."
Imagem: NOVA B3_oxum_oba_conselho.png
Prompt da imagem: Corredor aberto do palácio de Oyó, luz dourada de tarde. Em primeiro plano à esquerda, Oxum de três quartos, olhar de lado, pálpebras baixas e um sorriso suave e discreto, graciosa e esbelta, o abebé (leque-espelho redondo de latão dourado) na mão direita à altura do peito; pele marrom-escura com brilho dourado leve, coroa (adê) de latão dourado com chorão de contas douradas e amarelas, fino, espaçado e translúcido, até a altura do queixo (olhos e sorriso legíveis), saia amarelo-ouro #E8B422, top creme #FFF1B8, contas e pulseiras de latão. Ao fundo à direita, um passo atrás, Obá de pé, de costas e três quartos, ouvindo com atenção e confiança, de ojá vermelho-tijolo #B5352A cobrindo as duas laterais da cabeça e coroa baixa de cobre com chorão fino, escudo no braço esquerdo, alfanje curto em repouso na mão direita, ponta para baixo; Oxum fala suavemente, sem se aproximar da cabeça de Obá, um gesto de mão aberta, convidando. Fundo: colunas de madeira entalhada. Rostos entre y 400 e 800. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Oxum → C_oxum.png; Obá → C_oba.png. Nunca enquadrar a orelha de Obá. Oxum graciosa, sem caricatura de vilã.
Câmera (código): em L05 fica em Oxum e aproxima do olhar: (0,3, 0,45, zoom 1,2) → (0,3, 0,4, zoom 1,4); em L06 desliza para Obá ouvindo: → (0,65, 0,5, zoom 1,2), ease in-out, 11,6 s.
Cel: nenhum.
Luz e efeitos: brilho dourado nas contas e no abebé (glints); glow amarelo-ouro nas bordas de Oxum e vermelho-tijolo nas de Obá; poeira dourada; legenda dourada "Oxum" em L05.
Som: murmúrio baixo de voz suave sem palavras em L06; tilintar de pulseiras; música com um acorde suspenso.
Continuidade: Oxum e Obá nas cores das fichas (amarelo-ouro e vermelho-tijolo); o corredor é o do pátio do P2.
Corte: seco.
Regras: a "fala ao ouvido" do roteiro virou fala suave a distância, sem enquadrar a orelha; sem crueldade; luminoso. Ok.

### P04, A cozinha   [L07] · ~37,0 a 41,8 s (estimado)
Intenção: a confiança sincera: ela segue o conselho com esforço e carinho, sem ver a armadilha.
Narração: L07 "Obá confiou, fez como ouviu e serviu o prato a Xangô."
Imagem: NOVA B4_oba_cozinha.png
Prompt da imagem: Cozinha de barro do palácio, luz dourada de uma abertura alta, vapor claro subindo. Obá no centro-esquerda, de três quartos, concentrada e esforçada, sobrancelhas levemente franzidas, o escudo apoiado na parede ao lado (o alfanje curto fica fora da cozinha: nenhuma lâmina perto da comida); ojá vermelho-tijolo cobrindo cabeça e as duas laterais, coroa baixa de cobre com chorão fino e translúcido (olhos legíveis), saia vermelho-tijolo com bordas ocre, cobre e contas. Com as duas mãos, ela carrega para a porta uma grande cuia (tigela de cabaça) coberta com folhas largas e um pano claro, de modo que o conteúdo não aparece. Ao fundo, um fogão baixo de barro com brasa e vapor, potes de barro e cuias na parede, cestos; nada de ingredientes à mostra, nada de faca e nenhuma panela em primeiro plano. Rosto entre y 400 e 800. Canto inferior direito: chão de barro calmo. [ESTILO]. Referências ligadas: Obá → C_oba.png. Nunca mostrar faca, panela em uso, sangue ou o conteúdo do prato.
Câmera (código): empurra suave: (0,4, 0,55, zoom 1,05) → (0,45, 0,45, zoom 1,3), ease in-out, 4,8 s.
Cel: nenhum.
Luz e efeitos: vapor claro subindo (partículas); luz dourada da abertura (`rays_layer`); glints no cobre.
Som: crepitar de brasa, vapor, tigelas de cabaça batendo de leve, passos; música suave.
Continuidade: a porta de cozinha do P2; a cuia coberta chega à mesa no P5.
Corte: seco.
Regras: sem receita e sem ingrediente à vista; nada descrito; luminoso. Ok.

### P05, O prato na mesa   [L08] · ~42,1 a 48,2 s (estimado)
Intenção: o momento da mágoa, mostrado sem crueldade: o rei recua, ela percebe.
Narração: L08 "Quando o rei viu o prato, recuou. E Obá entendeu que tinha sido enganada."
Imagem: NOVA B5_xango_mesa.png
Prompt da imagem: Salão do palácio de Oyó, refeição do rei: Xangô sentado numa esteira ao lado de uma mesa baixa de madeira, em três quartos, no centro-esquerda, recostando o corpo para trás com surpresa contida, uma mão levantada, a palma aberta, num gesto educado de recusa; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, sem marcas faciais, expressão de espanto sem ira. Sobre a mesa, a grande cuia coberta (a mesma do plano anterior), com a cobertura quase fechada, sem conteúdo à mostra. Oxê encostado na parede ao fundo, em repouso. Ao fundo à direita, de pé na porta, Obá de frente em três quartos, o escudo no braço esquerdo, o alfanje curto em repouso na mão direita, ponta para baixo, o ojá vermelho-tijolo cobrindo as duas laterais sob a coroa baixa de cobre com chorão fino e translúcido, o corpo reto, o olhar firme e a decepção contida, de quem percebe a verdade (a expressão sem lágrimas). Luz de pérola clara, dourada pálida, que esfria sem escurecer. Rosto de Xangô entre y 400 e 800; Obá em y 450 a 1000 e x abaixo de 650. Canto inferior direito: esteira calma. [ESTILO]. Referências ligadas: Xangô → C_xango.png; Obá → C_oba.png. Nada de comida visível, nada de faca, sem sangue.
Câmera (código): em dois tempos: (0,35, 0,5, zoom 1,1) na mesa, e, no fim, desliza e aproxima de Obá: → (0,65, 0,45, zoom 1,3), ease in-out, 6,1 s.
Cel: nenhum.
Luz e efeitos: uma troca suave de cor da luz de dourada quente para pérola (sweep branco-perolado) no meio da fala; glints; poeira.
Som: silêncio de salão, um movimento de esteira, um suspiro; nota suave que cai.
Continuidade: Xangô de salão do Ep. 14; Obá entra na porta do P4.
Corte: seco.
Regras: nada é descrito do prato; sem humilhação; luminoso (pérola, nunca sombrio). Ok.

### P06, O pano e a estrada   [L09, L10] · ~48,5 a 61,1 s (estimado)
Intenção: dignidade na dor: ela ergue a cabeça e parte.
Narração: L09 "Envergonhada, passou a cobrir um lado da cabeça com um pano, erguido como uma coroa." L10 "Deixou o palácio e correu, correu, até onde a terra encontra a água."
Imagem: NOVA B6_oba_pano_estrada.png
Prompt da imagem: Obá em corrida digna numa estrada de terra clara, corpo inteiro de três quartos, no centro-esquerda, queixo erguido, olhar para a frente, firme, sem lágrimas. Sobre o ojá vermelho-tijolo #B5352A (que continua cobrindo as duas laterais da cabeça) e ao lado da coroa baixa de cobre com chorão fino e translúcido (olhos legíveis), ela ergue um pano branco-ocre #D9A441 que sobe em dobras altas como uma coroa e voa no vento, descendo pelo lado esquerdo da cabeça. Saia vermelho-tijolo com bordas ocre levantada pela corrida, braçadeiras de cobre, contas, escudo redondo de cobre no braço esquerdo, alfanje curto na mão direita, ponta para baixo, junto à coxa. Atrás, bem pequeno, o palácio de Oyó e muros claros; à frente, ao longe, uma faixa de água brilhante e verde nos vales sob o pôr do sol dourado e rosa. Rosto entre y 450 e 800. Canto inferior direito: estrada e capim calmos. [ESTILO]. Referências ligadas: Obá → C_oba.png. Sem faca, sem sangue.
Câmera (código): em L09 close para a coroa de pano: (0,4, 0,4, zoom 1,4) → (0,4, 0,45, zoom 1,25); em L10 acompanha a corrida: → (0,6, 0,5, zoom 1,1), ease in-out, 12,6 s; tremida leve de 3 px contínua em L10.
Cel: nenhum.
Luz e efeitos: pano e saia em seno rápido a 12 fps; partículas de poeira dourada; glints no cobre; faixa de água brilhando ao longe (sweep).
Som: passos rápidos de corrida, vento, respiração; música que sobe com dignidade; água ao longe em L10.
Continuidade: o pano ocre é do traje dela (bordas ocre); o ojá vermelho-tijolo continua cobrindo as orelhas.
Corte: seco.
Regras: cobre a cabeça com dignidade; nenhuma orelha à mostra; luminoso. Ok.

### P07, Dois rios   [L11, L12] · ~61,4 a 73,1 s (estimado)
Intenção: o desfecho poético: a mulher vira rio, e dois rios se encontram.
Narração: L11 "Ali Obá se tornou um rio, e o rio leva o nome dela." L12 "Dizem que, onde ele encontra o rio de Oxum, as águas se agitam."
Imagem: NOVA B7_rios_encontro.png
Prompt da imagem: Plano aéreo vertical, de cima e levemente inclinado, ao pôr do sol. No alto à esquerda, um rio largo e calmo de tom vermelho-tijolo e ocre refletindo o céu, com a silhueta luminosa e translúcida de uma mulher de pano erguido como coroa se desfazendo em ondas e fios de água (ela se tornando o rio), sem rosto detalhado. Do canto superior direito vem outro rio, dourado e amarelo-ouro, brilhante como metal fundido ao sol. Os dois se encontram no centro-esquerda (y 700 a 1100) em um grande redemoinho de espuma e cores se misturando, com um arco-íris suave de bruma. Margens de mata verde-dourada e capim, bancos de areia clara. Nuvens douradas. Claro e vivo. Canto inferior direito: água calma. [ESTILO]. Referências de cor: Obá → C_oba.png (vermelho-tijolo e ocre); Oxum → C_oxum.png (amarelo-ouro). Sem personagens em close.
Câmera (código): em L11 desce pelo rio de Obá: (0,3, 0,25, zoom 1,0) → (0,4, 0,5, zoom 1,2); em L12 desliza até o encontro: → (0,5, 0,65, zoom 1,45), ease in-out, 11,7 s.
Cel: nenhum.
Luz e efeitos: partículas de água e pétalas de luz; sweep dourado do rio de Oxum; redemoinho em espiral no encontro; bruma luminosa; glints; legenda nenhuma.
Som: água corrente que cresce, murmúrio de vozes de água, nota de harmonia; ondas agitadas no encontro.
Continuidade: o rio vermelho-tijolo vem do pano do P6; Oxum só como rio.
Corte: seco (pausa longa depois).
Regras: sem descrição de corte ou sacrifício; só a imagem da água; luminoso. Ok.

### P08, A rainha e o horizonte   [L13] · ~74,8 a 80,9 s (estimado)
Intenção: fecho de Origens: a heroína sozinha, olhando longe, e o gancho do palácio de Oyó.
Narração: L13 "Mas no palácio de Oyó, o poder do rei ainda causaria um grande susto."
Imagem: NOVA B8_oba_margem_horizonte.png
Prompt da imagem: Obá de costas e em três quartos, de pé à margem do rio dela, no centro-esquerda, o rio vermelho-tijolo e ocre refletindo o pôr do sol a seus pés, a figura dela com um halo de bruma translúcida e ondulante nas bordas (como um espírito que cuida do rio, ainda sólida e digna). O ojá vermelho-tijolo cobrindo cabeça e laterais, a coroa baixa de cobre com chorão fino e translúcido, o pano branco-ocre erguido ao vento ao lado dela, saia vermelho-tijolo com bordas ocre, escudo no braço esquerdo e alfanje curto em repouso na mão direita, ponta para baixo. Olha o horizonte dourado, onde, bem longe e pequena, aparece a cidade de muros claros de Oyó com o palácio de telhado alto sob um céu de nuvens com topos dourados e um relâmpago dourado pequeno ao longe. Cabeça entre y 450 e 750. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: Obá → C_oba.png; cenário ← ep14/.../B1_oyo_ceu.png (Oyó ao longe). Sem faca, sem arma erguida (alfanje só em repouso).
Câmera (código): recua: (0,5, 0,45, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: pano e saia ao vento a 12 fps; bruma ondulando; glow dourado do horizonte; um flash dourado pequeno de relâmpago ao longe sobre Oyó; legenda dourada "Oyó"; fade suave para dourado na cartela.
Som: água calma, vento leve, trovão baixo e distante; nota longa e quente; silêncio na cartela.
Continuidade: repete a assinatura de Origens; liga ao Ep. 20 (o raio no palácio).
Corte: fade para a cartela final.
Regras: luminoso, nunca sombrio; sem arma. Ok.

## 5. Notas para o Vinicius
- Cor da Obá (vermelho-tijolo #B5352A + ocre) é decidida pelo Vinicius em 25/11; se a decisão mudar, basta trocar nos prompts e refazer a folha.
- A ficha de Obá proíbe panela; o roteiro pede cozinha e prato. Resolvido com uma cuia de cabaça coberta de folhas e pano, sem panela em uso e sem conteúdo à mostra.
- "Cobrir um lado da cabeça com um pano": a ficha manda o ojá cobrir as duas orelhas em todo o episódio; o pano ocre entra por cima do ojá, erguido como coroa, caindo pelo lado esquerdo.
- O roteiro cita "Obá de coroa" no P2; a ficha 4.12 (auditoria de 25/11) tem coroa baixa de cobre com chorão fino sobre o ojá, o que atende ao "Obá de coroa" do roteiro; o pano do P6 entra ao lado dela, por cima do ojá.

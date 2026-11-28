# Decupagem anime80 · Ep. 51, Origens: Aganju, o vulcão de Oyó

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep51/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas duas pausas longas do roteiro: depois da L02 e antes da L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Traduções do roteiro: "vista noturna" de Oyó vira entardecer violeta e dourado; o "fogo", a "lava" e o "raio" são sempre LUZ dourada e âmbar luminosa (rio de ouro derretido translúcido), nunca chama vermelha de inferno, nunca preto. Aganju NÃO é o trovão: é o fogo que sobe da terra (o Xangô é o que cai do céu). Aganju sem chifre, sem pele vermelha, sem olho brilhando, sem raiva no rosto, sem desastre nem vítima. Armas e oxê só em repouso, lâminas para baixo. Sem rito, sem oferenda, sem búzios. Olodumarê não aparece.

## 1. Ficha do episódio
- Série: Origens: Aganju. Título: "Aganju, o vulcão de Oyó". Duração estimada: ~82,0 s de fala + 7 s de cartela = ~89 s (alvo 1:10 a 1:30), estimada. 174 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Pausas longas do roteiro (1,4 s): depois da L02 (corte P1 para P2) e antes da L13 (corte P7 para P8). P6 (~15 s) e P1, P3, P7 (~12 s) são os planos mais longos: a câmera trabalha o tempo todo.
- Continuidade: Origens ímpar. Vem depois do Ep. 50 (Parte 26, A escolha das cabeças), que fecha com a casa de Ajalá ao longe em luz dourada e a cartela "NA PARTE 27"; este episódio é o desvio de Origens e repete o gancho "Parte 27" na L13 (ver Notas, item 3). Mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Aganju minúsculo, de costas, olhando a brasa no cume da montanha apagada). Xangô só aparece como silhueta de luz no P2 e como raio no P6, sem rosto.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Aganju (P3, P4, P8 minúsculo) | `episodios/ep51/anime80/arte/cenarios/C_aganju.png` | CRIAR FOLHA (ficha abaixo) |
| Xangô (P2, só silhueta de luz no trono; P6, só o raio) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` (ficha 4.7), só cor e coroa | referência prevista (nasce no Ep. 14); sem rosto neste episódio |
| Ajaka (P2, silhueta de luz no primeiro trono) | sem folha | efeito de cenário: figura de realeza feita de luz dourada, sem rosto definido, pano cru e ocre, coroa baixa simples de contas brancas |
| Povo de Oyó (P1, minúsculo) | cores de `C_povo_oyo_homem.png` | pontinhos nas ruas, sem detalhe |

**Aganju (Aganjú, Xangô Aganjú)**, ficha 4.34 do `PERSONAGENS_ANIME80.md`; base em `PERSONAGENS.md` ficha 33 e `REFERENCIAS_VISUAIS.md` "Aganju". Regra do dono aplicada: no candomblé do Brasil ele traz as insígnias do Xangô, então figurino, coroa e contas seguem a ficha 4.7 do Xangô (vermelho `#C1272D` e branco `#F5F1EA`, marrom como terceira cor, cobre/bronze); a proposta "brasa escura `#8A2E1F` e laranja de lava `#E07B2A`, ferro-negro" é paleta do canal e NÃO entra no figurino (a lava é só cenário e luz).
- Corpo: gigante de uns 40 anos, ombros muito largos, corpo pesado, firme e imponente, quase uma cabeça mais alto e mais largo que o Xangô; pele marrom-escura quente com brilho cobre; rosto grave e sereno, olhar firme (nunca raiva); cabeça raspada sob a coroa; sem marcas faciais por ora (a conferir em Johnson, como no Xangô).
- Adê: coroa baixa e larga de cobre/bronze com faixas de contas vermelhas e brancas e pequenos oxês em relevo, franja curta de contas só na borda de baixo; sem véu, rosto visível (a coroa baixa de franja da referência Duke "Crown of Xangô Airá" dá o formato).
- Roupa: torso nu com faixa branca cruzada; pano pesado de cintura marrom-avermelhado `#7A3F2E` até o joelho, com listras vermelhas e barra branca; sem capa. Contas: fios de contas vermelhas e brancas no peito, em grupos. Braceletes e braçadeiras largas de cobre. Descalço.
- Ferramenta: oxê (machado de duas lâminas em cunha, cobre escurecido, haste curta de madeira entalhada) na mão direita, pendendo junto à perna, lâminas para baixo; em planos de costas pode ficar fora do quadro.
- Luz própria: nos pés, o chão devolve brilho dourado como luz, nunca chama no corpo; a pele não "pega fogo".
- NUNCA: chifres, tridente, pele vermelha, olho aceso, chamas no corpo, cara de raiva, fantasia de gigante bruto, erupção com gente em perigo.
- Prompt da folha (ligar `C1_recebendo.png` só como traço e luz, não usar como referência de personagem nem de figurino; ligar `C_xango.png` só para cor e coroa):
```
Folha de modelo: corpo inteiro, de frente, em pé, cabeça e pés inteiros dentro do quadro vertical 9:16, personagem centralizado ocupando quase toda a altura, fundo cinza liso #808080 sem cenário e sem sombra no chão, sem texto, sem letras, sem moldura. Aganju, rei gigante de cerca de 40 anos, ombros muito largos, corpo pesado e firme, pele marrom-escura quente com brilho cobre, rosto grave e sereno, olhar firme, cabeça raspada. Coroa baixa e larga de cobre brilhante com faixas de contas vermelhas #C1272D e brancas #F5F1EA e pequenos machados de duas lâminas em relevo, franja curta de contas só na borda, sem véu, rosto visível. Torso nu com faixa branca cruzada, pano pesado de cintura marrom-avermelhado #7A3F2E até o joelho com listras vermelhas e barra branca, fios de contas vermelhas e brancas no peito, braçadeiras e braceletes largos de cobre, descalço. Na mão direita um oxê de cobre escurecido, haste curta de madeira entalhada, pendendo junto à perna com as lâminas para baixo. Sem chifres, sem tridente, sem pele vermelha, sem fogo no corpo. Estilo anime de TV dos anos 80, cel shading: cores chapadas com sombras em blocos nítidos de lilás suave, traço limpo com contorno marrom-escuro fino, paleta quente e luminosa, luz dourada de recorte nas bordas do corpo e do pano, proporções adultas naturais, rosto de traços africanos realistas, expressivo e digno (nunca caricatura), visual luminoso, nunca sombrio.
```

## 3. Lista de imagens
Novas (7), em `episodios/ep51/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B2_tres_tronos.png | P02 |
| B3_aganju_passo.png | P03 |
| B4_aganju_vulcao.png | P04 |
| B5_lava_chao_rachando.png | P05 |
| B6_raio_e_lava.png | P06 |
| B7_duas_luzes_centro.png | P07 |
| B8_montanha_amanhecer.png | P08 |
Reaproveitada (1): P01 = REUSO `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png` (Oyó em vista alta, céu violeta e dourado; o brilho que sobe do chão é feito em código). Referências de cenário ligadas: `ep22/.../B2_trono_vazio.png` (o salão do trono de Oyó) no P2; `ep14/.../B1_oyo_ceu.png` (os muros claros e telhados de palha) no P3. Folha a gerar antes das cenas: `C_aganju.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "AGANJU," / "O VULCÃO" / "DE OYÓ" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Aganju" em L03, "Ajaka" em L04 (Oraniã, Oyó e Xangô já constam).
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 27" / "SIGA O CANAL". Entra ~0,4 s depois de L13 (a L13 diz a frase).

---

### P01, O fogo que nunca dorme   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: Abrir com o mistério de uma cidade que guarda um calor vivo sob o chão, sem susto, com beleza.
Narração: L01 "Debaixo da terra de Oyó, mora um fogo que nunca dorme." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B1_oyo_ceu.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: vista alta e inclinada de Oyó, cidade de muros claros e telhados de palha com o palácio de telhado alto no centro-esquerda, céu violeta e dourado de entardecer com nuvens de topo dourado, gente minúscula nas ruas, canto inferior direito calmo; sem escuridão).
Câmera (código): desce do céu para os telhados: (0,5, 0,3, zoom 1,15) → (0,5, 0,72, zoom 1,3), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; a partir de L01, `glow_at` dourado-âmbar nascendo do chão em três pontos das ruas e pulsando devagar como respiração (sem vermelho); `particles` de faíscas douradas subindo muito de leve; glints; o brilho cresce um pouco em L02. Nada dentro de x 678–930, y 1164–1500 além de brilho suave.
Som: vento fino sobre a cidade; um grave longo de terra (surdo, quase um coração); sino grave quando o título entra; música de mistério e respeito.
Continuidade: abre o episódio; a Oyó do Ep. 14, 18 e 22; leva ao P2 (entra no palácio).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem gente em primeiro plano; fogo só como luz dourada; luminoso. Ok.

### P02, Três tronos   [L03, L04] · ~13,5 a 24,7 s (estimado)
Intenção: Mostrar a linhagem de reis de Oyó em fila, e o terceiro trono esperando por Aganju, com um calor discreto atrás dele.
Narração: L03 "Na versão de Johnson, Aganju foi um rei de Oyó, da mesma linhagem de Oraniã." L04 "Ele subiu ao trono depois dos reis Ajaka e Xangô."
Imagem: NOVA B2_tres_tronos.png
Prompt da imagem: O grande salão do trono do palácio de Oyó, com colunas de madeira entalhada e paredes de barro claro, entardecer dourado entrando por uma abertura alta e por uma porta larga ao fundo, esteiras de algodão cru e ocre no chão; três tronos largos de madeira entalhada com detalhes de cobre, em linha da esquerda para a direita, vistos de frente em plano médio-geral levemente de lado. Primeiro trono: uma figura de realeza feita de luz dourada translúcida, em contraluz, sem rosto definido (rosto sem traços, só luz), pano cru e ocre, coroa baixa simples de contas brancas. Segundo trono: outra figura de luz dourada translúcida, sem rosto definido, coroa alta de cobre com contas vermelhas e brancas e capa curta vermelha (só cor e contorno, é a lembrança do Xangô). Terceiro trono, mais à direita e um pouco à frente: VAZIO, coberto com pano marrom-avermelhado `#7A3F2E` e branco, um oxê de cobre em repouso encostado no braço do trono com as lâminas para baixo, e atrás dele, subindo do chão, um brilho dourado-âmbar suave e quente como respiração (luz, não chama). Figuras entre y 500 e 1100; tronos em x 80 a 900. Canto inferior direito: esteira calma. [ESTILO]. Referências ligadas: salão ← ep22 B2_trono_vazio.png; cor e coroa da silhueta do segundo trono ← C_xango.png (só contorno e cor). Sem rostos desenhados, sem Aganju em corpo, sem armas em punho, sem escuridão.
Câmera (código): passa pelos três tronos da esquerda para a direita: (0,28, 0,5, zoom 1,15) → (0,72, 0,52, zoom 1,25), ease in-out, 11,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Aganju" (L03) e "Ajaka" (L04); poeira dourada nos feixes; as duas silhuetas respiram em alfa (±8%); o brilho do terceiro trono cresce em L04; glints no cobre.
Som: salão amplo com eco, passos longe, tilintar leve de cobre; música de respeito e linhagem.
Continuidade: o palácio do Ep. 14 e 22; o brilho do trono vazio é o fogo do P1; leva ao P3.
Corte: seco.
Regras: Xangô e Ajaka sem rosto; oxê só em repouso, ponta para baixo; luminoso. Ok.

### P03, O passo que a terra obedece   [L05, L06] · ~25,1 a 37,1 s (estimado)
Intenção: Aganju grande, de costas, andando: o povo lembra do rei pesado e a terra pareceu obedecê-lo.
Narração: L05 "O povo lembrava dele como um rei de passos pesados, que a terra parecia obedecer." L06 "Com o tempo, a memória do rei se juntou à do orixá."
Imagem: NOVA B3_aganju_passo.png
Prompt da imagem: Câmera baixa, quase no chão, olhando para cima: Aganju de costas, gigante, caminhando por uma rua larga de terra batida de Oyó ao fim da tarde, muros claros e telhados de palha dos dois lados, céu rosa e dourado com nuvens suaves. Ele ocupa quase toda a altura do quadro, no centro-esquerda (x 120 a 560): ombros muito largos, cabeça raspada coberta pela coroa baixa de cobre com contas vermelhas e brancas vista de trás, faixa branca cruzada nas costas, pano pesado marrom-avermelhado até o joelho, braçadeiras de cobre, oxê de cobre pendendo da mão direita com as lâminas para baixo, descalço. O pé esquerdo acaba de pisar: uma nuvem de poeira dourada sobe da pegada e pontinhos de luz dourada ficam no chão onde ele pisou; capim e pedrinhas na beira da rua se inclinam para ele como num sopro. Cabeça entre y 330 e 560. Canto inferior direito: rua de terra calma. [ESTILO]. Referências ligadas: Aganju → C_aganju.png (de costas: coroa, faixa, pano e braçadeiras); rua e muros ← ep14 B1_oyo_ceu.png. Sem rosto, sem raiva, sem fogo no corpo, sem escuridão, sem multidão.
Câmera (código): sobe pelo corpo, de baixo: (0,4, 0,8, zoom 1,1) → (0,4, 0,5, zoom 1,3), ease in-out, 12,1 s; tremida leve só em 3 passos (amplitude 4 px, 0,15 s).
Cel: nenhum.
Luz e efeitos: poeira dourada em `particles` subindo dos pés; glints no chão a cada passo; pano em seno a 12 fps; em L06 um brilho dourado-âmbar sobe devagar atrás dele, ligando o rei ao orixá.
Som: passo muito pesado (um surdo grave) com a terra respondendo num estalo seco e suave, poeira, vento; música grave e majestosa.
Continuidade: o mesmo gigante da folha; a rua é a de Oyó do P1; leva ao P4 (a montanha à frente).
Corte: seco.
Regras: sem rosto; sem violência; luminoso. Ok.

### P04, O fogo dentro da terra   [L07] · ~37,5 a 43,2 s (estimado)
Intenção: O orixá diante do vulcão: os dois na mesma linha de olhar, iguais em tamanho de presença.
Narração: L07 "Na tradição, Aganju é o orixá do fogo que vive dentro da terra."
Imagem: NOVA B4_aganju_vulcao.png
Prompt da imagem: Entardecer rosa e dourado sobre uma planície de rocha clara e terra cor de mel, plano geral vertical: à esquerda, Aganju de três quartos olhando para a direita, em pé, corpo inteiro, gigante, com coroa baixa de cobre e contas vermelhas e brancas, faixa branca, pano marrom-avermelhado, contas e braçadeiras de cobre, oxê de cobre junto à perna com as lâminas para baixo, expressão grave e serena; à direita, um vulcão enorme de encostas de rocha cinza-lilás clara e marrom-mel, o cume na mesma altura da cabeça dele, a cratera brilhando em dourado-âmbar por dentro, uma coluna suave de fumaça pérola e lilás subindo e se abrindo no céu, rios finos de luz dourada (lava como ouro derretido luminoso) escorrendo devagar só pelas encostas de cima. Cabeça de Aganju entre y 450 e 700 (x 100 a 450); cume do vulcão em y 450 a 650 (x 450 a 950). Canto inferior direito: rocha e chão calmos, sem brilho forte. [ESTILO]. Referências ligadas: Aganju → C_aganju.png. Sem chifres, sem pele vermelha, sem raiva, sem gente em perigo, sem preto, sem ameaça.
Câmera (código): órbita aproximada em pan e zoom: (0,3, 0,55, zoom 1,1) → (0,68, 0,5, zoom 1,35), ease in-out, 5,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a cratera pulsa em glow dourado-âmbar; fumaça pérola subindo em partículas; glints nas encostas; calor tremendo em onda sobre o cume (deslocamento senoidal pequeno).
Som: um grave profundo de terra, vento quente, estalos suaves de rocha; música majestosa.
Continuidade: o gigante do P3 (agora de frente); o brilho do P2 e do P1 é o mesmo fogo; leva ao P5.
Corte: seco.
Regras: lava é luz dourada; Aganju sem raiva; luminoso. Ok.

### P05, A lava e o chão que brilha   [L08] · ~43,5 a 49,2 s (estimado)
Intenção: Fazer sentir a força e a beleza do vulcão: lava correndo, chão rachando em luz.
Narração: L08 "É o vulcão, a lava, o chão que treme e brilha de calor."
Imagem: NOVA B5_lava_chao_rachando.png
Prompt da imagem: Close baixo, rente a um chão de rocha cor de mel e cinza-lilás claro em luz de fim de tarde, plano vertical: grandes rachaduras que se abrem em diagonal, brilhando por dentro em luz dourada e âmbar; em uma delas corre devagar um rio estreito de lava, como ouro derretido translúcido e luminoso com reflexos de pérola, soltando faíscas douradas e ondas de calor; pequenas ilhas de rocha com a borda acesa por luz dourada; fumaça fina pérola subindo ao fundo; sem pessoa, sem chama vermelha. Rachaduras e lava entre y 450 e 1250 (x 80 a 700). Canto inferior direito: rocha calma, brilho fraco. [ESTILO]. Sem gente, sem preto, sem vermelho-sangue, sem lava em volta de casas.
Câmera (código): sobe devagar sobre a rachadura: (0,45, 0,7, zoom 1,1) → (0,5, 0,4, zoom 1,4), ease in-out, 5,7 s; tremida leve (amplitude 5 px) nos primeiros 2 s.
Cel: nenhum.
Luz e efeitos: o fio de lava corre em `sweep` dourado ao longo da rachadura; faíscas subindo em `particles`; brilho pulsando; ondas de calor em código.
Som: terra que treme em um grave baixo, estalos de rocha, um chiado suave de calor; música de força e maravilha.
Continuidade: a rocha do P4; a lava é a das encostas; leva ao P6 (o contraste com o raio).
Corte: seco.
Regras: lava = luz dourada; sem gente; luminoso. Ok.

### P06, O fogo que cai e o fogo que sobe   [L09, L10] · ~49,5 a 64,6 s (estimado)
Intenção: O contraste central do episódio, em tela dividida: o raio de Xangô descendo, a lava de Aganju subindo, e o laço entre os dois (pai e filho, irmãos, conforme a versão).
Narração: L09 "Xangô é o fogo que cai do céu, e Aganju é o fogo que sobe da terra." L10 "Por isso, em muitas versões, os dois estão ligados, ora como pai e filho, ora como irmãos."
Imagem: NOVA B6_raio_e_lava.png
Prompt da imagem: Composição vertical dividida por uma diagonal de luz branco-dourada que vai do canto inferior esquerdo ao canto superior direito. Parte de cima, à esquerda: céu de nuvens de trovão violeta-azuladas com topos dourados e rosa, e um grande raio dourado-branco caindo do alto à esquerda em zigue-zague até a divisória, com anéis de luz em volta (luz, sem vermelho). Parte de baixo, à direita: chão de rocha cor de mel com uma rachadura larga de onde sobe, em fonte suave, um jato alto de lava como ouro derretido luminoso e translúcido com faíscas douradas subindo até a divisória, fumaça pérola. As duas luzes apontam uma para a outra pela diagonal, ainda sem se tocar, como espelhos. Sem pessoas, sem rosto. Raio entre x 150 e 450, y 250 e 850; jato de lava entre x 450 e 850, y 800 e 1150 (nada forte em x 678–930, y 1164–1500). Canto inferior direito: rocha calma. [ESTILO]. Referências ligadas: cor do raio e do céu ← ep14 B1_oyo_ceu.png; lava ← B5_lava_chao_rachando.png. Sem gente, sem armas, sem vermelho-sangue, sem preto.
Câmera (código): empurra devagar pelo centro: (0,5, 0,5, zoom 1,0) → (0,5, 0,56, zoom 1,2), ease in-out, 15,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: em L09 o raio aparece com flash dourado curto (sem estroboscopia) e a lava sobe em seguida; a diagonal pulsa em `sweep`; partículas douradas caindo à esquerda e subindo à direita; em L10 as duas luzes se alongam uma em direção à outra e a diagonal brilha.
Som: um trovão grave e curto à esquerda (do Xangô) e um rugido baixo de terra à direita; os dois afinam num acorde só em L10; música de ligação e força.
Continuidade: o raio é o do Ep. 14, 18 e 22; a lava é a do P5; leva ao P7 (as duas luzes se encontram).
Corte: seco.
Regras: raio e lava só como luz; Xangô sem corpo neste plano; luminoso. Ok.

### P07, Raio e lava juntos   [L11, L12] · ~65,0 a 77,1 s (estimado)
Intenção: A força do mundo em união: as duas luzes se encontram no centro e a terra aparece viva e bela.
Narração: L11 "Um traz o raio, o outro traz a lava, e juntos mostram a força do mundo." L12 "Cada montanha de fogo lembra que a terra também está viva."
Imagem: NOVA B7_duas_luzes_centro.png
Prompt da imagem: Paisagem aberta e vertical ao entardecer rosa e dourado: uma grande planície de rocha cor de mel e capim claro, com o vulcão alto à esquerda ao fundo e colinas verdes suaves à direita; no centro-esquerda, um raio dourado-branco descendo do céu encontra um jato de lava de ouro luminoso que sobe do chão, e na união forma uma única coluna de luz dourada e branca do chão ao céu, com anéis de luz se abrindo em círculos pela planície e faíscas douradas e pétalas de luz caindo; o capim em volta se acende em pontinhos dourados; nuvens com topos dourados abrindo-se em volta da coluna. Coluna entre x 300 e 600, y 250 e 1100; união em y 750. Canto inferior direito: capim e rocha calmos. [ESTILO]. Referências ligadas: lava e raio ← B6_raio_e_lava.png; vulcão ← B4_aganju_vulcao.png. Sem gente, sem preto, sem destruição, sem vermelho.
Câmera (código): recua e abre: (0,42, 0,55, zoom 1,5) → (0,5, 0,5, zoom 1,0), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: as duas luzes se aproximam 120 px em código e se fundem num flash dourado suave no meio de L11; anéis de luz em `rays_layer`; partículas; o brilho acalma em L12 (a luz baixa de 100% para 70%), a planície fica em paz.
Som: trovão e rugido se fundem num acorde grave e quente, depois silêncio com vento; em L12 (sussurrada) o som quase some; música de maravilha e calma.
Continuidade: as duas luzes do P6; o vulcão do P4; leva ao P8 (o amanhecer depois).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem gente; luz dourada; luminoso. Ok.

### P08, A brasa no cume   [L13] · ~78,5 a 82,0 s (estimado) + cartela
Intenção: A assinatura de Origens: a montanha em paz ao amanhecer, uma brasa viva no cume, e o rei minúsculo olhando; depois o gancho da Parte 27.
Narração: L13 "A saga da criação continua na Parte 27."
Imagem: NOVA B8_montanha_amanhecer.png
Prompt da imagem: Amanhecer rosa-pérola e dourado, plano geral vertical: a montanha-vulcão agora em paz, rocha cinza-lilás clara e marrom-mel com neblina de pérola em volta da base, a cratera apagada e, no cume, uma única brasa dourada pequena e viva, com um fio fino de fumaça pérola subindo reto; vale verde e capim molhado de orvalho embaixo, céu em degradê de azul-claro, rosa e dourado com nuvens suaves e pássaros pequenos; no primeiro plano à esquerda, bem pequeno, Aganju de costas, de pé, olhando o cume, coroa baixa de cobre, pano marrom-avermelhado, oxê de cobre junto à perna com as lâminas para baixo. Brasa em y 450 (x 480); Aganju entre y 1000 e 1300 (x 120 a 260). Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Aganju → C_aganju.png (de costas, pequeno); montanha ← B4_aganju_vulcao.png. Sem gente em volta, sem rosto, sem preto, sem destruição.
Câmera (código): sobe de baixo para o cume: (0,42, 0,75, zoom 1,0) → (0,46, 0,38, zoom 1,25), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: a brasa do cume pisca devagar (glow dourado); o fio de fumaça balança; `sweep` dourado do nascer do sol; pássaros em partículas; fade suave para dourado na cartela.
Som: manhã de vento fino e pássaros; uma nota grave e quente quando a brasa acende; silêncio na cartela; música calma e reverente.
Continuidade: a montanha do P4, agora apagada; Aganju minúsculo como na assinatura da série; fecha o episódio e cita a Parte 27.
Corte: fade para a cartela final.
Regras: sem rito, sem prece; olhando a montanha, parado; luminoso. Ok.

## 5. Notas para o Vinicius
1. Cor de Aganju: o roteiro e `PERSONAGENS.md` propõem "brasa escura e laranja de lava, ferro-negro" (cor do canal). Pela regra do dono usei a cor pública (Xangô Aganjú: vermelho, branco e marrom, cobre) com a lava só no cenário. A fonte da cor pública do Aganjú em `REFERENCIAS_VISUAIS.md` está marcada "não confirmada": confirmar antes de gerar a folha.
2. "Noite" e "vermelho" do roteiro viraram entardecer e luz dourada-âmbar; o roteiro pedia "brilho vermelho vindo do chão" (P1) e "montanha apagada" (P8), que ficaram como luz dourada e brasa pequena.
3. Gancho: a cartela do Ep. 50 já diz "NA PARTE 27" e a L13 deste episódio também; entre os dois fica este Origens e, depois dele, a série Nações (Ep. 52 a 55). Conferir se o gancho "Parte 27" continua certo na ordem final de publicação.

# Decupagem anime80 · Ep. 11, Origens: Ogum, o ferreiro guerreiro

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep11/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Forja e mata sempre luminosas (luz da manhã entrando, brasa laranja e faíscas azul-claras), nunca escuras.

## 1. Ficha do episódio
- Série: Origens: Ogum (par do Ep. 10, A Criação Parte 6; na série Origens vem depois do Ep. 9, Exu). Título: "Ogum, o ferreiro guerreiro". Duração estimada: ~72,7 s de fala + 7 s de cartela = ~80,1 s (alvo 1:10 a 1:30). 152 palavras.
- 9 planos (o P3 do roteiro, "martelando + facão, enxada e lança", vira dois planos: o ferreiro e as ferramentas prontas com o povo).
- Continuidade: Ogum igual ao do Ep. 10 (azul-escuro, mariô, àdá). Aqui ele aparece antes da mata; o fim do episódio (trilha aberta na mata) abre a porta para o Ep. 12 / Parte 7 pela cartela.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Ogum | `episodios/ep10/anime80/arte/cenarios/C_ogum.png` | CRIAR FOLHA (ficha pronta em `PERSONAGENS_ANIME80.md` 4.5, gerada no Ep. 10; se o Ep. 11 sair antes, gerar a folha primeiro). Cabeça raspada, pele lisa SEM marcas, azul-escuro #1F3A68 + ferro #6E7B8B, mariô dourado, contas azul-escuras, àdá na mão direita |
| Povo de Irê (lavradora, caçador; P4) | `episodios/ep06/anime80/arte/cenarios/C_homem_barro.png` e `C_mulher_barro.png` (estilo e rosto; vestidos de algodão cru, ocre, índigo) | CRIAR FOLHA (Ep. 6); variação vestida conforme `PERSONAGENS_ANIME80.md` 4.14, sem vermelho puro e sem azul-escuro |
| Coroa de Irê (objeto, P7) | sem ficha | adereço novo: coroa simples de contas azul-escuras e ferro, franja curta de mariô dourado, pousada sobre assento de madeira; nunca na cabeça de Ogum nem com cruz/forma europeia. Anotar na ficha do Ogum |
| Outros | nenhum | Olodumarê e Obatalá não aparecem |

Nota de ficha: no P3 Ogum bate o ferro com um martelo de forja na direita (o àdá, pronto, fica pendurado no fundo); nos demais planos com personagem a ferramenta é o àdá na mão direita, como na folha.

## 3. Lista de imagens
Novas (9), em `episodios/ep11/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_forja_acesa.png | P1 |
| B2_ire_amanhecer.png | P2 |
| B3_ogum_martelando.png | P3 |
| B4_ferros_prontos.png | P4 |
| B5_ogum_ada.png | P5 |
| B6_ogum_forja_azul.png | P6 |
| B7_rosto_coroa.png | P7 |
| B8_ogum_caminha.png | P8 |
| B9_trilha_fim_dia.png | P9 |
Reaproveitadas: nenhuma imagem pronta serve (forja e Irê são lugares novos). Cel opcional: `C_ogum.png` no P8. Se o orçamento apertar: cortar B4 (P4 vira zoom na B3, sem povo) e ficar com 8 novas.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OGUM, O" / "FERREIRO" / "GUERREIRO" (branco, 70), nos primeiros 4 s do P1.
- Legenda dourada de nome: "Irê" em L03, "Ogum" em L03.
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 7" / "O DIA EM QUE O CÉU SE AFASTOU DA TERRA" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (7 s).

---

### P01, A forja que não apaga   [L01, L02] · ~0,0 a 13,8 s (estimado)
Intenção: apresentar o ferreiro pelo fogo: a brasa viva, calorosa, num lugar de trabalho.
Narração: L01 "Havia um ferreiro que ninguém igualava, e o fogo da sua forja nunca se apagava." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_forja_acesa.png
Prompt da imagem: Interior de uma forja de barro de manhã, luminoso e acolhedor. Parede de barro ocre com uma abertura larga à esquerda por onde entra luz dourada do amanhecer. No centro-esquerda, uma fornalha baixa de barro com brasa laranja viva e carvão incandescente, faíscas azul-claras (pontos de luz) subindo; ao lado, foles de couro e madeira; em primeiro plano à esquerda uma bigorna de ferro com um martelo pousado; na parede, facão, enxada e ponta de lança de caça penduradas. Sem personagem. Fumaça fina e clara. A brasa fica no centro-esquerda (y 700 a 1000); canto inferior direito: chão de terra batida calmo. [ESTILO]. Sem pessoas.
Câmera (código): avança até a brasa: (0,5, 0,5, zoom 1,0) → (0,42, 0,52, zoom 1,6), ease in-out, 13,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; glow laranja pulsando na brasa; faíscas azul-claras (partículas subindo); fumaça clara.
Som: crepitar de brasa, fole respirando, martelo ao longe; sino quando o título entra.
Continuidade: primeira imagem do episódio; a bigorna e o fole voltam no P3 e P6.
Corte: seco (virada de cenário após a pausa longa).
Regras: fogo só dentro da forja; luminoso. Ok.

### P02, Irê ao amanhecer   [L03] · ~15,6 a 20,8 s (estimado)
Intenção: situar a cidade onde o ferreiro era rei: viva, pacífica, com a forja no meio da rua.
Narração: L03 "Numa das versões, esse ferreiro era Ogum, rei da cidade de Irê."
Imagem: NOVA B2_ire_amanhecer.png
Prompt da imagem: A cidade de Irê ao amanhecer, vista de cima e levemente inclinada: rua larga de terra batida descendo do alto à esquerda para o centro, casas de barro ocre com telhados de palha, muros baixos, pessoas minúsculas caminhando e levando cestos e cabaças d'água (só vida cotidiana), fios finos de fumaça. Na rua, ao centro-esquerda embaixo, uma casa maior de porta larga aberta com fumaça azulada: a forja. Céu rosa e dourado. Canto inferior direito: chão da rua calmo. [ESTILO]. Sem personagens nomeados.
Câmera (código): plana e desce a rua até a porta da forja: (0,5, 0,25, zoom 1,0) → (0,35, 0,68, zoom 1,5), ease in-out, 5,2 s.
Cel: nenhum.
Luz e efeitos: partículas de poeira quente; fio de fumaça subindo; legenda dourada "Irê" e "Ogum" na fala.
Som: cidade acordando (galos, vozes ao longe), vento leve.
Continuidade: a porta da forja do final do P2 é a do P1.
Corte: seco.
Regras: sem rito; gente só andando; luminoso. Ok.

### P03, O ferreiro e o martelo   [L04] · ~21,1 a 27,2 s (estimado)
Intenção: mostrar o ofício: força calma, ritmo, o ferro nascendo.
Narração: L04 "Ele fazia facões, enxadas e lanças, e ensinava a todos o valor do ferro."
Imagem: NOVA B3_ogum_martelando.png
Prompt da imagem: Close em contra-plongée de Ogum batendo ferro incandescente na bigorna: braço direito erguido no alto com um martelo de ferro, mão esquerda segurando com uma pinça uma barra de ferro laranja sobre a bigorna. Braços de ferreiro musculosos, pele marrom-escura lisa, sem marcas, mariô dourado nos braços e no pescoço, rosto de perfil no terço de cima à esquerda (y 400 a 800), concentrado e sereno, nunca irado. Faíscas douradas e azuis saem da barra. Ao fundo desfocado a forja luminosa, com um facão (àdá) pendurado. Canto inferior direito: bigorna e chão calmos. [ESTILO]. Sem sangue. Referências ligadas: Ogum → C_ogum.png (ver PERSONAGENS_ANIME80.md 4.5).
Câmera (código): baixa, empurra: (0,45, 0,6, zoom 1,1) → (0,5, 0,42, zoom 1,4), ease in-out, 6,1 s; micro-tremida de 3 px a cada batida (ritmo ~2 por segundo).
Cel: nenhum.
Luz e efeitos: faíscas (partículas) a cada batida; glow laranja na barra; glints no ferro e nas contas; mariô balançando a 12 fps.
Som: martelo ritmado na bigorna (ding, ding), fole, chiado de ferro; sem música até o fim da fala.
Continuidade: primeira aparição de Ogum; o martelo substitui o àdá na mão direita só neste plano.
Corte: seco.
Regras: martelo é ferramenta; sem violência; luminoso. Ok.

### P04, Facão, enxada e lança prontos   [L05] · ~27,6 a 33,2 s (estimado)
Intenção: o ferro serve ao povo: sem ele o trabalho para.
Narração: L05 "Os caçadores o procuravam, os lavradores também. Sem ferro, o trabalho não andava."
Imagem: NOVA B4_ferros_prontos.png
Prompt da imagem: Entrada da forja em plano médio: sobre uma bancada de madeira, um facão novo, uma enxada de lâmina larga e uma ponta de lança de caça com haste de madeira, tudo de ferro recém-forjado, brilhando com luz dourada. À esquerda, de costas e de perfil, dois figurantes do povo de Irê em roupas de algodão cru e ocre: uma lavradora de ojá cru com a enxada velha e rachada na mão, e um caçador de pano ocre, esperando sua vez com as mãos estendidas. Ogum não aparece. Objetos no centro-esquerda, canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: figurantes → C_mulher_barro.png e C_homem_barro.png (só rosto e estilo; vestidos de cru, ocre, índigo; sem vermelho, sem azul-escuro). Sem armas apontadas.
Câmera (código): pan da esquerda para a direita passando pelos três ferros: (0,3, 0,55, zoom 1,1) → (0,62, 0,5, zoom 1,3), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: glints no ferro novo (um por objeto, em sequência); partículas de poeira dourada; sweep de luz sobre a bancada.
Som: ferro encostando em ferro (tilintar), passos de gente chegando, galinhas ao longe.
Continuidade: mesma bancada e mesma luz da forja do P1 e P3; a lança é de caça, só ferramenta.
Corte: seco.
Regras: lança como ferramenta de caça, sem ameaça; luminoso. Ok.

### P05, O guerreiro de Irê   [L06] · ~33,6 a 37,9 s (estimado)
Intenção: coragem calma de quem protege o povo.
Narração: L06 "Ogum era guerreiro, e defendia o seu povo com coragem."
Imagem: NOVA B5_ogum_ada.png
Prompt da imagem: Ogum de frente, em contra-plongée suave, do joelho à cabeça, centro-esquerda. Forte, ombros largos, cabeça raspada, pele marrom-escura lisa sem marcas, olhar firme e sereno voltado à frente. Calça curta e faixa azul-escuro #1F3A68, torso nu, mariô dourado no pescoço, na cintura e nos braços, duas voltas de contas azul-escuras, braceletes de ferro. Àdá (facão largo de ferro) na mão direita, ponta para baixo, em repouso. Atrás dele, desfocados e pequenos, a rua de Irê com casas de barro e gente caminhando em paz, sob a luz da manhã; ele está entre o povo e o horizonte. Rosto entre y 400 e 800. Canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png.
Câmera (código): sobe do facão ao rosto: (0,5, 0,66, zoom 1,2) → (0,5, 0,4, zoom 1,2), ease in-out, 4,3 s.
Cel: nenhum.
Luz e efeitos: glints no ferro e nas contas; faixa de luz azul-clara (sweep) no tecido; mariô balançando; partículas de poeira dourada.
Som: passo firme, tilintar de contas, vento leve; nota grave suave de coragem.
Continuidade: mesmo Ogum do P3, agora de corpo inteiro e com o àdá.
Corte: seco.
Regras: facão em repouso, sem ameaça; sem armadura; luminoso. Ok.

### P06, O senhor do ferro, em azul-escuro   [L07, L08] · ~38,3 a 50,8 s (estimado)
Intenção: o retrato: ferro, forja, caminhos e o azul-escuro que o define.
Narração: L07 "Por isso o chamam de senhor do ferro, da forja e dos caminhos." L08 "Seu passo era firme, seu olhar era duro, e o azul-escuro era a sua cor."
Imagem: NOVA B6_ogum_forja_azul.png
Prompt da imagem: Ogum no centro da forja, de corpo inteiro, em três quartos, no centro-esquerda, passo firme. Calça curta e faixa azul-escuro #1F3A68 bem visíveis contra a brasa laranja da fornalha atrás dele, mariô dourado, contas azul-escuras, braceletes de ferro. Na mão direita o àdá recém-forjado brilhando com luz azul-clara e dourada, com pequenas faíscas azuis. Bigorna e fole ao lado, luz do amanhecer entrando pela porta. Cabeça entre y 400 e 800. Canto inferior direito: chão de terra calmo. [ESTILO]. Referências ligadas: Ogum → C_ogum.png. Sem sangue, sem armadura.
Câmera (código): orbita lenta: (0,42, 0,5, zoom 1,05) → (0,58, 0,48, zoom 1,3), ease in-out, 12,5 s.
Cel: nenhum.
Luz e efeitos: brilho que corre pelo ferro em L07 (sweep azul-claro); glints azuis no azul-escuro em L08; glow laranja da brasa; partículas.
Som: harmonia calma e firme, tilintar de ferro, brasa crepitando.
Continuidade: mesmo traje do P5; a forja é a do P1.
Corte: seco.
Regras: luminoso; só ferramenta. Ok.

### P07, Mais silêncio que coroa   [L09] · ~51,2 a 56,8 s (estimado)
Intenção: interioridade: o rei que prefere o trabalho.
Narração: L09 "Mas Ogum gostava mais do silêncio e do trabalho do que da coroa."
Imagem: NOVA B7_rosto_coroa.png
Prompt da imagem: Close do rosto de Ogum em três quartos, no centro-esquerda (olhos em y 500 a 650), cabeça raspada, pele marrom-escura lisa sem marcas, expressão silenciosa e serena de quem prefere outra coisa, olhando de lado para a direita. À direita, num assento baixo de madeira, uma coroa simples de contas azul-escuras e ferro com franja curta de mariô dourado, pousada e intocada, a uns y 700 a 900 (acima da janela de Libras). Fundo desfocado: a forja com brasa e luz dourada. Pescoço com mariô dourado e contas azuis. Canto inferior direito: madeira e chão calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png. A coroa não é de forma europeia, sem cruz.
Câmera (código): fecha lenta: (0,45, 0,45, zoom 1,0) → (0,42, 0,38, zoom 1,35), ease in-out, 5,7 s.
Cel: nenhum.
Luz e efeitos: glow dourado suave na coroa; brasa desfocada ao fundo com partículas lentas; glint na conta.
Som: quase silêncio: brasa baixinho, uma respiração do fole; nota longa e quente.
Continuidade: mesmo Ogum, sem a coroa na cabeça.
Corte: seco.
Regras: sem drama sombrio; luminoso. Ok.

### P08, O caminho para a mata   [L10, L11] · ~57,2 a 67,5 s (estimado)
Intenção: partida serena, sem fuga e sem tristeza: um homem cansado que escolhe a mata.
Narração: L10 "Dizem que, um dia, cansado, deixou o trono e se recolheu à mata." L11 "Ali, entre as árvores, o ferro continuou a abrir caminhos."
Imagem: NOVA B8_ogum_caminha.png
Prompt da imagem: Ogum visto de costas, corpo inteiro, no centro-esquerda, caminhando sozinho por uma estrada de terra que sai de Irê (pequena e dourada ao longe, atrás, com muros e telhados de palha) em direção a uma mata verde-esmeralda e luminosa, cujas árvores se abrem como um portal de folhas com luz dourada atravessando. Ombros relaxados, passo largo e calmo, àdá na mão direita ao lado do corpo, mariô balançando, azul-escuro da calça e da faixa visível. Luz da tarde dourada. Cabeça no terço de cima (y 450 a 750). Canto inferior direito: capim e estrada calmos. [ESTILO]. Referências ligadas: Ogum → C_ogum.png.
Câmera (código): acompanha de costas (travelling atrás): (0,5, 0,55, zoom 1,0) → (0,5, 0,45, zoom 1,4), ease in-out, 10,3 s; leve sobe e desce de 6 px a 12 fps no passo.
Cel: opcional `C_ogum.png` de costas só se a folha trouxer essa pose; senão só a imagem.
Luz e efeitos: raios dourados entre as árvores (rays_layer); folhas e pólen em partículas; glints no ferro.
Som: passos na terra, vento, farfalhar de folhas se abrindo; silêncio de Irê ao longe.
Continuidade: o Ogum azul-escuro do P6, agora fora da cidade; a mata é a do Ep. 10 (luminosa).
Corte: seco.
Regras: retirada sem violência nem culpa (versões de fúria ficam de fora); luminoso. Ok.

### P09, A trilha ao fim do dia   [L12] · ~69,3 a 72,7 s (estimado)
Intenção: fecho: o ferro segue abrindo caminhos mesmo sem ele em quadro.
Narração: L12 "A saga da criação continua na Parte 7."
Imagem: NOVA B9_trilha_fim_dia.png
Prompt da imagem: Trilha estreita aberta na mata ao fim do dia, em perspectiva, centro-esquerda, luz dourada de fim de tarde entrando entre troncos e folhas (verde-esmeralda e dourado, nunca escuro). Encostado no tronco de uma grande árvore à esquerda da trilha, um àdá (facão largo de ferro) com lâmina brilhando em azul e dourado e cabo envolto em fibra, deixado em repouso. Ninguém em quadro; marcas de passos leves na trilha. Ao fundo a trilha segue até um clarão dourado. Canto inferior direito: folhas e chão calmos. [ESTILO]. Sem personagens.
Câmera (código): sobe e afasta: (0,5, 0,7, zoom 1,3) → (0,5, 0,3, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: brilho no ferro (sweep azul-claro); partículas douradas descendo; fade suave para dourado na cartela.
Som: nota longa suspensa, vento nas folhas; silêncio na cartela.
Continuidade: fecha o episódio; ponte pela cartela para a Parte 7.
Corte: fade suave para a cartela final.
Regras: facão só como ferramenta em repouso; luminoso, nunca sombrio. Ok.

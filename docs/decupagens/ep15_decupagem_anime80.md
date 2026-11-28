# Decupagem anime80 · Ep. 15, Origens: Xangô, o filho do trovão

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep15/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas. Nota: o roteiro marca a pausa longa "após L03"; aqui ela vai depois de L02 ("Essa história vem do povo iorubá..."), a virada de cenário dos outros episódios; o tempo total é o mesmo (ver dúvida 2).

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Tempestade sempre com topos de nuvem dourados e relâmpagos dourado-brancos, céu claro nos vãos, nunca noite fechada.

## 1. Ficha do episódio
- Série: Origens: Xangô. Título: "Xangô, o filho do trovão". Duração estimada: ~72,3 s de fala + 7 s de cartela = ~79,7 s (alvo 1:10 a 1:30). 151 palavras.
- 9 planos (o P5 do roteiro, "chega aos muros e depois no trono", vira dois: a chegada e o trono).
- Continuidade: Origens ímpar, depois do Ep. 13 (Oxaguiã); mesma assinatura (título "ORIGENS", herói final olhando o horizonte). Pareia com o Ep. 14 (Parte 8): reaproveita o trono (P6 = `ep14/.../B3_xango_trono.png`) e o oxê (P8 = `ep14/.../B5_oxe_close.png`), então o Ep. 14 precisa estar gerado antes. Oduduwa (Ep. 2 a 5) reaparece só como herança, em silhueta. Fecha ligando à Parte 9.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Xangô adulto (P5 a P9) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA (Ep. 14, ficha 4.7; sem marcas faciais por ora) |
| Xangô menino (P1, P3) | `episodios/ep15/anime80/arte/cenarios/C_xango_menino.png` | CRIAR FOLHA (sem ficha no PERSONAGENS_ANIME80.md). Descrição baseada em `PERSONAGENS.md` ("infância de Xangô" usa o corpo de criança, ~8 anos, e a cor do filho é o vermelho que ele carrega depois): menino de ~8 anos, pele marrom-escura, cabelo curto crespo, rosto vivo e atento, pano de algodão cru #D8C7A3 na cintura com uma faixa vermelha #C1272D estreita, sem coroa, sem oxê, sem adorno, descalço. Mesmo estilo e mesma luz dos adultos |
| Xangô jovem (P4) | variante de `episodios/ep14/anime80/arte/cenarios/C_xango.png` | usar a folha do adulto com ~20 anos (mais magro, sem coroa e sem oxê, pano vermelho e branco curto). Opcional: folha própria `C_xango_jovem.png` (sem ficha) |
| Oraniã (P2) | `episodios/ep15/anime80/arte/cenarios/C_orania.png` | CRIAR FOLHA (ficha 4.8, revista em 25/11: linhagem branca do Oduduwa novo): ~25 anos, magro e forte, cabeça raspada, adê pequeno de contas brancas com uma pombinha, sem chorão (sem véu e sem franja), capa de viagem branco-cru #EFE6D8, faixa branca, prata, espada curta SEMPRE embainhada na mão direita (item a conferir; pode sair se o orçamento pedir) |
| Oduduwa (P2, só silhueta) | `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png` | REFAZER FOLHA (ficha 3.2: todo branco e prata, adê cônico com 3 pombinhas e chorão fino, concha nas duas mãos) |
| Mãe de Xangô (P3) | `episodios/ep15/anime80/arte/cenarios/C_mae_xango.png` | CRIAR FOLHA (ficha 4.9): ojá cru, pano índigo desbotado com barra ocre, sem vermelho, sem ouro, sem coroa; pose nunca de Nossa Senhora |
| Povo de Oyó (P5) | `ep14/.../C_povo_oyo_homem.png` e `C_povo_oyo_mulher.png` | CRIAR FOLHA (Ep. 14) |

## 3. Lista de imagens
Novas (7), em `episodios/ep15/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_menino_tempestade.png | P1 |
| B2_orania_ife.png | P2 |
| B3_estrada_tapa.png | P3 |
| B4_xango_jovem_forca.png | P4 |
| B5_xango_chega_oyo.png | P5 |
| B6_trovao_passos.png | P7 |
| B7_xango_horizonte.png | P9 |
Reaproveitadas: P6 = `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B3_xango_trono.png`; P8 = `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B5_oxe_close.png`. As três idades (menino P3, jovem P4, adulto P5) são o "cresce em dissolves" do roteiro, distribuídas em planos vizinhos com fusão cruzada.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "XANGÔ, O FILHO" / "DO TROVÃO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Oraniã" e "Oyó" em L03, "Oduduwa" em L04, "Tapa" em L05, "alafim" em L08, "oxê" em L11.
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 9" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O menino e a tempestade   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: o começo íntimo: uma criança diante de um céu enorme que ainda não entende.
Narração: L01 "Antes de ser rei, o filho do trovão foi um menino." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_menino_tempestade.png
Prompt da imagem: Visto por trás, um menino pequeno de uns 8 anos (Xangô criança), em pé num campo de capim alto da terra de Tapa, no centro-esquerda (cabeça em y 700 a 900, corpo pequeno diante da paisagem), olhando ao longe uma tempestade: nuvens azul-violeta com topos dourados e relâmpagos finos dourado-brancos, luz do sol entrando pela esquerda. Pele marrom-escura, cabelo curto crespo, pano de algodão cru na cintura com uma faixa vermelha estreita, descalço, braços soltos; vento no capim e no pano. Claro e vivo, sem escuridão. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: menino → C_xango_menino.png (CRIAR FOLHA).
Câmera (código): atrás dele, plano aberto, empurra lento: (0,45, 0,55, zoom 1,0) → (0,45, 0,6, zoom 1,35), ease in-out, 12,1 s.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; um relâmpago pequeno ao longe (flash curto); capim e pano ao vento a 12 fps; partículas de poeira e pólen.
Som: trovão distante e baixo, vento no capim; sino quando o título entra.
Continuidade: primeira aparição do menino; o mesmo capim e a mesma luz do P3.
Corte: seco (virada de cenário após a pausa longa).
Regras: criança em paisagem, sem perigo; luminoso. Ok.

### P02, Sangue de reis   [L03, L04] · ~13,8 a 27,2 s (estimado)
Intenção: mostrar a origem: pai príncipe, avô rei, e a ponte com Ifé.
Narração: L03 "Na versão de Johnson, ele nasceu filho de Oraniã, o príncipe que fundou Oyó." L04 "Oraniã era filho de Oduduwa, o rei de Ifé, então o menino tinha sangue de reis."
Imagem: NOVA B2_orania_ife.png
Prompt da imagem: Oraniã de pé, corpo inteiro em câmera baixa, no centro-esquerda, diante dos muros de Ifé: muros altos de barro terracota com portão arqueado e telhados de palha, luz dourada do fim da tarde. Príncipe jovem de ~25 anos, magro e forte, cabeça raspada, pele marrom-escura, rosto sereno e régio com linhas verticais finas de Ifé nas têmporas, adê pequeno de contas brancas com uma pombinha, sem chorão, capa de viagem branco-cru sobre um ombro, faixa branca, uma volta de contas brancas, braçadeira de prata, descalço; espada curta embainhada na mão direita junto ao corpo, ponta para baixo. Acima do portão, no alto à direita, em silhueta luminosa translúcida, Oduduwa (todo de branco, adê cônico de contas brancas com três pombinhas e chorão fino, concha espiral nas duas mãos, de frente), maior e dourado como um retrato de herança. Rosto de Oraniã entre y 400 e 800. Canto inferior direito: chão calmo. [ESTILO]. Referências ligadas: Oraniã → C_orania.png; Oduduwa → ep02/anime80/arte/cenarios/C_oduduwa.png (só a silhueta, sem detalhes). Oraniã é mais jovem e mais magro que Oduduwa.
Câmera (código): baixa e lenta: (0,5, 0,62, zoom 1,1) → (0,5, 0,42, zoom 1,3), ease in-out, 13,4 s.
Cel: nenhum.
Luz e efeitos: silhueta de Oduduwa em fade-in dourado em L04 (glow, 1 s); glints na prata e nas contas; capa ao vento a 12 fps; partículas douradas. Legendas douradas "Oraniã", "Oyó", "Oduduwa".
Som: vento, cidade ao longe, sino régio suave; nota grave de herança em L04.
Continuidade: Ifé dos Ep. 2 a 5 (terra terracota); Oduduwa em silhueta como no Ep. 4 refeito (ficha 3.2, branco); Oraniã é o pai do menino do P1.
Corte: seco.
Regras: espada só embainhada; sem violência; luminoso. Ok.

### P03, A estrada para Tapa   [L05] · ~27,6 a 34,5 s (estimado)
Intenção: infância longe de casa: ternura e viagem, sem drama.
Narração: L05 "A mãe do menino vinha de Tapa, uma terra distante, e foi lá que ele cresceu."
Imagem: NOVA B3_estrada_tapa.png
Prompt da imagem: Estrada de terra alaranjada atravessando uma savana verde-dourada rumo a uma terra distante de colinas azuladas com casinhas de barro minúsculas no horizonte (Tapa), céu azul com nuvens douradas e uma tempestade ao longe, clara. Em primeiro plano, caminhando lado a lado, de perfil, no centro-esquerda, uma mulher adulta de ~30 anos de ojá de algodão cru, pano longo índigo desbotado com barra ocre e pano cru cruzado no peito, com a mão no ombro de um menino de ~8 anos (pano cru com faixa vermelha estreita), ambos descalços, passo calmo; ela olha à frente. Cabeças entre y 600 e 900. Canto inferior direito: estrada e capim calmos. [ESTILO]. Referências ligadas: mãe → C_mae_xango.png; menino → C_xango_menino.png. Sem pose de Nossa Senhora, sem criança no colo, sem halo, sem manto azul.
Câmera (código): acompanha de lado, pan na direção do passeio: (0,7, 0,55, zoom 1,15) → (0,3, 0,55, zoom 1,3), ease in-out, 7,0 s.
Cel: opcional: `C_mae_xango.png` e `C_xango_menino.png` caminhando (12 fps, sobe e desce de 6 px) sobre fundo sem eles, só se as folhas trouxerem essa pose.
Luz e efeitos: poeira da estrada em partículas; sweep de luz do sol baixo; glow dourado nos panos; legenda dourada "Tapa".
Som: passos na terra, vento, pássaros ao longe; trovão distante e suave.
Continuidade: o menino do P1 já tem a faixa vermelha; o capim e a luz do P1.
Corte: fusão cruzada de 1,2 s (o menino se dissolve em jovem, P4).
Regras: mulher digna, sem realeza e sem vermelho; luminoso. Ok.

### P04, Força e temperamento   [L06] · ~34,9 a 40,5 s (estimado)
Intenção: crescer: o menino vira jovem de fôlego grande e olhar ardente.
Narração: L06 "Dizem que, desde jovem, ele se destacava pela força e pelo temperamento ardente."
Imagem: NOVA B4_xango_jovem_forca.png
Prompt da imagem: Xangô jovem, de uns 20 anos, forte e esguio, caminhando de frente nos campos de Tapa e carregando sobre os ombros um grande tronco de árvore, no centro-esquerda, sorriso aberto e olhar intenso de quem tem fogo por dentro. Pele marrom-escura, cabelo curto, sem marcas faciais, sem coroa, sem oxê; pano vermelho e branco curto na cintura, faixa branca cruzada, uma volta de contas vermelhas e brancas. Céu cada vez mais carregado, em laranja-dourado e violeta, com um relâmpago pequeno atrás dele; capim ao vento. Rosto entre y 400 e 800. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png (versão mais jovem, sem coroa e sem oxê).
Câmera (código): câmera fixa com empurrão mínimo: (0,5, 0,5, zoom 1,0) → (0,5, 0,47, zoom 1,15), ease in-out, 5,7 s; fusão cruzada de 1,2 s no começo vinda do P3 (menino).
Cel: nenhum.
Luz e efeitos: relâmpago pequeno (flash curto) em L06; glints nas contas; capim ao vento; partículas laranja-douradas.
Som: trovão baixo que cresce, vento, passos pesados e ritmados.
Continuidade: o mesmo rosto do menino (traços), agora jovem; o céu carrega em relação ao P3.
Corte: fusão cruzada de 1,2 s para o adulto (P5).
Regras: tronco como prova de força, sem violência; luminoso. Ok.

### P05, A volta a Oyó   [L07] · ~40,9 a 45,7 s (estimado)
Intenção: o regresso: orgulho tranquilo diante dos muros do pai.
Narração: L07 "Quando chegou a hora, voltou para a terra do pai, Oyó."
Imagem: NOVA B5_xango_chega_oyo.png
Prompt da imagem: Xangô de uns 25 anos chegando de frente aos muros de Oyó, caminhando para o espectador no centro-esquerda, passo firme, pano vermelho e branco, capa curta vermelha, faixa branca, contas vermelhas e brancas, cobre, sem coroa e sem oxê (as mãos soltas), sem marcas faciais, olhar sereno e orgulhoso. Atrás dele o grande portão de Oyó se abre: muros claros e telhados de palha, com pessoas do povo (algodão cru, ocre, índigo) parando para olhar, gestos de surpresa e alegria. Céu azul com um relâmpago dourado minúsculo. Rosto entre y 400 e 800. Canto inferior direito: chão da estrada calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png (sem coroa e sem oxê); povo → C_povo_oyo_homem.png e C_povo_oyo_mulher.png; cenário ← ep12/.../B7_estrada_oyo.png.
Câmera (código): câmera frontal, recua à frente dele: (0,5, 0,5, zoom 1,3) → (0,5, 0,5, zoom 1,0), ease out, 4,8 s.
Cel: nenhum.
Luz e efeitos: glow dourado nas bordas do pano; capa ao vento a 12 fps; partículas de poeira dourada; legenda dourada "Oyó" ao fim.
Som: passos firmes, murmúrio do povo, tilintar de contas; trovão leve.
Continuidade: adulto jovem da folha do Ep. 14; Oyó dos Ep. 12 e 14.
Corte: seco.
Regras: sem oxê ainda (ele vem como sinal do trono, no P8); luminoso. Ok.

### P06, O rei no trono   [L08] · ~46,0 a 49,1 s (estimado)
Intenção: a coroação silenciosa: o filho do trovão torna-se alafim.
Narração: L08 "Lá, tornou-se alafim, o rei da cidade."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B3_xango_trono.png`
Câmera (código): empurra devagar: (0,5, 0,6, zoom 1,0) → (0,5, 0,42, zoom 1,35), ease in-out, 3,0 s.
Cel: nenhum.
Luz e efeitos: feixe de luz dourada (rays_layer); glints no cobre; partículas de poeira dourada; legenda dourada "alafim".
Som: silêncio solene, eco do salão; um acorde curto de coroação.
Continuidade: o trono e o traje do Ep. 14; a coroa, aqui, é nova na cabeça dele.
Corte: seco.
Regras: oxê em repouso; luminoso. Ok.

### P07, O trovão a cada passo   [L09, L10] · ~49,4 a 60,2 s (estimado)
Intenção: a resposta à pergunta: o céu o reconhece.
Narração: L09 "Mas por que o chamam de filho do trovão?" L10 "Nas histórias, o trovão acompanha cada passo de Xangô, como se o céu o reconhecesse."
Imagem: NOVA B6_trovao_passos.png
Prompt da imagem: Xangô, agora rei, caminhando por uma avenida de Oyó em câmera muito baixa, de frente no centro-esquerda: coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha, pano vermelho e branco, oxê apoiado no ombro direito, queixo erguido, rosto iluminado de baixo pela luz dourada dos raios, sem marcas faciais. Cada pegada dele deixa um pequeno círculo de luz dourada na terra; atrás e acima, relâmpagos dourado-brancos riscam um céu de nuvens com topos dourados, que parecem acompanhá-lo; pessoas do povo pequenas dos dois lados, olhando admiradas. Claro, nunca sombrio. Rosto entre y 400 e 800. Canto inferior direito: avenida calma. [ESTILO]. Referências ligadas: Xangô → C_xango.png.
Câmera (código): de baixo, sobe devagar: (0,5, 0,7, zoom 1,2) → (0,5, 0,42, zoom 1,3), ease in-out, 10,8 s; tremida leve de 6 px a cada trovão (3 vezes, no passo).
Cel: nenhum.
Luz e efeitos: flashes brancos curtos nos trovões; círculos de luz sob os pés (partículas em anel); glow vermelho-dourado; glints no cobre.
Som: passos pesados seguidos de trovão (um para cada passo, 3 vezes), vento, nota majestosa.
Continuidade: mesmo rei do P6; trajes do Ep. 14.
Corte: seco.
Regras: raio só como luz; sem fogo; luminoso. Ok.

### P08, O oxê, sinal da força   [L11] · ~60,6 a 67,1 s (estimado)
Intenção: o símbolo que fica: força e justiça.
Narração: L11 "Seu machado de duas lâminas, o oxê, ficou como sinal dessa força e dessa justiça."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B5_oxe_close.png`
Câmera (código): gira devagar com mais zoom que no Ep. 14: (0,62, 0,5, zoom 1,2) → (0,4, 0,45, zoom 1,5), ease in-out, 6,5 s (outro percurso, para não parecer repetição).
Cel: nenhum.
Luz e efeitos: brilho que corre pelas lâminas (sweep cobre-dourado); glints; partículas douradas; legenda dourada "oxê".
Som: "shing" suave, brilho cristalino; trovão baixo.
Continuidade: o oxê que o P7 mostrava no ombro, agora em close.
Corte: seco.
Regras: oxê só como símbolo, em repouso. Ok.

### P09, O rei e o horizonte   [L12] · ~68,8 a 72,3 s (estimado)
Intenção: fecho: o rei olhando para longe, com o céu ao seu lado.
Narração: L12 "A saga da criação continua na Parte 9."
Imagem: NOVA B7_xango_horizonte.png
Prompt da imagem: Xangô, rei, de costas e em três quartos, de pé no alto de um terraço ou muralha do palácio de Oyó, no centro-esquerda, olhando o horizonte dourado ao pôr do sol; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha e pano vermelho e branco ao vento, oxê apoiado ao lado do corpo na mão direita. Abaixo, Oyó com telhados de palha e muros claros em luz dourada; no céu ao fundo, nuvens com topos dourados e um relâmpago minúsculo. Sem marcas faciais. Cabeça entre y 450 e 750. Canto inferior direito: terraço e céu calmos. [ESTILO]. Referências ligadas: Xangô → C_xango.png.
Câmera (código): recua: (0,5, 0,45, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: capa e pano ao vento (deslocamento senoidal a 12 fps); glow dourado do pôr do sol; glints no cobre; partículas; fade suave para dourado na cartela.
Som: vento forte e leve, um trovão baixo e distante, nota longa e quente; silêncio na cartela.
Continuidade: repete a assinatura de Origens (herói final olhando o horizonte); ponte para a Parte 9.
Corte: fade para a cartela final.
Regras: oxê em repouso; luminoso, nunca sombrio. Ok.

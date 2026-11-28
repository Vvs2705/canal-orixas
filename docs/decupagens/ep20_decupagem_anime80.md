# Decupagem anime80 · Ep. 20, A Criação, Parte 11: O raio que caiu no palácio

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep20/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s depois de L02 e antes de L13); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de perda, contado sem mortes e sem pessoas à vista no fogo: o fogo é luz dourada e laranja, a fumaça é cinza-lilás clara, a "escuridão" do roteiro vira luz de fim de tarde e depois de amanhecer rosa e dourado; cinza e luto sem sombra fechada.

## 1. Ficha do episódio
- Série: A Criação, Parte 11 (arco "Reis e guerras"). Título: "O raio que caiu no palácio". Duração estimada: ~75,3 s de fala + 7 s de cartela = ~82,3 s (alvo 1:10 a 1:30). 157 palavras, 13 falas.
- 8 planos, como no roteiro.
- Continuidade: segue o Ep. 18 (Parte 10), que fecha com o céu girando sobre o palácio (`ep18/.../B8_ceu_sobre_oyo.png`); o P1 daqui retoma esse céu. Xangô, o palácio e a Oyó são os do Ep. 14. Versão de Johnson: só o luto, nada de morte descrita e nenhum enforcamento (fica para o Ep. 22). Fecha com o gancho da Parte 12 (Obá Kossô).

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08'], ['L09'], ['L10', 'L11'], ['L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Xangô (P2, P3, P6, P7, P8 pequeno) | `episodios/ep14/anime80/arte/cenarios/C_xango.png` | CRIAR FOLHA no Ep. 14 (ficha 4.7): sem marcas faciais, coroa alta de cobre com faixas de contas vermelhas e brancas, pano vermelho e branco, capa curta, cobre, oxê na direita, só em repouso |
| Homens de Xangô (P3, ao longe e de costas) | `ep14/.../C_povo_oyo_homem.png` | CRIAR FOLHA no Ep. 14 (ficha 4.14): 4 a 6 homens do povo, algodão cru, ocre, índigo desbotado; sem vermelho puro, sem azul-escuro, sem armas |
Sem Oyá, Ogum ou Obá em cena (só citados nos ganchos de outros episódios). O palácio de Oyó é cenário.

## 3. Lista de imagens
Novas (7), em `episodios/ep20/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_nuvens_giram.png | P1 |
| B2_xango_colina.png | P3 |
| B3_raio_desce.png | P4 |
| B4_palacio_fogo.png | P5 |
| B5_xango_ruinas.png | P6 |
| B6_xango_rosto_luto.png | P7 |
| B7_ruinas_amanhecer.png | P8 |
Reaproveitada: P2 = `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B2_xango_patio.png` (Xangô no pátio do palácio, plano médio; o Ep. 14 gera primeiro; serve de contraste: o pátio inteiro antes do fogo). Referência de cenário ligada nos P1, P4, P5 e P8: `ep14/.../B1_oyo_ceu.png` e `B3_xango_trono.png` (mesmo palácio de telhado alto).

## 4. Cartelas
- Abertura: "PARTE 11" (dourado, 50) + "O RAIO QUE" / "CAIU NO" / "PALÁCIO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Xangô" em L03, "Oyó" em L03.
- Final: "NA PARTE 12" / "OBÁ KOSSÔ, O REI QUE NÃO MORREU" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, O céu que gira   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: abrir com a pergunta e o céu que se prepara: o rei quis testar, o raio testou o rei.
Narração: L01 "O rei quis testar o raio, e o raio testou o rei." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_nuvens_giram.png
Prompt da imagem: Céu de fim de tarde sobre Oyó, visto de baixo para cima e levemente inclinado. Grandes nuvens de trovão em camadas, azul-violeta e rosa com topos dourados, girando em uma espiral lenta e majestosa sobre a cidade de muros claros e telhados de palha, que aparece pequena na base à esquerda, com o palácio de telhado alto no centro-esquerda (y 1000 a 1300). Feixes de sol dourado atravessam as nuvens, e um relâmpago dourado fino e distante risca o alto. Luz clara nos vãos, vivo e sem escuridão. No terço de cima, o olho da espiral. Canto inferior direito: nuvens e telhados calmos. [ESTILO]. Sem personagens. Referência de cenário ligada: ep14/.../B1_oyo_ceu.png e ep18/.../B8_ceu_sobre_oyo.png (mesma Oyó).
Câmera (código): sobe pelas nuvens: (0,5, 0,75, zoom 1,0) → (0,45, 0,3, zoom 1,5), ease in-out, 12,5 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; nuvens girando em espiral lenta (partículas e deslocamento em código); glow dourado nos topos; um flash dourado-branco de relâmpago ao fim de L01.
Som: trovão distante e grave, vento crescendo; sino quando o título entra; nota de mistério.
Continuidade: retoma o céu do Ep. 18 P10; a espiral só começa a se formar.
Corte: seco (virada de cenário após a pausa longa).
Regras: raio só como luz no céu; luminoso. Ok.

### P02, O rei de Oyó   [L03, L04] · ~14,3 a 28,5 s (estimado)
Intenção: lembrar quem é o rei: poderoso, justo e curioso, ainda inteiro.
Narração: L03 "Na versão de Johnson, Xangô era o rei de Oyó, senhor da justiça e do trovão." L04 "Ele tinha o poder de chamar o raio e queria saber até onde ia essa força."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep14/anime80/arte/cenarios/B2_xango_patio.png` (Xangô de pé no pátio do palácio, plano médio, oxê no ombro).
Câmera (código): orbita devagar, de baixo: (0,5, 0,62, zoom 1,1) → (0,45, 0,4, zoom 1,3), ease in-out, 14,2 s.
Cel: nenhum.
Luz e efeitos: glints no cobre; capa e pano em seno leve a 12 fps; poeira dourada; legendas douradas "Xangô" e "Oyó" em L03; em L04 um clarão dourado fraco no céu do fundo (código, 1 vez).
Som: passo medido, contas e cobre, trovão leve; sino régio; música firme.
Continuidade: o pátio inteiro do Ep. 14, para o contraste com o P5.
Corte: seco.
Regras: oxê em repouso; sem marcas faciais; luminoso. Ok.

### P03, A colina   [L05, L06] · ~28,9 a 37,9 s (estimado)
Intenção: a decisão e o chamado: o rei no alto, o céu respondendo, sem rito.
Narração: L05 "Numa tarde, afastou-se da cidade com seus homens, para experimentar." L06 "Ao seu chamado, o céu escureceu e as nuvens giraram."
Imagem: NOVA B2_xango_colina.png
Prompt da imagem: Vista larga do alto de uma colina de capim claro, tarde dourada. No centro-esquerda, Xangô de pé, de costas e três quartos, olhando o céu, o braço esquerdo erguido com a mão aberta em direção às nuvens, num gesto de comando de rei (sem cerimônia), o oxê na mão direita pendendo ao lado do corpo, em repouso; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha ao vento, pano vermelho e branco, cobre, sem marcas faciais. Um pouco atrás e abaixo, à esquerda, cinco homens do povo de Oyó de costas, em algodão cru, ocre e índigo desbotado, sem armas, olhando para o céu com atenção e respeito. Ao fundo, bem pequena, a cidade de muros claros de Oyó com o palácio de telhado alto no vale. O céu enorme de nuvens de trovão azul-violeta e rosa com topos dourados, começando a girar em espiral sobre eles, com luz dourada nos vãos, claro e vivo. Cabeça de Xangô entre y 450 e 750. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png; homens → C_povo_oyo_homem.png. Sem rito, sem oferenda, sem fogo aceso, sem arma erguida.
Câmera (código): em L05 plano largo e lento: (0,45, 0,55, zoom 1,0); em L06 empurra para o céu e para Xangô: → (0,42, 0,38, zoom 1,35), ease in-out, 9,0 s.
Cel: nenhum.
Luz e efeitos: nuvens girando (partículas e deslocamento); capa e capim ao vento a 12 fps; flash dourado discreto em L06; glints no cobre; poeira.
Som: vento que cresce, passos na colina, silêncio respeitoso dos homens; trovão baixo crescendo.
Continuidade: Xangô do P2; as nuvens retomam o P1; o palácio pequeno no vale é o que será atingido.
Corte: seco.
Regras: o gesto é de comando, não de reza ou rito; oxê em repouso; luminoso. Ok.

### P04, O raio desce   [L07, L08] · ~38,3 a 47,3 s (estimado)
Intenção: o clímax do erro: a força maior que o esperado, e o raio que muda de rumo.
Narração: L07 "O raio desceu, mais forte do que ele imaginava." L08 "Mas não caiu onde o rei queria. Caiu sobre o palácio."
Imagem: NOVA B3_raio_desce.png
Prompt da imagem: Contra-plongée do alto da colina: as nuvens de trovão abertas no centro-esquerda do alto, e de uma abertura sai um enorme raio dourado-branco, grosso e ramificado, descendo em diagonal para o vale à direita-abaixo, onde, pequena, a cidade de Oyó e o palácio de telhado alto recebem o raio no ponto mais alto do telhado (apenas um ponto de luz branco-dourada acendendo o telhado de palha; sem destruição à vista, sem pessoas). No primeiro plano, a borda do capim da colina e a ponta da capa vermelha de Xangô à esquerda, minúscula, só um canto. Céu em violeta, rosa e dourado, com nuvens de topos dourados; muita luz branca no centro. Raio no centro-esquerda (y 300 a 1100). Canto inferior direito: capim e vale calmos. [ESTILO]. Referências de cenário: ep14/.../B1_oyo_ceu.png (mesma Oyó). Sem personagens em close.
Câmera (código): em L07 empurra para o raio: (0,45, 0,3, zoom 1,0) → (0,45, 0,38, zoom 1,25), com flash branco total de 0,3 s no instante em que o raio desce (o "quadro se enche de branco"); em L08 desce para o palácio: → (0,6, 0,72, zoom 1,5), ease in-out, 9,0 s; tremida de 10 px por 10 quadros no clarão.
Cel: nenhum.
Luz e efeitos: flash branco total (branco-dourado), depois reverbero dourado nos contornos; faíscas douradas em partículas ao redor do raio; glow dourado no telhado atingido.
Som: um estalo agudo e logo um trovão enorme e grave; vento; depois um silêncio breve de ouvido; nota de susto.
Continuidade: o palácio pequeno do vale do P3; o raio atinge o telhado e liga ao P5.
Corte: seco.
Regras: sem pessoas; o raio é luz; luminoso. Ok.

### P05, O fogo no telhado   [L09] · ~47,7 a 52,9 s (estimado)
Intenção: a consequência: o fogo sobe, sem nenhuma pessoa à vista.
Narração: L09 "O fogo subiu pelas paredes, e os telhados de palha viraram chama."
Imagem: NOVA B4_palacio_fogo.png
Prompt da imagem: O palácio de Oyó de telhado alto, visto de frente em plano médio-geral, no centro-esquerda, com o telhado de palha tomado por chamas altas laranja e douradas, com faíscas e fumaça cinza-lilás clara subindo em colunas; as paredes de barro claro iluminadas de laranja; as colunas de madeira entalhada; muros e pátio vazios, sem nenhuma pessoa nem figura à vista. Atrás, um céu de fim de tarde em rosa, dourado e violeta com nuvens de trovão e um último raio fino. Brasas voando no ar. Claro o bastante para ver os detalhes, sem escuridão total. Palácio entre y 500 e 1100. Canto inferior direito: chão do pátio calmo. [ESTILO]. Referência de cenário ligada: ep14/.../B2_xango_patio.png e B3_xango_trono.png (mesmo palácio). Sem pessoas, sem corpos, sem sangue.
Câmera (código): recua e abre: (0,45, 0,55, zoom 1,4) → (0,45, 0,5, zoom 1,0), ease out, 5,2 s; tremida leve de 3 px contínua.
Cel: nenhum.
Luz e efeitos: glow laranja pulsando; partículas de brasa subindo; fumaça em colunas (partículas lentas); sweep quente sobre o telhado; glints.
Som: crepitar de fogo grande, palha estalando, vento, trovão baixo que se afasta; nota grave e lenta.
Continuidade: o mesmo palácio do P2 e P4; o fogo do telhado do P4 agora espalhado.
Corte: seco.
Regras: nenhuma figura humana à vista; fogo como luz; sem sangue. Ok.

### P06, Cinza e silêncio   [L10, L11] · ~53,2 a 61,4 s (estimado)
Intenção: a perda, em silêncio e com respeito: o rei diante do que restou.
Narração: L10 "Quando Xangô chegou, havia só cinza, fumaça e silêncio." L11 "Muitos dos que ele amava tinham se perdido ali."
Imagem: NOVA B5_xango_ruinas.png
Prompt da imagem: Xangô de costas e em três quartos, parado diante das ruínas fumegantes do palácio de Oyó, no centro-esquerda, corpo inteiro, ombros caídos de cansaço depois de correr, cabeça levemente baixa, o oxê na mão direita pendendo ao lado do corpo, em repouso; coroa alta de cobre com faixas de contas vermelhas e brancas, capa curta vermelha caída, pano vermelho e branco. À frente, as ruínas: paredes de barro claro enegrecidas, colunas queimadas e vigas caídas, fios finos de fumaça cinza-lilás subindo, cinzas claras caindo como neve fina cinza-dourada. Nenhuma pessoa e nenhum corpo visível. Luz dourada pálida de fim de tarde com o céu rosa e lilás, claro o bastante para ver tudo. Cabeça entre y 450 e 800. Canto inferior direito: cinzas e chão calmos. [ESTILO]. Referências ligadas: Xangô → C_xango.png; cenário ← B4_palacio_fogo.png. Sem corpos, sem sangue, sem rosto de dor extrema.
Câmera (código): lenta, atrás dele: (0,4, 0,55, zoom 1,0) → (0,42, 0,45, zoom 1,25), ease in-out, 8,2 s.
Cel: nenhum.
Luz e efeitos: cinzas caindo (partículas lentas); fumaça subindo; capa em seno muito leve; glints fracos no cobre; luz dourada pálida.
Som: silêncio, vento baixo, estalo raro de brasa, um pássaro distante; nota longa e triste, mas quente.
Continuidade: Xangô do P3 (agora sem o gesto de comando); o palácio do P5 depois do fogo.
Corte: seco.
Regras: só cinza e fumaça; luto sem morte descrita; luminoso. Ok.

### P07, O trovão que traz luto   [L12] · ~61,8 a 66,6 s (estimado)
Intenção: o peso da lição: o orgulho vira silêncio.
Narração: L12 "O trovão, que tanto orgulho lhe dava, agora só trazia luto."
Imagem: NOVA B6_xango_rosto_luto.png
Prompt da imagem: Close do rosto de Xangô em três quartos, olhando o céu, no centro-esquerda (olhos em y 500 a 650), o queixo erguido, os olhos úmidos mas sem choro desabado, expressão de dor contida e dignidade, sem marcas faciais. Coroa alta de cobre com faixas de contas vermelhas e brancas e franja de contas na borda, cinzas finas douradas caindo em volta, no ombro e na coroa. Fundo desfocado de um céu pálido rosa e dourado com uma nuvem de trovão distante e um relâmpago dourado minúsculo e fraco. Luz dourada suave de recorte no rosto. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png. Sem fúria, sem sangue.
Câmera (código): empurra devagar: (0,4, 0,4, zoom 1,0) → (0,4, 0,36, zoom 1,4), ease in-out, 4,8 s.
Cel: nenhum.
Luz e efeitos: cinzas douradas caindo (partículas); um clarão muito fraco no céu ao fundo e o último trovão distante; glints no cobre.
Som: o último trovão distante e baixo, silêncio; nota solitária.
Continuidade: o mesmo Xangô do P6; o céu pálido liga ao P8.
Corte: seco.
Regras: luto digno, sem dor exagerada; luminoso. Ok.

### P08, O mistério do amanhecer   [L13] · ~68,3 a 75,3 s (estimado)
Intenção: o gancho: uma decisão difícil, e uma cidade que ainda respira.
Narração: L13 "O rei precisava decidir o que fazer com a dor. E essa decisão virou um mistério."
Imagem: NOVA B7_ruinas_amanhecer.png
Prompt da imagem: As ruínas do palácio de Oyó ao amanhecer, plano geral vertical: paredes de barro claro e vigas queimadas, e uma única fumaça fina e clara subindo reta ao céu no centro-esquerda. No alto de uma pequena elevação ao lado, bem pequeno e de costas, Xangô de pé e sozinho, olhando a cidade de muros claros ao longe, de capa vermelha, oxê ao lado em repouso. Céu de amanhecer limpo, rosa, dourado e azul-claro, com as últimas nuvens se abrindo, luz suave e esperançosa. A cidade ao redor intacta, pequena, com fumaça de cozinha. Fumaça e ruínas entre y 600 e 1200. Canto inferior direito: capim calmo. [ESTILO]. Referências ligadas: Xangô → C_xango.png (só silhueta pequena); cenário ← B4_palacio_fogo.png e ep14/.../B1_oyo_ceu.png. Sem pessoas em perigo, sem corpos.
Câmera (código): sobe devagar pela fumaça até o céu limpo: (0,45, 0,7, zoom 1,0) → (0,5, 0,22, zoom 1,4), ease in-out, 7,0 s; depois cartela.
Cel: nenhum.
Luz e efeitos: fumaça fina subindo (partículas); glow dourado do nascer do sol; partículas douradas; fade suave para dourado na cartela.
Som: pássaros de amanhecer, vento leve; nota de suspense curta que se abre; silêncio na cartela.
Continuidade: a mesma Oyó dos planos anteriores, agora em paz; abre a Parte 12 (Obá Kossô).
Corte: fade para a cartela final.
Regras: luminoso, nunca sombrio; sem pessoas em risco. Ok.

## 5. Notas para o Vinicius
- Episódio de luto: nenhuma pessoa aparece no fogo e nenhum corpo é mostrado; "muitos dos que ele amava tinham se perdido" é só a expressão de Xangô diante das ruínas.
- O "céu escuro" e o "palácio escuro" do roteiro viraram luz de fim de tarde e de amanhecer, para cumprir a regra de visual luminoso.
- O gesto de Xangô chamando o raio é só um braço erguido de rei; se parecer rito, trocar por ele parado de queixo erguido, olhando o céu.

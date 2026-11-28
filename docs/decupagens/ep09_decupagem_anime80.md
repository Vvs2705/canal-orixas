# Decupagem anime80 · Ep. 09, Origens: Exu, o primeiro a ser criado

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep09/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,1 s depois de L02 e antes de L12); trocar pelos reais do `tempos.json` quando houver voz.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500".

## 1. Ficha do episódio
- Série: Origens: Exu. Título: "Exu, o primeiro a ser criado". Duração estimada: ~73 s de fala + 7,5 s de cartela = ~81 s (alvo 1:10 a 1:30). 154 palavras.
- 8 planos.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06', 'L07'], ['L08'], ['L09'], ['L10', 'L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Exu | `C_exu.png` (folha e cel; a mesma do Ep. 8) | CRIAR FOLHA no Ep. 8 (ver `PERSONAGENS_ANIME80.md` seção 4.4). Traços: jovem, magro, ágil, pele marrom-escura, sorriso enviesado, cabelo trançado numa só ponta longa curvada para trás, pano vermelho e preto na cintura, ogó na mão direita. Sem chifre, rabo, tridente, fogo ou cartola |
| Olodumarê | só luz | esfera dourada, nunca corpo, rosto, mão ou voz |
| Obatalá (silhueta, P5) | `ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1); silhueta toda branca, com o adê de chorão fino e o opaxorô |

## 3. Lista de imagens
Novas (6), em `episodios/ep09/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_vazio_dourado.png | P1 |
| B3_exu_vazio.png | P3 |
| B4_primeiro_passo.png | P4 |
| B5_com_orixas.png | P5 |
| B6_rosto_exu.png | P6 |
| B8_de_costas.png | P8 |
Reaproveitadas:
| Imagem | Plano |
|---|---|
| `ep01/anime80/arte/cenarios/B3_luz.png` (esfera/raios de luz dourada, já usada como Olodumarê no Ep. 5) | P2 |
| `ep08/anime80/arte/cenarios/B5_encruzilhada.png` + cel `C_exu.png` | P7 |
Cel: `C_exu.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "EXU, O PRIMEIRO" / "A SER CRIADO" (branco, 70).
- Final: "A SAGA DA CRIAÇÃO CONTINUA NA PARTE 6" / "OGUM E O FERRO QUE ABRE CAMINHOS" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O vazio dourado   [L01, L02] · ~0,0 a 13,0 s (estimado)
Intenção: um começo calmo e misterioso, antes de tudo.
Narração: L01 "Antes de quase todos, alguém já estava de pé, esperando o primeiro caminho." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_vazio_dourado.png
Prompt da imagem: Um espaço infinito e luminoso, o Orum antes de tudo: névoa dourada e rosa suave, sem chão visível, sem objetos, sem figuras. No alto-centro, um pequeno ponto de luz branca e dourada distante, com raios finos. Gradiente quente do dourado claro no alto a âmbar suave embaixo. Composição vertical com o ponto de luz no terço superior; canto inferior direito só névoa calma. [ESTILO]. Sem personagens.
Câmera: avança no vazio, em direção ao ponto de luz: (0,5, 0,6, zoom 1,0) → (0,5, 0,32, zoom 1,5), ease in-out, 13 s.
Cel: nenhum.
Luz e efeitos: partículas douradas se afastando para fora ("passagem"); glow do ponto de luz crescendo devagar; sem tremida.
Som: silêncio dourado com um drone grave suave; um único "ting" ao fim de L01.
Continuidade: abre a série Origens; Orum dourado dos eps. 1 a 5.
Corte: fusão para o P2.
Regras: nada de corpo ou rosto; luminoso. Ok.

### P02, Olodumarê, só luz   [L03, L04] · ~14,4 a 24,8 s (estimado)
Intenção: respeito e maravilha; o nascimento acontece num clarão de luz, quando ainda não há estrada.
Narração: L03 "Numa das versões, o primeiro ser criado por Olodumarê foi Exu." L04 "Quando ele nasceu, ainda não havia nenhuma estrada, nem trilha, nem atalho."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B3_luz.png`
Câmera: fixa e leve respiração (0,5, 0,45, zoom 1,05 → 0,5, 0,42, zoom 1,12); em L04, empurra mais (zoom 1,3).
Cel: nenhum.
Luz e efeitos: `god_rays` pulsando no centro-alto; glow dourado-branco com pulso lento; em "Exu" no fim de L03, clarão (flash branco 0,3 s) e partículas saindo do centro; sem rosto, sem silhueta humana.
Som: coro suave de sinos e um pulso grave sincronizado com o brilho; clarão com sino cristalino.
Continuidade: mesmo visual do Olodumarê do Ep. 1 e do Ep. 5, só luz.
Corte: flash branco para o P3.
Regras: Olodumarê só luz, esfera dourada, nunca corpo. Ok.

### P03, Exu aparece   [L05] · ~25,1 a 32,1 s (estimado)
Intenção: o primeiro passo está para acontecer; surpresa e leveza.
Narração: L05 "Então Exu deu o primeiro passo, e por onde ele passou o caminho passou a existir."
Imagem: NOVA B3_exu_vazio.png
Prompt da imagem: Exu em pé, de corpo inteiro, no centro-esquerda do vazio dourado do Orum (névoa dourada, sem chão definido, só um brilho dourado fraco sob os pés). Jovem magro e ágil, pele marrom-escura, sorriso enviesado curioso, olhando em volta com a cabeça levemente inclinada, cabelo trançado numa ponta longa curvada para trás, pano vermelho e preto na cintura, ogó na mão direita ainda baixo. Visto de baixo para cima (contra-plongée suave), rosto no terço de cima. Luz dourada vinda do alto e de trás. Canto inferior direito: névoa calma. [ESTILO]. Referências ligadas: Exu → C_exu.png (ver PERSONAGENS_ANIME80.md). Sem chifre, rabo, fogo.
Câmera: contra-plongée suave: sobe de (0,5, 0,7, zoom 1,0) a (0,5, 0,42, zoom 1,25), ease out, 7 s.
Cel: nenhum.
Luz e efeitos: partículas douradas se dissolvendo em volta dele (efeito "acabou de nascer"); glow suave sob os pés.
Som: fim do clarão, silêncio, respiração/sopro leve; sino curto.
Continuidade: mesmo Exu do Ep. 8; passa para o P4 com o pé em movimento.
Corte: seco.
Regras: Exu sem diabo; luminoso. Ok.

### P04, O primeiro passo e a tarefa   [L06, L07] · ~32,4 a 44,9 s (estimado)
Intenção: do passo que cria o caminho à tarefa que Olodumarê confia: guardar os caminhos e levar mensagens.
Narração: L06 "Olodumarê viu aquilo e lhe deu uma tarefa: guardar os caminhos e levar as mensagens." L07 "Por isso, nas histórias, Exu aparece ao lado de quase todos os orixás."
Imagem: NOVA B4_primeiro_passo.png
Prompt da imagem: Exu caminhando em plano geral, visto de lado e um pouco de cima, no centro-esquerda: um pé à frente, e sob esse pé nasce uma trilha de terra dourada e luz que vai se estendendo atrás dele em direção ao fundo, cruzando o vazio dourado do Orum. Pano vermelho e preto ao vento, ogó na mão direita, expressão alegre. No alto à direita, uma grande esfera de luz dourada (Olodumarê, só luz, sem forma humana) ilumina a cena com raios. Canto inferior direito: névoa e fim da trilha, calmos. [ESTILO]. Referências ligadas: Exu → C_exu.png.
Câmera: acompanha por trás e ao lado: pan (0,35, 0,5, zoom 1,1) → (0,6, 0,48, zoom 1,3) em L06; em L07 recua para (0,5, 0,5, zoom 1,05).
Cel: nenhum.
Luz e efeitos: `sweep` dourado correndo pela trilha atrás dele; partículas de terra dourada; raios (`god_rays`) da esfera no alto.
Som: passos suaves com toque cristalino; sino quando Olodumarê "vê" (L06).
Continuidade: do P3; mesma esfera de luz do P2; a trilha leva ao P5.
Corte: seco.
Regras: Olodumarê só esfera de luz; sem rito; luminoso. Ok.

### P05, Ao lado dos orixás   [L08] · ~45,3 a 50,9 s (estimado)
Intenção: Exu como companheiro de todos, alegre e leve ("jovem, ágil e bem-humorado").
Narração: L08 "Ele é jovem, ágil e bem-humorado, com o cabelo trançado numa ponta longa."
Imagem: NOVA B5_com_orixas.png
Prompt da imagem: Uma estrada luminosa de terra e luz atravessando o céu dourado do Orum, vista de lado. Exu caminha em primeiro plano, centro-esquerda, sorrindo com ar bem-humorado, cabelo trançado em ponta longa curvada para trás, pano vermelho e preto, ogó na mão direita. Ao lado e atrás, caminhando juntos, silhuetas suaves dos outros orixás em contraluz: à frente, Obatalá todo de branco, com o adê de chorão fino, o opaxorô e barba curta branca (referência), e duas ou três figuras alongadas e luminosas, indistintas, sem rosto detalhado. Estrada em diagonal ascendente; canto inferior direito só nuvens douradas. [ESTILO]. Referências ligadas: Exu → C_exu.png; Obatalá → ep01/anime80/arte/cenarios/C_obatala.png.
Câmera: travelling lateral lento: (0,3, 0,5, zoom 1,15) → (0,65, 0,5, zoom 1,25), ease in-out, 5,6 s.
Cel: nenhum.
Luz e efeitos: pó dourado no rastro; glints leves; sem tremida.
Som: passos e conversa distante abafada (murmúrio, sem palavras).
Continuidade: Obatalá do visual novo da ficha 3.1 (os Ep. 1 a 5 serão refeitos com ele); Exu igual.
Corte: seco.
Regras: sem rito; orixás só silhuetas; luminoso. Ok.

### P06, O rosto de Exu   [L09] · ~51,3 a 56,5 s (estimado)
Intenção: afeto e identidade: as cores que lembram movimento.
Narração: L09 "Vermelho e preto, as suas cores, lembram o movimento que nunca para."
Imagem: NOVA B6_rosto_exu.png
Prompt da imagem: Close do rosto e ombros de Exu, três quartos, sorrindo de lado (sorriso enviesado simpático), olhos vivos, pele marrom-escura com luz dourada quente de contra-luz, cabelo trançado numa ponta longa curvada para trás, ao vento. Pano vermelho e preto esvoaçando no primeiro plano à esquerda. Fundo dourado desfocado do Orum com partículas de luz. Rosto no centro-esquerda entre y 400 e 800. Canto inferior direito: pano/luz suaves, sem nada. [ESTILO]. Referências ligadas: Exu → C_exu.png. Sem chifre, rabo, fogo.
Câmera: orbita de leve: (0,45, 0,36, zoom 1,1) → (0,55, 0,38, zoom 1,25), ease in-out, 5 s.
Cel: nenhum.
Luz e efeitos: pano ondulando por deslocamento senoidal a 12 fps; glints dourados; glow no rosto.
Som: vento leve, pano; harmonia quente.
Continuidade: mesmo rosto do Ep. 8 P6.
Corte: seco.
Regras: Exu sem diabo. Ok.

### P07, A encruzilhada e as portas   [L10, L11] · ~56,9 a 68,1 s (estimado)
Intenção: desfazer o estereótipo: não é vilão, é mensageiro e guardião que abre e fecha portas.
Narração: L10 "Exu não é vilão. É mensageiro e guardião, aquele que abre e fecha as portas." L11 "Nos contos ele brinca, e quem o subestima aprende rápido."
Imagem: REUSO `/mnt/project-files/canal-orixas/episodios/ep08/anime80/arte/cenarios/B5_encruzilhada.png` + CEL C_exu.png
Câmera: alta, descendo devagar: (0,5, 0,45, zoom 1,1) → (0,5, 0,55, zoom 1,35), ease in-out, 11 s.
Cel: `C_exu.png` de frente, pé em (540, 900), altura ~560 px; em L11 faz um pequeno gesto de "brincadeira" (balanço lateral de 14 px e inclinação) a 12 fps.
Luz e efeitos: quatro "portas de luz" dourado-claras (retângulos altos translúcidos com glow, desenhados em código) nas pontas dos quatro caminhos, que se abrem e fecham em sequência em L10 (fade in/out de 0,8 s cada, 2 abertas ao mesmo tempo); glints no cel; partículas de pólen.
Som: leve "clic" suave de portas (madeira macia + sino), vento de entardecer; risada curta de Exu em L11 (só efeito).
Continuidade: mesma encruzilhada do Ep. 8, agora com o Exu conhecido; as portas são só efeito de luz.
Corte: seco.
Regras: sem rito na encruzilhada; Exu sem diabo (L10 desfaz o estereótipo sem citar o termo). Ok.

### P08, Rumo ao horizonte   [L12] · ~69,5 a 73,0 s (estimado), depois cartela
Intenção: convite a seguir a saga.
Narração: L12 "A saga da criação continua na Parte 6."
Imagem: NOVA B8_de_costas.png
Prompt da imagem: Exu de costas, andando pelo caminho de terra e luz que ele mesmo abriu, pequeno no centro-esquerda do quadro, em direção a um horizonte dourado e luminoso (sol baixo, nuvens rosa e douradas). Pano vermelho e preto ao vento, ponta longa do cabelo trançado, ogó na mão direita. O caminho em perspectiva sobe até o horizonte. Corpo inteiro, cabeça no terço de cima. Canto inferior direito: céu e nuvens calmos. [ESTILO]. Referências ligadas: Exu → C_exu.png.
Câmera: sobe e afasta: (0,5, 0,7, zoom 1,3) → (0,5, 0,4, zoom 1,0), ease in-out, 3,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: glow dourado no horizonte; partículas subindo; fade suave para dourado/escuro quente na cartela.
Som: passos que se afastam, sino final longo; silêncio na cartela.
Continuidade: fecha com Exu indo ao caminho; Ep. 10 abre a Parte 6.
Corte: fade para a cartela.
Regras: luminoso, nunca sombrio. Ok.

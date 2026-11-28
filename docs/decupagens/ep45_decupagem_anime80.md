# Decupagem anime80 · Ep. 45, Origens: Olokun, a senhora do fundo do mar

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep45/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". As "águas escuras", a "noite" e a "luz que não chega" do roteiro viram água azul-petróleo luminosa, com luz pérola e dourada vinda de dentro (as próprias pérolas, corais e o palácio brilham), nunca preto nem sombrio; a luz do sol só "não chega" porque o palácio tem a sua. Olokun é MULHER ("a senhora do fundo do mar"), madura, majestosa, rosto visível, sem cauda de peixe, sem tridente, sem tentáculos, sem sereia; não confundir com Iemanjá (mais jovem, azul-claro). Sem búzios, sem potes de fundamento, sem altar, sem oferenda, sem pintura branca no corpo. Obatalá só de longe e pequeno, como luz branca na corrente dourada. Olodumarê só luz.

## 1. Ficha do episódio
- Série: Origens: Olokun. Título: "Olokun, a senhora do fundo do mar". Duração estimada: ~73,4 s de fala + 7 s de cartela = ~80,4 s (alvo 1:10 a 1:30), estimada. 160 palavras, 12 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: Origens ímpar, depois do Ep. 44 (Parte 23, Exu e o chapéu de duas cores, que termina com um brilho de mar no horizonte, o mesmo mar de Olokun) e antes do Ep. 46 (Parte 24, O desafio de Olokun e o camaleão), que pareia com este e reaproveita a folha da Olokun. Mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Olokun de costas, olhando o mar ao entardecer). L10 cita Iemanjá só em palavra (sem imagem dela). A cartela final fala da Parte 24.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07'], ['L08'], ['L09', 'L10'], ['L11', 'L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Olokun (P2 em silhueta, P3, P5, P6, P7, P8) | `episodios/ep45/anime80/arte/cenarios/C_olokun.png` | CRIAR FOLHA (ficha 4.29 do `PERSONAGENS_ANIME80.md`; resumo abaixo). Reaproveitada no Ep. 46 |
| Obatalá (P4, só de longe, minúsculo) | `episodios/ep01/anime80/arte/cenarios/C_obatala.png` | REFAZER FOLHA (ficha 3.1 do `PERSONAGENS_ANIME80.md`, 25/11; aqui só cor branca, adê, opaxorô e contornos; sem rosto visível) |
| Silhuetas de água, senhor e senhora (P7) | sem folha | efeito de cenário: duas formas humanas feitas de água, sem rosto, uma com tranças longas e coroa baixa (a senhora de Ifé), outra mais larga de ombros com coroa baixa simples (o senhor de Benin) |
| Tesouros (P6) | sem folha | cenário: pérolas em ostras abertas, coral, contas azuis, pedras claras, peças de ouro velho; sem búzios, sem potes |
**Olokun, a senhora do fundo do mar** (ficha 4.29 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; cores pela referência pública: azul-profundo e branco): mulher madura e majestosa, de uns 50 anos, alta, pele marrom-escura quente com brilho cobre, rosto visível, olhar profundo e calmo, boca serena, mais velha e mais grave que Iemanjá; cabelo em tranças longas presas para trás; coroa baixa de prata em rede de contas brancas e azul-profundo com franja curta de contas brancas na borda (rosto descoberto, sem concha de búzio); manto pesado e ondulante azul-profundo `#1C3F78` com forro e pano interno brancos `#F5F5F0`; saia longa branca com barra azul-profundo; colar de várias voltas de contas brancas, azul-profundo e pérolas (sem búzios), braceletes de prata; descalça; segura nada (mãos soltas ou uma sobre a outra), postura ereta, porte de rainha. Nunca cauda de peixe, tridente, tentáculos, sereia, imagem de santa. Prompt da folha: usar o bloco de folha de modelo de `PERSONAGENS_ANIME80.md` (corpo inteiro, de frente, fundo cinza liso `#808080`, 9:16) com esta descrição e o bloco de estilo base.

## 3. Lista de imagens
Novas (7), em `episodios/ep45/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B2_mergulho_luz_perola.png | P02 |
| B3_olokun_palacio.png | P03 |
| B4_corrente_terra_de_baixo.png | P04 |
| B5_olokun_ombro_recuo.png | P05 |
| B6_tesouros_contas.png | P06 |
| B7_duas_aguas.png | P07 |
| B8_olokun_horizonte.png | P08 |
Reaproveitadas (1): P01 = REUSO `/mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B1_orum_mar.png` (mar calmo ao poente, de cima para baixo; a "noite" do roteiro vira entardecer). Folha a gerar antes das cenas: `C_olokun.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "OLOKUN," / "A SENHORA DO" / "FUNDO DO MAR" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Olokun" em L03.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 24" / "SIGA O CANAL". Entra ~0,4 s depois de L12 (a L12 diz a frase).

---

### P01, As águas que já existiam   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: Abrir com a imensidão calma das águas antes da terra, e o mistério de alguém que mora nelas.
Narração: L01 "Antes da terra, já existiam as águas. E nelas morava alguém." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep01/anime80/arte/cenarios/B1_orum_mar.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: mar imenso e calmo ao entardecer, horizonte baixo, sol baixo dourado e céu de nuvens rosa e lilás refletidos na água azul, sem terra, sem barco, sem gente, canto inferior direito calmo).
Câmera (código): desliza do céu para a água: (0,5, 0,25, zoom 1,2) → (0,5, 0,75, zoom 1,2), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; faixa de luz do sol deslizando na água; ondas de brilho; glints; poeira dourada.
Som: mar calmo e imenso, ondas longas, vento fino; um sino grave quando o título entra; música de mistério e respeito.
Continuidade: o mar do Ep. 1; leva ao P2 (a câmera mergulha).
Corte: fusão curta para a água (mergulho).
Regras: sem terra, sem gente, sem Olodumarê em corpo; luminoso. Ok.

### P02, A câmera mergulha   [L03, L04] · ~12,4 a 24,1 s (estimado)
Intenção: Descer pelas águas em direção ao reino dela, conhecendo o nome; a luz do sol vai ficando longe e uma luz pérola nasce do fundo.
Narração: L03 "Seu nome é Olokun, que quer dizer o dono do mar." L04 "Na tradição de Ifé, as águas onde Obatalá desceu a corrente eram o reino dela."
Imagem: NOVA B2_mergulho_luz_perola.png
Prompt da imagem: Visto de dentro do mar, plano vertical alto: no alto, a superfície como um teto de luz dourada com raios descendo em feixes; a água vai de azul-turquesa claro em cima a azul-petróleo `#14505C` no meio e a azul-marinho luminoso embaixo, com camadas de luz pérola, bolhas brilhantes e pequenos cardumes de peixes prateados e dourados; no fundo, bem embaixo, um brilho pérola-azulado suave que vem de um palácio distante; no meio-esquerda, discreta e ainda pequena, a silhueta de uma mulher alta e majestosa feita de luz e água, de manto ondulante e coroa baixa, de costas ou de frente sem rosto definido, flutuando entre os feixes; partículas de plâncton brilhantes. Silhueta entre y 600 e 1000. Canto inferior direito: água e bolhas calmas. [ESTILO]. Referências ligadas: Olokun (silhueta) → C_olokun.png. Sem preto, sem monstro, sem tentáculos, sem Poseidon, sem cauda.
Câmera (código): desce de cima para baixo, aprofundando: (0,5, 0,12, zoom 1,0) → (0,5, 0,85, zoom 1,25), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Olokun" em L03; bolhas subindo em partículas; os feixes de sol escurecem 40 % em código e o brilho pérola do fundo cresce (nunca preto); plâncton em glints; peixes cruzando.
Som: o mar vai abafando, bolhas e pressão suave, nota grave de profundidade e um sino de água ao nome; música de maravilha.
Continuidade: sai do mar do P1; a silhueta de Olokun é a mesma do P3; leva ao P3 (o palácio).
Corte: fusão curta.
Regras: Olokun mulher; luz pérola vinda de dentro, sem escuro; luminoso. Ok.

### P03, O palácio onde a luz não chega   [L05] · ~24,4 a 31,8 s (estimado)
Intenção: A rainha do fundo: Olokun sentada no trono de pedra e coral, num palácio cheio de riquezas que brilha por si mesmo.
Narração: L05 "Olokun vivia lá no fundo, num palácio cheio de riquezas, tão fundo que a luz não chega."
Imagem: NOVA B3_olokun_palacio.png
Prompt da imagem: Grande salão de um palácio no fundo do mar, plano vertical, feito de pedra clara e coral rosa e laranja, com colunas curvas cobertas de pérolas e conchas lisas (sem búzios), arcos cheios de algas douradas e água azul-petróleo luminosa em volta, iluminado por luz pérola e dourada que vem das próprias pérolas, corais e tesouros; no centro-esquerda, sentada num trono alto de pedra e coral, Olokun: mulher madura e majestosa, pele marrom-escura com brilho cobre, rosto sereno e profundo, tranças longas presas para trás, coroa baixa de prata em rede de contas brancas e azul-profundo com franja curta de contas brancas, manto azul-profundo pesado com forro branco ondulando na corrente, saia longa branca, colar de contas brancas, azul-profundo e pérolas, braceletes de prata, mãos pousadas nos braços do trono; peixes dourados passeando; bolhas. Olokun entre y 450 e 1250; rosto entre y 450 e 750. Canto inferior direito: chão de areia clara e pedras calmos. [ESTILO]. Referências ligadas: Olokun → C_olokun.png. Sem tridente, sem cauda, sem tentáculos, sem búzios, sem pote, sem altar, sem preto.
Câmera (código): sobe devagar do trono ao rosto: (0,4, 0,7, zoom 1,1) → (0,4, 0,45, zoom 1,3), ease in-out, 7,4 s; sem tremida.
Cel: opcional, Olokun (recorte `C_olokun.png`) respirando devagar, o manto ondulando a 12 fps.
Luz e efeitos: glow pérola em volta das riquezas pulsando devagar; bolhas subindo; feixes de luz pérola; peixes cruzando em partículas; glints nas pérolas; manto em seno.
Som: o mar profundo: uma nota grave longa, bolhas, sinos de água muito suaves; música majestosa e calma.
Continuidade: a mesma Olokun da silhueta do P2; a coroa e o manto não mudam até o fim; leva ao P4 (olha para cima, a terra aparece).
Corte: seco.
Regras: Olokun mulher, majestosa; luz própria do palácio; luminoso. Ok.

### P04, A terra aparece lá em cima   [L06] · ~32,2 a 37,4 s (estimado)
Intenção: O mar abre espaço: a corrente dourada desce, uma figura branca pequena desce por ela, e a terra surge.
Narração: L06 "Quando a terra apareceu, o mar recuou e abriu espaço para ela."
Imagem: NOVA B4_corrente_terra_de_baixo.png
Prompt da imagem: Visto de baixo, de dentro d'água, plano vertical: a superfície do mar como um teto brilhante de luz dourada e turquesa; do alto desce uma corrente de ouro luminosa, elo por elo, até quase tocar a água, com uma pequena figura de pano branco e manto voando, muito distante e minúscula, descendo pela corrente (Obatalá, só uma silhueta branca com o adê e o opaxorô de prata, sem rosto); embaixo da figura, uma massa de terra marrom e verde emerge devagar da superfície, uma ilha pequena em cima, e a água recua em ondas largas e circulares para os lados; raios de luz dourada, bolhas subindo; paredes de água azul-petróleo em volta. Corrente no centro, x 450 a 600; terra em y 500 a 700. Canto inferior direito: água calma. [ESTILO]. Referências ligadas: Obatalá (minúsculo) → C_obatala.png; corrente ← ep02 B4_descida.png (só a corrente dourada). Sem rosto em primeiro plano, sem rito.
Câmera (código): de baixo para cima, acompanhando a terra: (0,5, 0,75, zoom 1,1) → (0,5, 0,35, zoom 1,3), ease in-out, 5,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: a corrente brilha e balança em código; a terra sobe 40 px; anéis de água se abrindo em círculos; bolhas e faíscas douradas; sweep de luz dourada.
Som: o som alto de metal leve (elos), a água se abrindo em uma onda grave, um acorde de criação; música de nascimento.
Continuidade: o mar do P2; a corrente é a do Ep. 1/2; leva ao P5 (Olokun observa).
Corte: seco.
Regras: Obatalá só de longe e minúsculo; Olodumarê só luz; luminoso. Ok.

### P05, Olokun observa de longe   [L07] · ~37,8 a 43,4 s (estimado)
Intenção: Ela não perde o reino: continua a senhora de tudo que está lá embaixo, olhando a terra nova com serenidade.
Narração: L07 "Mas Olokun continuou sendo a senhora de tudo o que está lá embaixo."
Imagem: NOVA B5_olokun_ombro_recuo.png
Prompt da imagem: Plano por cima do ombro, vertical, dentro do mar luminoso: em primeiro plano à esquerda, Olokun de costas e em três quartos, o manto azul-profundo com forro branco e as tranças presas, a coroa baixa de contas brancas e azuis, o rosto não aparece de frente, só o perfil sereno; diante dela, a água azul recuando em paredes largas e transparentes, e lá no alto, uma faixa de terra e a corrente dourada banhadas de luz dourada; embaixo dela, o palácio pérola e os corais brilhando no fundo, mostrando que o reino dela segue; peixes dourados em fila. Olokun entre y 450 e 1250 (x 100 a 550). Canto inferior direito: água calma. [ESTILO]. Referências ligadas: Olokun → C_olokun.png; cenário ← B3_olokun_palacio.png e B4_corrente_terra_de_baixo.png. Sem tridente, sem cauda, sem raiva no rosto, sem preto.
Câmera (código): passa devagar por cima do ombro para a terra: (0,3, 0,6, zoom 1,2) → (0,5, 0,45, zoom 1,3), ease in-out, 5,6 s; sem tremida.
Cel: opcional, Olokun (recorte) em leve movimento de manto, a 12 fps.
Luz e efeitos: manto em seno; bolhas; raios de luz dourada vindos do alto; glints no palácio ao fundo; poeira de plâncton.
Som: a água recuando longe, uma nota grave de respeito; música serena e majestosa.
Continuidade: Olokun do P3; o palácio embaixo volta no P6; leva ao P6.
Corte: seco.
Regras: Olokun sem raiva, só serenidade; luminoso. Ok.

### P06, O que ninguém viu   [L08] · ~43,8 a 49,8 s (estimado)
Intenção: As profundezas guardam riqueza e segredo: tesouros e contas azuis brilhando.
Narração: L08 "Os iorubás a ligam às profundezas, à riqueza guardada e ao que ninguém viu."
Imagem: NOVA B6_tesouros_contas.png
Prompt da imagem: Câmara de tesouros no fundo do mar em luz pérola e dourada, plano vertical: montes de pérolas grandes e pequenas, ostras abertas mostrando pérolas brilhantes, galhos de coral laranja e rosa, fios e colares de contas azuis pendurados em arcos de pedra clara, peças de ouro velho (taças lisas, anéis, braceletes soltos), cristais claros e peixinhos dourados entre as pedras; no fundo, ao centro-esquerda, discreta, uma porta de pedra entreaberta com luz pérola forte saindo por ela; bolhas e feixes de luz. Tesouros entre y 600 e 1300; porta em y 450 a 750. Canto inferior direito: areia clara calma. [ESTILO]. Referências ligadas: cenário ← B3_olokun_palacio.png. Sem búzios, sem pote, sem altar, sem oferenda, sem pessoas, sem preto.
Câmera (código): lenta sobre os tesouros até a porta: (0,3, 0,7, zoom 1,2) → (0,5, 0,5, zoom 1,4), ease in-out, 6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: glints nas pérolas e contas, piscando em ordem; a luz da porta pulsa devagar; bolhas; poeira de plâncton.
Som: tilintar de contas e pérolas muito baixinho, bolhas, nota grave longa; música de maravilha.
Continuidade: o palácio do P3, agora em detalhe; leva ao P7.
Corte: seco.
Regras: sem búzios nem objeto de fundamento; luminoso. Ok.

### P07, Uma senhora, um senhor   [L09, L10] · ~50,2 a 63,6 s (estimado)
Intenção: Mostrar que a tradição conta de modos diferentes: Ifé uma senhora, Benin um senhor, e parentesco com Iemanjá que varia.
Narração: L09 "Em Ifé, Olokun é uma senhora. Já no reino de Benin, é um senhor." L10 "Em certas tradições, é parente de Iemanjá, mas cada uma conta o parentesco de um jeito."
Imagem: NOVA B7_duas_aguas.png
Prompt da imagem: Plano vertical dentro de uma grande bolha de água azul-petróleo e pérola luminosa: duas silhuetas humanas feitas só de água transparente e luz, sem rosto, uma de cada lado e se encontrando no meio como ondas; à esquerda, uma mulher alta e majestosa, de tranças longas presas e coroa baixa, manto de água ondulando, em azul-profundo `#1C3F78` e branco; à direita, uma figura de ombros mais largos, com coroa baixa simples, manto de água em azul-marinho claro e pérola; no meio, onde se tocam, as águas das duas se dissolvem e se misturam em redemoinho dourado e turquesa com bolhas e faíscas; no fundo, difuso, o mar luminoso. Silhuetas entre y 450 e 1150; encontro em y 800. Canto inferior direito: água calma. [ESTILO]. Referências ligadas: silhueta da senhora ← C_olokun.png (só contorno e coroa). Sem rosto, sem tridente, sem cauda, sem preto, sem búzios, sem Iemanjá em corpo.
Câmera (código): aproxima do encontro, devagar: (0,4, 0,6, zoom 1,1) → (0,5, 0,55, zoom 1,4), ease in-out, 13,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: as duas silhuetas se aproximam 120 px em código e se fundem por fade; redemoinho de luz; bolhas subindo; glints; fade de cor de pérola a dourado e de volta.
Som: ondas que vão e voltam, uma nota de baixo e outra mais aguda se encontrando; música de dúvida carinhosa e mistério.
Continuidade: a senhora tem a coroa do P3; leva ao P8.
Corte: seco.
Regras: só silhuetas de água; Iemanjá só em palavra; luminoso. Ok.

### P08, A senhora olha o mar   [L11, L12] · ~63,9 a 73,4 s (estimado)
Intenção: A assinatura de Origens: Olokun sozinha, de costas, olhando o horizonte ao entardecer, o queixo erguido: o orgulho tão grande quanto o oceano.
Narração: L11 "E a senhora do mar tinha um orgulho tão grande quanto o oceano." L12 "A saga da criação continua na Parte 24."
Imagem: NOVA B8_olokun_horizonte.png
Prompt da imagem: Entardecer dourado e rosa sobre o mar aberto, plano geral vertical: no centro-esquerda, Olokun de costas e em três quartos, de pé numa plataforma de pedra clara e coral que emerge do mar, com a água azul-petróleo luminosa até os tornozelos, a postura ereta, o queixo erguido e os ombros para trás, o manto azul-profundo pesado com forro branco ao vento, as tranças presas e a coroa baixa de contas brancas e azuis, os braços soltos ao lado, olhando o horizonte infinito; a água se estende em ondas longas e brilhantes até uma linha de luz em y 700; céu rosa, dourado e lilás com nuvens suaves, gaivotas ao longe, uma pérola de luz no horizonte; ondas leves de espuma pérola nos pés dela. Cabeça entre y 450 e 750; horizonte em y 700. Canto inferior direito: mar calmo. [ESTILO]. Referências ligadas: Olokun → C_olokun.png; cenário ← ep01 B1_orum_mar.png. Sem tridente, sem cauda, sem rito, sem prece, sem preto.
Câmera (código): sobe devagar pelo mar até o céu: (0,4, 0,6, zoom 1,4) → (0,5, 0,35, zoom 1,0), ease in-out, 9,5 s; depois cartela.
Cel: nenhum.
Luz e efeitos: manto em seno; ondas e brilho do mar em glints; gaivotas em partículas; sweep dourado do entardecer; a pérola de luz do horizonte pulsa; fade suave para dourado na cartela.
Som: mar ao fim do dia, ondas longas e vento nas vestes; uma nota grave e majestosa; silêncio na cartela.
Continuidade: Olokun do P5 e do P3; o mar do P1 (mesmo céu); leva à cartela e abre a Parte 24 (Ep. 46).
Corte: fade para a cartela final.
Regras: olhando o horizonte, não rezando; sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. Cores da Olokun pela referência pública (ficha 4.29 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11): azul-profundo `#1C3F78` e branco `#F5F5F0`, com prata; o azul-petróleo `#14505C` fica só na água do cenário; o coral e o ouro velho saem da roupa e da coroa (ficam nos corais e tesouros do palácio).
2. O roteiro pede "palácio de pedra e coral, tesouros, raios de luz que não chegam": todo o fundo do mar brilha por luz própria (pérolas e corais) para nunca ficar escuro, mantendo a fala "a luz não chega".
3. Sem búzios: o colar e a coroa são de contas azuis, pérolas e coral.

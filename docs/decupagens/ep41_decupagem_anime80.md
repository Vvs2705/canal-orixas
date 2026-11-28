# Decupagem anime80 · Ep. 41, Origens: Iroko, a árvore do tempo

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep41/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Episódio de contemplação: o "herói" é uma árvore, sem rosto, sem olhos na casca, sem figura humana em primeiro plano. Tudo luminoso: a "sombra" do roteiro (L10) vira sombra suave de copa, clara e fresca, com luz dourada atravessando; nunca noite escura. Nenhum laço de fita, vela, comida ou oferenda ao pé da árvore; o único pano é o ojá branco liso amarrado no tronco, parte da imagem pública de Iroko (ficha 4.26), nunca em rito. Os orixás que "descem do Orum" (L05) são só silhuetas coloridas em contraluz dourado, pequenas, sem rosto, sem armas, descendo pela luz (não é rito).

## 1. Ficha do episódio
- Série: Origens: Iroko. Título: "Iroko, a árvore do tempo". Duração estimada: ~69,9 s de fala + 7 s de cartela = ~76,9 s (alvo 1:10 a 1:30), estimada. 152 palavras, 12 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: Origens ímpar. O Ep. 40 (Parte 21, O vento que revelou Omolu) fica antes; este abre uma pausa contemplativa no arco e pareia com o Ep. 42 (Parte 22, Os Ibejis e a Morte). Mesma assinatura da série (título "ORIGENS", herói sozinho olhando o horizonte no fim: aqui, Iroko sozinha ao pôr do sol, vista de longe, com o céu e o horizonte). A árvore é sempre a mesma (`P_iroko.png`). A cartela final fala da Parte 22.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05'], ['L06'], ['L07', 'L08'], ['L09', 'L10'], ['L11'], ['L12']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Iroko (todos os planos; é a árvore) | `episodios/ep41/anime80/arte/cenarios/P_iroko.png` | CRIAR FOLHA (ficha 4.26 do `PERSONAGENS_ANIME80.md`, auditoria de 25/11; objeto, sem rosto): gameleira-branca gigante e muito antiga, tronco largo e claro, casca cinza-esbranquiçada `#CFC6B4` levemente sulcada, raízes largas e tabulares e raízes aéreas finas descendo dos galhos, copa larga e alta de folhas verdes `#4F7F3A` com luz dourada `#FFE6A3` nas pontas; um ojá branco `#F8F6EF` liso amarrado em volta do tronco à altura do peito de uma pessoa, pontas caindo de um lado; fundo cinza liso `#808080`, vista de frente, inteira. Sem laço de fita, sem vela, sem oferenda, sem rosto na casca |
| Orixás descendo (P3, pequenos) | só COR: `C_obatala.png` (branco de Obatalá), `ep19/.../C_oxum.png` (amarelo-ouro), `ep10/.../C_ogum.png` (azul-escuro) | silhuetas coloridas em contraluz, sem rosto nem arma à vista |
| Povo ao longe (P5, P6, pequeno) | sem folha | silhuetas minúsculas em panos cru, ocre e índigo (cores de `C_povo_oyo_homem.png`); nunca em primeiro plano |
Sem Obatalá em primeiro plano, sem Olodumarê (só luz), sem Exu.

## 3. Lista de imagens
Novas (8), em `episodios/ep41/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_vale_tronco_sobe.png | P01 |
| B2_copa_nuvens.png | P02 |
| B3_orum_luz_galhos.png | P03 |
| B4_raizes_casa.png | P04 |
| B5_estacoes_vila.png | P05 |
| B6_sombra_do_dia.png | P06 |
| B7_casca_aneis.png | P07 |
| B8_iroko_por_do_sol.png | P08 |
Reaproveitadas: nenhuma. Folha a gerar antes das cenas: `P_iroko.png`.

## 4. Cartelas
- Abertura: "ORIGENS" (dourado, 50) + "IROKO, A" / "ÁRVORE" / "DO TEMPO" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: "Iroko" em L03; "Orum" em L05.
- Final: "A SAGA DA CRIAÇÃO" / "CONTINUA NA PARTE 22" / "SIGA O CANAL". Entra ~0,4 s depois de L12.

---

### P01, O vale e a árvore sem idade   [L01, L02] · ~0,0 a 12,1 s (estimado)
Intenção: Abrir com a grandeza serena: uma árvore tão velha que ninguém lembra de quando nasceu.
Narração: L01 "Há uma árvore tão velha que ninguém lembra quando ela nasceu." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_vale_tronco_sobe.png
Prompt da imagem: Vale verde ao amanhecer em luz dourada e pérola, plano vertical alto: no centro-esquerda, o tronco imenso de Iroko, uma gameleira-branca gigante de tronco largo e claro, casca cinza-esbranquiçada levemente sulcada, raízes largas e tabulares abrindo-se pelo chão e raízes aéreas finas descendo dos galhos, um ojá branco liso amarrado em volta do tronco à altura do peito de uma pessoa, subindo até uma copa densa de folhas largas verdes, com a luz do sol nascente dourando as pontas; ao pé do tronco, bem pequeno, um caminho de terra com capim molhado de orvalho; ao fundo, colinas suaves em névoa pérola e pássaros pequenos cruzando o céu rosa e dourado; raios de luz entre as folhas. Tronco ocupando x 200 a 700, base em y 1350, copa em y 300. Canto inferior direito: capim e caminho calmos. [ESTILO]. Referências ligadas: árvore → P_iroko.png. Sem pessoas em primeiro plano, sem rosto na casca, sem oferenda, sem vela, sem laço de fita (o único pano é o ojá branco liso do tronco).
Câmera (código): sobe pelo tronco até a copa: (0,5, 0,82, zoom 1,25) → (0,5, 0,22, zoom 1,05), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de luz (`rays_layer`); poeira dourada subindo; folhas da copa em seno leve; névoa pérola deslizando no vale.
Som: amanhecer: pássaros, vento fino nas folhas; um sino grave e longo quando o título entra; música calma de mistério e carinho.
Continuidade: abre o episódio; a árvore é a de `P_iroko.png`; leva ao P2 (a copa e as nuvens).
Corte: seco.
Regras: árvore sem rosto; só o ojá branco liso no tronco, sem oferenda; luminoso. Ok.

### P02, A copa que toca as nuvens   [L03, L04] · ~12,4 a 25,4 s (estimado)
Intenção: Dar a escala: Iroko é a primeira de todas as árvores, tronco largo como uma casa e copa nas nuvens.
Narração: L03 "Numa das versões, ela é Iroko, a primeira de todas as árvores, nascida antes da gente." L04 "Seu tronco era largo como uma casa, e a copa tocava as nuvens."
Imagem: NOVA B2_copa_nuvens.png
Prompt da imagem: Vista de baixo e de lado, plano vertical: a copa imensa e redonda de Iroko, folhas largas verdes e douradas, atravessando uma camada de nuvens cor de pérola e rosa em luz de manhã, com o céu azul-claro e dourado acima; os galhos grossos e claros se abrem como braços de pedra; no meio da copa, raios de luz dourada saindo entre as folhas; abaixo, o tronco largo some na névoa. Copa entre y 350 e 1000; nuvens em y 700 a 1100. Canto inferior direito: nuvens calmas. [ESTILO]. Referências ligadas: árvore → P_iroko.png. Sem pessoas, sem rosto na casca.
Câmera (código): sobe e orbita devagar para a direita: (0,4, 0,7, zoom 1,2) → (0,6, 0,4, zoom 1,4), ease in-out, 13 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Iroko" em L03; nuvens deslizando em parallax; folhas em seno; glints dourados; raios de luz.
Som: vento alto e suave nas folhas, nuvens sem som; nota longa de grandeza; sino baixo no nome.
Continuidade: a copa do P1; leva ao P3 (a luz que vem do Orum, no alto).
Corte: seco.
Regras: só árvore e céu; luminoso. Ok.

### P03, Os orixás descem entre os galhos   [L05] · ~25,7 a 31,0 s (estimado)
Intenção: A memória do Orum: a luz dourada desce pelo meio dos galhos e as silhuetas coloridas descem por ela.
Narração: L05 "Dizem que os orixás desceram do Orum por entre os galhos dela."
Imagem: NOVA B3_orum_luz_galhos.png
Prompt da imagem: Vista de baixo para cima, do pé do tronco, plano vertical: galhos grossos e claros de Iroko se abrindo em forquilhas, e através deles uma coluna de luz dourada e branca descendo do céu (o Orum, só luz, sem corpo, sem rosto); ao longo da luz, pequenas e distantes, silhuetas coloridas em contraluz descendo devagar, em fila solta (branco, amarelo-ouro, azul-escuro, azul-claro, vermelho), sem rosto, sem armas, sem detalhes; folhas verdes recortadas pela luz, poeira dourada. Coluna de luz no centro-esquerda y 300 a 1000; silhuetas entre y 450 e 900. Canto inferior direito: galhos e folhas calmos. [ESTILO]. Referências ligadas: cores só de `C_obatala.png`, `C_oxum.png`, `C_ogum.png`; árvore → P_iroko.png. Olodumarê só luz. Sem rito, sem armas em punho.
Câmera (código): de baixo para cima, acompanhando a descida: (0,45, 0,8, zoom 1,1) → (0,45, 0,3, zoom 1,3), ease in-out, 5,3 s; sem tremida.
Cel: nenhum.
Luz e efeitos: sweep de luz dourada de cima para baixo; poeira e faíscas descendo; as silhuetas deslizam 40 px para baixo em código; glints nas folhas.
Som: um acorde que desce, sinos suaves; vento nas folhas; silêncio de espera.
Continuidade: sai da copa do P2; leva ao P4 (o chão e as raízes).
Corte: seco.
Regras: silhuetas sem rosto; Olodumarê só luz; sem rito; luminoso. Ok.

### P04, Raízes largas como uma casa   [L06] · ~31,3 a 35,7 s (estimado)
Intenção: A paciência: Iroko só olha e cresce, sem pressa; a escala em raízes.
Narração: L06 "Iroko só olhava e crescia, ano após ano, sem pressa."
Imagem: NOVA B4_raizes_casa.png
Prompt da imagem: Câmera baixa, ao nível do chão, plano vertical: raízes tabulares enormes de Iroko abrindo-se como paredes curvas de madeira clara, formando vãos e corredores cobertos de musgo verde macio e pequenas flores brancas e amarelas; entre as raízes, luz dourada de manhã entrando em feixes; ao fundo, o tronco largo e claro, com o ojá branco amarrado, subindo até sumir nas folhas; ao longe, entre duas raízes, uma casinha de barro bem pequena para dar escala. Vão de luz no centro-esquerda y 600 a 1200. Canto inferior direito: musgo e chão calmos. [ESTILO]. Referências ligadas: árvore → P_iroko.png. Sem pessoas, sem oferenda, sem vela, sem rosto na casca (o ojá branco do tronco só ao fundo).
Câmera (código): baixa, desliza para dentro entre as raízes: (0,3, 0,75, zoom 1,05) → (0,55, 0,6, zoom 1,3), ease in-out, 4,4 s; sem tremida.
Cel: nenhum.
Luz e efeitos: feixes de luz; poeira dourada; folhas minúsculas caindo; musgo em seno mínimo.
Som: silêncio de floresta, uma gota; nota grave longa.
Continuidade: o pé do tronco do P3; leva ao P5 (o tempo passando ao redor).
Corte: seco.
Regras: sem rosto na casca; sem oferenda; luminoso. Ok.

### P05, O tempo passa em volta   [L07, L08] · ~36,0 a 46,8 s (estimado)
Intenção: Iroko como testemunha: as casas, os reis e as crianças chegam; as chuvas voltam, as folhas caem e brotam.
Narração: L07 "Viu chegar as primeiras casas, os primeiros reis e as primeiras crianças." L08 "Viu as chuvas voltarem e as folhas caírem e brotarem de novo."
Imagem: NOVA B5_estacoes_vila.png
Prompt da imagem: Plano geral vertical da árvore Iroko à esquerda e, ao longe e à direita, uma vila iorubá de casas de barro de telhado de palha crescendo no vale, com pequenas silhuetas de gente (um rei de adê pequeno e distante, mulheres, crianças brincando) em panos cru, ocre e índigo; a copa de Iroko é metade verde viva e metade dourada de outono, com algumas folhas douradas caindo e brotos verde-claro nascendo; no alto, nuvens de chuva pérola com um arco-íris suave de manhã; chuvisco fino e brilhante. Árvore entre y 300 e 1300 (x 100 a 600); vila em y 1000 a 1250 (x 450 a 900). Canto inferior direito: campo e vila distante calmos, sem detalhe importante. [ESTILO]. Referências ligadas: árvore → P_iroko.png. Gente só em miniatura; sem rito, sem oferenda.
Câmera (código): pan lento da árvore para a vila: (0,3, 0,5, zoom 1,2) → (0,6, 0,55, zoom 1,3), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: time-lapse em código: filtro de cor que passa de verde a dourado e volta (fusão de 2 graus de tom) ao longo dos 10,8 s; folhas douradas caindo e brotos de luz verde subindo; chuvisco em partículas; sweep de luz.
Som: chuva fina e tilintar, vozes de crianças ao longe, vento; música que avança no tempo, com pulso lento.
Continuidade: a mesma árvore do P1 a P4; a vila reaparece muito menor no P8; leva ao P6.
Corte: fusão curta (tempo passando).
Regras: gente só em miniatura e ao longe; sem oferenda; luminoso. Ok.

### P06, A sombra que anda devagar   [L09, L10] · ~47,1 a 57,9 s (estimado)
Intenção: O respeito ao tempo: sob a copa o mundo desacelera; a sombra clara se move pelo chão ao longo do dia.
Narração: L09 "Por isso o povo iorubá a respeita como quem guarda o tempo." L10 "Quem passa sob a sombra dela sente o mundo andar mais devagar."
Imagem: NOVA B6_sombra_do_dia.png
Prompt da imagem: Chão de terra batida sob a copa de Iroko, visto de cima e de lado, plano vertical, em luz dourada de meio de manhã: a sombra clara e macia da copa em manchas rendadas de luz e sombra suave, com um caminho que a atravessa; no centro-esquerda, bem pequenos, duas pessoas do povo andando devagar pelo caminho, de costas (pano cru e índigo), uma mulher e um ancião de bengala, o passo calmo, sem rito, só passeio; raios de luz, folhas caídas, uma borboleta amarela. Sombra e caminho entre y 600 e 1300; pessoas entre y 700 e 1000. Canto inferior direito: terra e folhas calmas. [ESTILO]. Referências ligadas: árvore → P_iroko.png (tronco no alto à esquerda). Sem oferenda, sem escuro (o ojá branco liso do tronco, ao alto, é parte da árvore).
Câmera (código): desliza para baixo e acompanha as pessoas: (0,4, 0,45, zoom 1,2) → (0,55, 0,65, zoom 1,3), ease in-out, 10,8 s; sem tremida.
Cel: opcional, as duas pessoas (recortes) andando muito devagar a 12 fps.
Luz e efeitos: as manchas de luz se movem 80 px no chão em código (o sol andando); poeira dourada; folhas em seno; glints.
Som: silêncio amplo, passos lentos, um relógio de vento (folhas), nota grave de calma; a música desacelera.
Continuidade: o chão do P4; as duas pessoas somem na luz; leva ao P7 (o tronco por dentro, em close).
Corte: seco.
Regras: passeio, não rito; sombra clara e luminosa; luminoso. Ok.

### P07, A madeira forte e os anéis   [L11] · ~58,3 a 63,9 s (estimado)
Intenção: A lição de firmeza: dentro da casca, os anéis dos anos, fortes e dourados.
Narração: L11 "A madeira é forte e dura, e a árvore ensina a ficar firme."
Imagem: NOVA B7_casca_aneis.png
Prompt da imagem: Close em luz dourada de fim de manhã, plano vertical: de um lado, a casca clara e sulcada de Iroko em textura rica de cel shading, de outro, ao lado, a seção do tronco de uma árvore de iroko já tombada de velha, com anéis concêntricos em tons de mel, âmbar e marrom, bem desenhados e numerosos, brilhando em dourado; musgo e uma folha verde nova brotando na borda; ao fundo desfocado, o tronco vivo. Anéis centrados no centro-esquerda y 500 a 1100. Canto inferior direito: casca desfocada e calma. [ESTILO]. Referências ligadas: árvore → P_iroko.png (casca e cor). Sem rosto na casca, sem mão, sem corte de machado, sem violência.
Câmera (código): empurra devagar para o centro dos anéis: (0,45, 0,55, zoom 1,15) → (0,4, 0,5, zoom 1,5), ease in-out, 5,6 s; sem tremida.
Cel: nenhum.
Luz e efeitos: um brilho dourado percorre os anéis do centro para fora (glow circular em código); poeira dourada; glints.
Som: silêncio firme, um estalo grave e curto de madeira, nota longa; sem martelo nem machado.
Continuidade: o mesmo tronco, agora por dentro; leva ao P8.
Corte: seco.
Regras: sem corte nem violência (tronco já caído de velho); sem rito; luminoso. Ok.

### P08, Iroko sozinha ao pôr do sol   [L12] · ~64,3 a 69,9 s (estimado)
Intenção: A assinatura de Origens: a árvore sozinha olhando o horizonte, guardando o que viu; "ainda falta muita história".
Narração: L12 "Seus galhos viram tudo que aconteceu no mundo. E ainda falta muita história."
Imagem: NOVA B8_iroko_por_do_sol.png
Prompt da imagem: Pôr do sol dourado e rosa sobre uma planície ampla, plano geral vertical: Iroko sozinha no centro-esquerda, a silhueta inteira da copa redonda e do tronco largo recortada em contraluz dourado, as folhas brilhando nas bordas; céu de rosa, dourado, lilás e azul-claro, sol baixo na linha do horizonte em y 1000; a vila minúscula e distante ao pé de uma colina à direita, com fumaça fina de lar e janelinhas iluminadas de luz quente; pássaros voltando ao ninho; vagalumes dourados começando. Copa entre y 350 e 900; horizonte em y 1000. Canto inferior direito: planície de capim calma. [ESTILO]. Referências ligadas: árvore → P_iroko.png; vila ← B5_estacoes_vila.png. Sem pessoas em primeiro plano, sem oferenda, sem escuro (pôr do sol dourado, sem noite fechada).
Câmera (código): recua devagar e sobe para o céu: (0,4, 0,55, zoom 1,4) → (0,45, 0,4, zoom 1,0), ease in-out, 5,6 s; depois cartela.
Cel: nenhum.
Luz e efeitos: sweep dourado do entardecer; folhas brilhando em glints, 12 fps; pássaros cruzando em partículas; vagalumes dourados; copa em seno leve; fade suave para dourado na cartela.
Som: fim de dia, grilos começando, vento leve nas folhas; nota longa de paz; silêncio na cartela.
Continuidade: a mesma árvore de todo o episódio; a vila do P5 ao fundo; leva à cartela e abre a Parte 22 (Ep. 42).
Corte: fade para a cartela final.
Regras: a árvore olha o horizonte (sem rosto); sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. "Iroko" nas fontes é árvore, sem forma humana: por isso todo o episódio é cenário, sem personagem de corpo. A folha `P_iroko.png` é a única a gerar antes.
2. O roteiro pede "time-lapse das estações" (P5): fiz uma única imagem com a copa metade verde, metade dourada, e o ciclo vem de filtro de cor em código; se preferir duas imagens (verão e outono), são mais duas novas.
3. A cartela final do roteiro é "A saga da criação continua na Parte 22." (a L12 não diz a frase); usei a cartela padrão de Origens.

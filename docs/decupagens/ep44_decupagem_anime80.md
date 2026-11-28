# Decupagem anime80 · Ep. 44, A Criação, Parte 23: Exu e o chapéu de duas cores

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep44/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Fábula leve sobre pontos de vista: a "discussão" dos amigos (L09) é só cara fechada, braços cruzados e corpos virados, sem empurrão, sem punho erguido, sem grito desenhado. Exu é o mensageiro ágil de sorriso enviesado, sem chifre, tridente, rabo, fogo, capa ou cartola; o chapéu de duas cores é um chapéu macio de pano, de copa redonda e aba curta, NÃO é cartola. Regra de cor fixa (para a lógica da história): visto do lado esquerdo de Exu (do personagem), o chapéu é VERMELHO `#B3121B`; do lado direito, PRETO `#141414`; costura dourada fina no meio, da frente para trás. Quem está no campo da esquerda do caminho vê o lado vermelho; quem está no da direita, o preto. Sem oferenda, sem rito. O ogó fica de fora (apoiado no ombro, nunca como arma).

## 1. Ficha do episódio
- Série: A Criação, Parte 23. Título: "Exu e o chapéu de duas cores". Duração estimada: ~81,6 s de fala + 7 s de cartela = ~88,6 s (alvo 1:10 a 1:30; no limite, estimada; confirmar com a voz real), 178 palavras, 13 falas.
- 8 planos, os mesmos P1 a P8 do roteiro, um por grupo de falas. Sem pausas longas marcadas no roteiro.
- Continuidade: pareia com o Ep. 43 (Origens: Ibeji), que vem antes, e vem depois do Ep. 42 (Parte 22): o P2 reaproveita a imagem do gancho do Ep. 42 P8 (dois campos e o caminho). Mesma série "A Criação" (título "PARTE 23"). O P8 abre o gancho para a Parte 24 (Olokun e o camaleão): um brilho de mar no horizonte.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06'], ['L07'], ['L08', 'L09'], ['L10', 'L11'], ['L12', 'L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Exu | `episodios/ep08/anime80/arte/cenarios/C_exu.png` | folha prevista no Ep. 8 (CRIAR FOLHA lá); aqui usa o chapéu, apesar de a ficha dizer "sem chapéu" (o chapéu só aparece nesta cena, "pedido à parte"); ogó na mão direita, apoiado no ombro |
| Chapéu de duas cores | `episodios/ep44/anime80/arte/cenarios/P_chapeu_exu.png` | CRIAR FOLHA (ficha 4.30; objeto, fundo cinza liso, vista frontal e lateral): chapéu macio de pano de copa redonda e aba curta, metade esquerda vermelha `#B3121B` e metade direita preta `#141414`, divididas por costura dourada fina da frente para trás; sem pena, sem fita, sem búzios; NÃO cartola |
| Amigo do campo da esquerda (ocre) | `episodios/ep44/anime80/arte/cenarios/C_amigo_ocre.png` | CRIAR FOLHA (ficha 4.30), variação de `ep14/.../C_povo_oyo_homem.png`: homem de uns 35 anos, pele marrom-escura, cabelo curto, barba curta, túnica curta de algodão cru com barra ocre `#B88A4E`, pano ocre na cintura, descalço, enxada de cabo curto nas mãos ou ao lado |
| Amigo do campo da direita (índigo) | `episodios/ep44/anime80/arte/cenarios/C_amigo_indigo.png` | CRIAR FOLHA (ficha 4.30), variação de `C_povo_oyo_homem.png`: homem de uns 40 anos, pele marrom-escura, cabelo curto grisalho nas têmporas, sem barba, túnica de algodão cru e pano índigo desbotado `#3C5A6B` na cintura, descalço, um balaio de palha ao lado |
Sem Olodumarê, sem Iku, sem Ibejis. Nada de armas.

## 3. Lista de imagens
Novas (7), em `episodios/ep44/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_dois_campos_amanhecer.png | P01 |
| B3_exu_chapeu_close.png | P03 |
| B4_exu_atravessa.png | P04 |
| B5_amigos_olham.png | P05 |
| B6_amigos_discutem.png | P06 |
| B7_exu_vira_chapeu.png | P07 |
| B8_amigos_caminho_vazio.png | P08 |
Reaproveitadas (1): P02 = REUSO `/mnt/project-files/canal-orixas/episodios/ep42/anime80/arte/cenarios/B8_dois_campos_gancho.png` (dois campos, caminho, dois amigos em miniatura). Folhas a gerar antes das cenas: `P_chapeu_exu.png`, `C_amigo_ocre.png`, `C_amigo_indigo.png`.

## 4. Cartelas
- Abertura: "PARTE 23" (dourado, 50) + "EXU E O CHAPÉU" / "DE DUAS CORES" (branco, 70), nos primeiros 4 s do P1.
- Legendas douradas de nome: nenhuma nova (Exu já apresentado; opcional "Exu" em L04).
- Final (do roteiro): "NA PARTE 24" / "O DESAFIO DE OLOKUN E O CAMALEÃO" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, Dois amigos, dois campos   [L01, L02] · ~0,0 a 12,5 s (estimado)
Intenção: Abrir com amizade e paz: dois vizinhos que nunca brigaram, de costas, olhando cada um o seu campo.
Narração: L01 "Havia dois amigos que viviam lado a lado e nunca tinham brigado." L02 "Essa história vem do povo iorubá, da África Ocidental, e é contada de geração em geração."
Imagem: NOVA B1_dois_campos_amanhecer.png
Prompt da imagem: Amanhecer dourado e rosa sobre dois campos de plantação vizinhos, plano geral vertical, câmera baixa, de trás: à esquerda, num campo de inhame e milho verde, um homem de pano ocre e túnica creme, barba curta, de costas, apoiado na enxada e olhando a plantação; à direita, num campo de feijão e abóboras, outro homem de pano índigo desbotado, cabelo grisalho nas têmporas, de costas, com um balaio de palha, olhando a sua plantação; entre eles, um caminho de terra clara subindo em direção ao horizonte, cerca baixa de varas e pedras; casinhas de barro ao fundo, céu dourado, rosa e azul-claro, passarinhos, orvalho brilhando. Os dois homens entre y 600 e 1150, um de cada lado do caminho (x 150 a 400 e x 500 a 800). Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: amigo ocre → C_amigo_ocre.png; amigo índigo → C_amigo_indigo.png. Sem rito, sem armas (enxada só de roça).
Câmera (código): lenta, da roça para o caminho: (0,5, 0,7, zoom 1,2) → (0,5, 0,5, zoom 1,0), ease in-out, 12,5 s; sem tremida.
Cel: opcional, os dois amigos (recortes) trabalhando devagar, a 12 fps.
Luz e efeitos: título de abertura nos primeiros 4 s; raios de sol baixo; poeira dourada; plantas em seno; passarinhos em partículas; orvalho em glints.
Som: manhã de roça: galo, passarinhos, enxada ao longe, vento; música calorosa e simples.
Continuidade: abre o episódio; os dois amigos mantêm o pano ocre (esquerda) e índigo (direita) até o fim; leva ao P2 (o caminho entre os campos).
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P02, O caminho entre os campos   [L03] · ~12,9 a 19,0 s (estimado)
Intenção: Situar o espaço da fábula: cada um no seu campo, e um caminho passando entre os dois.
Narração: L03 "Cada um cuidava do seu campo, e entre os dois campos passava um caminho."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep42/anime80/arte/cenarios/B8_dois_campos_gancho.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: dois campos vizinhos de plantação em manhã dourada vista de cima, caminho de terra clara no meio subindo ao horizonte, dois homens pequenos, um de pano ocre à esquerda e um de índigo à direita; ver prompt do Ep. 42 P8).
Câmera (código): baixa, deslizando pelo caminho: (0,5, 0,85, zoom 1,4) → (0,5, 0,5, zoom 1,25), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: plantas em seno; poeira dourada subindo do caminho; passarinhos; sweep de luz.
Som: roça, enxada, vento; música leve.
Continuidade: é a imagem do gancho do Ep. 42 P8; o mesmo caminho dos P3 a P8; leva ao P3 (quem passa por ali).
Corte: seco.
Regras: luminoso. Ok.

### P03, Exu e o chapéu   [L04, L05] · ~19,3 a 32,3 s (estimado)
Intenção: Apresentar Exu e o chapéu: vermelho de um lado, preto do outro, e a graça do mensageiro.
Narração: L04 "Numa das versões, quem passava por ali era Exu, o mensageiro dos dois mundos." L05 "Naquele dia, ele usava um chapéu diferente: vermelho de um lado e preto do outro."
Imagem: NOVA B3_exu_chapeu_close.png
Prompt da imagem: Close-médio vertical de Exu no caminho de terra clara entre os campos, em luz dourada de manhã, visto de frente e um pouco de baixo: um jovem de uns 22 anos, magro e ágil, pele marrom-escura quente, sorriso enviesado, olhos brilhantes e brincalhões, cabelo trançado numa ponta longa que curva para trás saindo por baixo do chapéu; o chapéu é de pano macio, copa redonda e aba curta, a metade esquerda dele (direita do quadro) vermelha `#B3121B` e a metade direita (esquerda do quadro) preta `#141414`, com uma costura dourada fina no meio, bem visível, e nada de cartola; torso nu, colares de contas pequenas vermelhas e pretas, pano vermelho e preto na cintura, o ogó apoiado no ombro direito; ao fundo, desfocados, os campos e o céu dourado; luz de recorte dourada no chapéu. Rosto entre y 450 e 750; chapéu entre y 330 e 520. Canto inferior direito: caminho calmo. [ESTILO]. Referências ligadas: Exu → C_exu.png; chapéu → P_chapeu_exu.png. Sem chifre, sem rabo, sem tridente, sem capa, sem cartola, sem fogo, sem rito.
Câmera (código): empurra de leve da figura para o chapéu: (0,4, 0,6, zoom 1,1) → (0,4, 0,4, zoom 1,45), ease in-out, 13 s; sem tremida.
Cel: opcional, Exu (recorte `C_exu.png`, com chapéu) balançando de leve no passo e piscando o olho, a 12 fps.
Luz e efeitos: legenda dourada "Exu" em L04; brilho dourado na costura do chapéu em L05; poeira dourada; poeirinha do caminho; glints nas contas.
Som: assobio leve e divertido de quem chega; passos ágeis; música com um toque de malandragem alegre e mistério.
Continuidade: o caminho do P2; o chapéu tem sempre vermelho à esquerda de Exu e preto à direita; leva ao P4.
Corte: seco.
Regras: Exu sem diabo, sem cartola; luminoso. Ok.

### P04, Exu atravessa entre os campos   [L06] · ~32,6 a 37,8 s (estimado)
Intenção: Exu passa sem pressa, de lado, mostrando só o lado vermelho para quem olha da esquerda.
Narração: L06 "Exu andou sem pressa entre os campos e seguiu o seu rumo."
Imagem: NOVA B4_exu_atravessa.png
Prompt da imagem: Vista de lado, pela esquerda, plano geral vertical, num caminho de terra clara entre dois campos verdes: Exu de costas e em três quartos, andando devagar para cima, em direção ao horizonte, passo leve e saltitante, o ogó no ombro, a trança longa curvando para trás, o chapéu mostrando o lado VERMELHO (o lado esquerdo dele, voltado para o campo da esquerda), a costura dourada no meio; os campos de cada lado em miniatura com os dois amigos distantes, pequenos; céu dourado, poeira de luz. Exu entre y 650 e 1100 no centro-esquerda. Canto inferior direito: caminho e campo calmos. [ESTILO]. Referências ligadas: Exu → C_exu.png; chapéu → P_chapeu_exu.png; cenário ← B1_dois_campos_amanhecer.png. Sem rito, sem fogo.
Câmera (código): acompanha de lado, para a direita e para cima: (0,35, 0,7, zoom 1,15) → (0,55, 0,5, zoom 1,25), ease in-out, 5,2 s; balanço leve de passo (2 px).
Cel: opcional, Exu (recorte `C_exu.png`) andando para cima com leve subida e descida, a 12 fps.
Luz e efeitos: poeira em pequenos redemoinhos atrás dele; luz dourada de recorte; plantas em seno; glints.
Som: passos leves e um assobio animado que se afasta; vento; música travessa.
Continuidade: o chapéu do P3, lado vermelho; leva ao P5 (os amigos olham).
Corte: seco.
Regras: Exu sem diabo; luminoso. Ok.

### P05, Cada um com a sua vista   [L07] · ~38,2 a 43,4 s (estimado)
Intenção: Os dois amigos olham Exu passar, cada um de um lado, e depois voltam para casa: duas vistas diferentes do mesmo homem.
Narração: L07 "Os amigos pararam o trabalho para olhar, e depois voltaram para casa."
Imagem: NOVA B5_amigos_olham.png
Prompt da imagem: Plano alto e largo, vertical, sobre o caminho de terra clara que sobe entre os dois campos, Exu já pequeno e distante no meio, de costas, subindo para o horizonte; à esquerda do caminho, o amigo de pano ocre parado na roça, apoiado na enxada, de lado para a câmera, olhando para o caminho com atenção e curiosidade; à direita, do outro lado, o amigo de pano índigo, apoiado no balaio, também parado e olhando para o mesmo ponto, as sobrancelhas levemente erguidas; céu dourado de manhã, passarinhos. Os dois amigos entre y 700 e 1100, um em x 150 a 380 e outro em x 520 a 800; Exu entre y 450 e 600 no caminho. Canto inferior direito: campo calmo. [ESTILO]. Referências ligadas: amigo ocre → C_amigo_ocre.png; amigo índigo → C_amigo_indigo.png; Exu (miniatura) → C_exu.png; cenário ← B1_dois_campos_amanhecer.png. Sem rito.
Câmera (código): vai de um amigo ao outro, depois sobe para o caminho: (0,3, 0,65, zoom 1,3) → (0,65, 0,65, zoom 1,3) aos 3 s, ease in-out, 5,2 s; sem tremida.
Cel: nenhum.
Luz e efeitos: poeira dourada; plantas em seno; passarinhos; luz de recorte; Exu some em glints no horizonte; flash suave no corte.
Som: roça parando, o som de enxada que cessa, um silêncio curioso; música com ponto de interrogação.
Continuidade: o mesmo cenário e os mesmos amigos (ocre à esquerda, índigo à direita); leva ao P6.
Corte: seco.
Regras: sem rito; luminoso. Ok.

### P06, "Vermelho!" "Preto!"   [L08, L09] · ~43,8 a 55,4 s (estimado)
Intenção: Cada um jura uma cor, e a conversa vira discussão: a amizade em risco, sem agressão.
Narração: L08 "Um jurava que o homem usava um chapéu vermelho. O outro jurava que era preto." L09 "A conversa virou discussão, e a velha amizade ficou em risco."
Imagem: NOVA B6_amigos_discutem.png
Prompt da imagem: Plano médio vertical no caminho de terra clara entre os dois campos, em luz dourada de fim de manhã: os dois amigos de frente um para o outro, a um passo de distância, o de pano ocre à esquerda e o de pano índigo à direita, os dois de braços cruzados, os queixos erguidos, a cara fechada e as sobrancelhas franzidas, cada um com uma mão (a livre) levantada mostrando o dedo para a própria cor imaginária, bem no ar sem tocar ninguém; sobre a cabeça de cada um, um pequeno balão de pensamento desenhado a traço leve: no do ocre, um chapéu vermelho; no do índigo, um chapéu preto; atrás, os campos e o caminho vazio; poeira de luz dourada. Rostos entre y 450 e 750; balões entre y 300 e 480. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: amigo ocre → C_amigo_ocre.png; amigo índigo → C_amigo_indigo.png; chapéu → P_chapeu_exu.png (só nos balões). Sem empurrão, sem punho fechado levantado, sem arma (enxada deixada ao chão), sem grito desenhado, sem rito.
Câmera (código): gira devagar em volta deles, em arco: (0,3, 0,55, zoom 1,2) → (0,7, 0,55, zoom 1,3), ease in-out, 11,6 s; sem tremida.
Cel: opcional, os dois (recortes) com cabeças balançando negativamente e braços cruzados, a 12 fps.
Luz e efeitos: os balões vermelho e preto piscam em alternância (fade); a luz dourada de fundo perde 25 % de brilho em L09 (fria demais, mas ainda luminosa) e volta no fim; poeira; glints.
Som: murmúrio de vozes sem palavras, cada vez mais ríspidas; uma nota de tensão leve; vento seco; sem gritos.
Continuidade: os amigos do P5; leva ao P7 (Exu volta).
Corte: seco.
Regras: discussão só de postura, nada de violência; luminoso. Ok.

### P07, Exu vira o chapéu   [L10, L11] · ~55,8 a 70,0 s (estimado)
Intenção: A lição de Exu: ele volta, mostra os dois lados do chapéu, e os dois entendem que cada um só viu um lado.
Narração: L10 "Foi quando Exu voltou, mostrou os dois lados do chapéu e fez os dois olharem de novo." L11 "Os dois tinham razão, mas cada um só viu o lado que estava do seu."
Imagem: NOVA B7_exu_vira_chapeu.png
Prompt da imagem: Plano médio vertical no caminho de terra clara em luz dourada de manhã: no centro-esquerda, Exu de frente, sorriso enviesado e olhos brilhantes, segurando o chapéu de duas cores na mão direita à altura do peito, virado para os dois amigos, mostrando o lado vermelho para uma ponta e o preto para a outra, a costura dourada no meio brilhando, o ogó apoiado no ombro e o cabelo trançado em ponta longa; à esquerda e à direita dele, de frente para o chapéu, os dois amigos (ocre à esquerda, índigo à direita), com os olhos arregalados e a expressão que passa da surpresa para o entendimento e um início de sorriso, os braços já descruzados; luz dourada, poeira brilhante. Chapéu entre y 700 e 900; rostos entre y 450 e 750. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: Exu → C_exu.png; chapéu → P_chapeu_exu.png; amigos → C_amigo_ocre.png, C_amigo_indigo.png. Sem chifre, sem rabo, sem cartola, sem fogo, sem rito, sem mão em gesto de bênção.
Câmera (código): empurra devagar para o chapéu e depois abre para os três: (0,4, 0,55, zoom 1,1) → (0,4, 0,62, zoom 1,5) aos 7 s → (0,5, 0,55, zoom 1,15), ease in-out, 14,2 s; sem tremida.
Cel: opcional, o chapéu em recorte girando devagar entre o vermelho e o preto (dois cels alternando), os amigos mudando a expressão por fusão.
Luz e efeitos: a costura dourada pisca em glow; luz quente aumenta ao fim de L11; poeira dourada; glints.
Som: um assobio ao voltar, um "ah" de entendimento (sem voz), um acorde quente que resolve a tensão do P6; risada leve de Exu.
Continuidade: o chapéu e os amigos dos P3 a P6; leva ao P8.
Corte: seco.
Regras: Exu sem diabo; o gesto é mostrar um objeto, não rito; luminoso. Ok.

### P08, Os dois olham o caminho   [L12, L13] · ~70,4 a 81,6 s (estimado)
Intenção: A moral e o gancho: quem olha de outro ponto vê outra cor; os dois amigos juntos de novo, olhando o caminho vazio, e um brilho de mar ao longe.
Narração: L12 "Quem olha de outro ponto vê outra cor." L13 "Na Parte 24, alguém no fundo do mar vai querer ser mais belo que a própria luz."
Imagem: NOVA B8_amigos_caminho_vazio.png
Prompt da imagem: Fim de manhã dourado, plano geral vertical visto de trás: os dois amigos lado a lado no caminho de terra clara, o de pano ocre e o de pano índigo, de costas, o braço de um sobre o ombro do outro, olhando o caminho vazio que sobe até o horizonte; nas laterais, os dois campos verdes de cada um; no horizonte, no alto, além das colinas, uma faixa fina e brilhante de mar azul-petróleo com uma centelha de luz pérola e dourada no meio, como uma joia distante; céu dourado, rosa e azul-claro; passarinhos. Amigos entre y 600 e 1100 (centro-esquerda); mar em y 650. Canto inferior direito: caminho calmo. [ESTILO]. Referências ligadas: amigos → C_amigo_ocre.png, C_amigo_indigo.png; cenário ← B1_dois_campos_amanhecer.png. Sem Exu, sem rito, sem prece.
Câmera (código): sobe devagar até o brilho do mar: (0,45, 0,65, zoom 1,3) → (0,5, 0,4, zoom 1,0), ease in-out, 11,2 s; depois cartela.
Cel: nenhum.
Luz e efeitos: a centelha de luz no mar pulsa e cresce em código em L13; plantas em seno; poeira dourada; passarinhos; sweep de luz; fade suave para dourado na cartela.
Som: roça calma, vento; um sino de água e um som de onda distante em L13; música com ponto de interrogação luminoso.
Continuidade: os amigos reconciliados; o brilho do mar abre a Parte 24 (Ep. 46, Olokun e o camaleão).
Corte: fade para a cartela final.
Regras: sem rito; luminoso. Ok.

## 5. Notas para o Vinicius
1. A ficha de Exu diz "sem chapéu" e nada de cartola; o chapéu é um item à parte, "só nesta cena", como a ficha prevê: de pano macio, não cartola.
2. Duração no limite do alvo (~88,6 s com cartela, na estimativa): se a voz real passar de 1:30, cortar uma fala não é permitido; ajustar só o tempo da cartela.
3. Os dois amigos precisam de duas folhas (ocre e índigo) porque aparecem em seis planos; sugiro gerar ambas antes das cenas.

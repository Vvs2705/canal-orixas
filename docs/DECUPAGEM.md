# Decupagem: o roteiro técnico de cada episódio

O `roteiro.md` diz **o que se ouve** (narração, Libras, fontes). A `decupagem.md` diz **o que se vê e se ouve em cada plano**, com detalhe de set de filmagem: onde cada coisa está, quem faz o quê e quando, onde a câmera fica, com que lente, que luz e que som. O Blender só monta o que está escrito aqui. Se não está na decupagem, não entra na cena.

Arquivo: `episodios/epNN/texto/decupagem.md`, ao lado do `roteiro.md`. A narração não muda: os tempos vêm de `audio/final/tempos.json` quando o áudio já existe.

---

## 1. A equipe

Cada departamento é dono de uma parte da ficha de plano. O agente `equipe-de-filme` (`Agentes/AGENTE EQUIPE DE FILME ORIXAS.md`) faz todos os papéis em ordem, e o Diretor fecha.

| Papel | Decide | Campo da ficha |
|---|---|---|
| **Diretor** | A intenção de cada plano (o que o público sente), o ritmo, a ordem dos planos, o que corta. Aprova o resto. | Intenção, corte |
| **1º assistente e continuísta** | Tempos de cada plano, o que tem que bater de um plano para o outro (mão do cajado, lado do olhar, coroa, vento, hora do dia, objetos no chão), regra dos 180°. | Tempo, continuidade |
| **Diretor de fotografia** | Tipo de plano, altura e ângulo da câmera, lente em mm, distância, foco e profundidade, movimento, composição no quadro 9:16, luz. | Câmera, luz |
| **Diretor de arte e cenógrafo** | O lugar: céu, chão, relevo, árvores, casas, água, animais, objetos de cena, com posição em metros. Planta baixa de cada set. | Cenário |
| **Figurinista e caracterização** | Roupa, adê, contas, véu, ferramentas, estado do figurino (vento, poeira), sempre pelas referências públicas (`REFERENCIAS_VISUAIS.md`) e pela bíblia de cor. | Figurino |
| **Diretor de atuação (animação)** | Posição de cada personagem, pose de partida, ação com tempo, reação a estímulo (ouve passos, se vira), olhar, peso e idade do corpo. Só usa movimentos que existem (ver 5) ou pede o que falta. | Personagens |
| **Desenho de som** | Ambiente, passos e ruídos (foley), efeitos sincronizados com a ação, entrada e saída da trilha, silêncios. | Som |
| **Consultor de cultura** | Confere cada plano contra as regras de conteúdo (sem rito, Olodumarê só luz, Exu sem imagem de diabo) e contra as fontes. Papel do `roteirista-mitologia`. | Regras |
| **Técnico de Blender** | Traduz a ficha em `scripts/cenas.py` com as funções de `ferramentas/cenas/cena.py`. Diz o que não cabe na máquina. Papel do `blender-3d`. | Implementação |
| **Montador** | Cortes, transições, legenda, Libras e cartela no `video.json`. Papel do `python-data-automation`. | Montagem |

---

## 2. Convenções (valem para todo episódio)

**Coordenadas do set (metros, iguais às do Blender):**
- `x` para a direita da câmera de referência, `y` para o fundo, `z` para cima. O chão da terra e das águas fica em `z = 0`; o chão do Orum, em `z = 30`.
- Direção do personagem (`rot`, graus): `0` = de frente para a câmera de referência (olha para −y); `90` = olha para a direita (+x); `−90` = para a esquerda; `180` = de costas.
- Alturas de olho: Obatalá ≈ 1,68 m; adulto ≈ 1,60 m; sentado ≈ 1,15 m; ajoelhado ≈ 0,85 m.

**Tipos de plano (sigla na ficha):**
| Sigla | Nome | Enquadra |
|---|---|---|
| GPG | grande plano geral | o lugar todo; gente pequena |
| PG | plano geral | o corpo inteiro com folga de cenário |
| PC | plano de conjunto | dois ou mais personagens de corpo inteiro |
| PA | plano americano | do joelho para cima |
| PM | plano médio | da cintura para cima |
| PP | primeiro plano | do peito para cima |
| CL | close | o rosto |
| PD | plano detalhe | mão, olho, objeto |
| OTS | sobre o ombro | um em primeiro plano de costas, o outro de frente |
| POV | ponto de vista | o que o personagem vê |

**Ângulo:** normal (altura do olho), plongée (de cima), contra-plongée (de baixo), zenital (direto de cima), holandês (inclinado; só em tensão, até 8°).

**Lentes (sensor de 36 mm do Blender; no quadro vertical a lente "fecha" mais):**
| mm | Uso no canal |
|---|---|
| 18 a 24 | GPG, céu, mundo grande, a luz de Olodumarê |
| 28 a 35 | PG, PC, câmera que anda junto |
| 40 a 50 | PM, OTS, conversa |
| 65 a 85 | PP, CL, mãos e olhos; fundo bem desfocado |
| 100 | PD de objeto pequeno |

Foco: `fstop` 1,8 a 2,8 isola o rosto; 4 a 8 mantém o cenário legível. Toda troca de foco (de um personagem para o outro) vai escrita com o quadro.

**Movimentos de câmera:** fixa (com o tremor leve de mão do `camera_viva`), dolly (anda para a frente ou para trás), travelling (de lado), pan (gira no eixo), tilt (inclina), grua (sobe ou desce), arco (circula o personagem), zoom proibido (troca a lente, não move). Todo movimento é de um ponto a outro, com easing.

**Quadro 9:16 (1080×1920):** tudo que importa fica dentro de x 60 a 930 e y 250 a 1500. A **janela de Libras** ocupa o canto de baixo à direita (x 570 a 930, y 1020 a 1500) e a legenda fica em y = 880: **nenhum rosto, mão ou objeto-chave nessa área**. Rostos no terço de cima (y 400 a 800). Num OTS, quem fala fica à esquerda ou no centro.

**Regra dos 180°:** em toda cena com dois personagens, a ficha diz de que lado fica a câmera (o eixo é a linha entre os dois). A câmera não cruza o eixo sem um plano de passagem.

**Reações:** toda reação é escrita como **gatilho → atraso → resposta**, em dois tempos quando for realista: primeiro a cabeça (ou o olhar), depois o corpo. Ex.: "passos atrás (q 40) → 6 quadros → cabeça vira 35° para a esquerda (q 46 a 58) → corpo gira 180° (q 58 a 82)".

**Tempo:** 24 quadros por segundo. Tempos em segundos do vídeo e em quadros dentro do plano (q 1 = primeiro quadro do plano).

---

## 3. Ficha de plano (copiar para cada plano)

```
### P01, <nome curto>   [falas L01] · 0,00 a 7,29 s (7,3 s, 175 q)
Intenção: o que o público precisa sentir e entender aqui, em uma frase.
Cenário: lugar, céu (preset), chão, elementos com posição (x, y), fundo.
Personagens:
- <nome>: posição (x, y, z), rot, pose de partida. Ação com quadros. Reação (gatilho → atraso → resposta). Olhar.
Figurino: o que está no corpo, nas mãos e no chão; estado (vento, poeira).
Câmera: sigla · ângulo · altura · lente mm · distância ao alvo · f/ · movimento (de → para) · composição no 9:16.
Luz: preset, luz chave (de onde, cor), contra, preenchimento, motivação.
Efeitos: poeira, faíscas, vento (força e direção), partículas.
Som: ambiente · foley · efeitos com quadro · trilha (entra, sobe, some).
Continuidade: o que vem do plano anterior e o que passa para o próximo.
Corte: tipo de corte ou transição para o próximo plano.
Implementação: funções do cena.py, movimentos, o que falta (modelo, movimento, função nova).
Regras: confere sem rito / Olodumarê só luz / Exu sem diabo / outra regra do episódio.
```

Cada episódio também traz, antes das fichas:
1. **Ficha do episódio:** duração, planos, sets, elenco, itens, o que precisa ser criado.
2. **Planta baixa de cada set** (vista de cima), com personagens, câmeras e objetos.
3. **Tabela de continuidade** (quem segura o quê, com que mão, e o que muda ao longo do episódio).
4. **Lista do que falta** (movimentos do Mixamo, modelos do Tripo, funções novas no `cena.py`).

---

## 4. Fluxo

1. `roteirista-mitologia` escreve o `roteiro.md` (texto, fontes, Libras).
2. Gravar a voz: os tempos reais saem em `audio/final/tempos.json`.
3. `equipe-de-filme` escreve a `decupagem.md` em cima dos tempos reais (se ainda não há voz, usa a estimativa de 2,6 palavras por segundo e marca "tempo estimado").
4. Vinicius aprova a decupagem.
5. `blender-3d` escreve `scripts/cenas.py` e `video.json` a partir dela. Antes do render final, cada plano tira um quadro de teste (540×960, primeiro, meio e último quadro) com a moldura segura e a janela de Libras desenhadas por cima; o Diretor e o continuísta conferem enquadramento, lados e continuidade. Depois, render plano a plano, um processo pesado por vez.
6. A coluna Som alimenta `audio/fonte/plano.json` (efeitos e trilha) e o áudio é remontado.

---

## 5. O que existe para atuar (consultar antes de escrever)

**Movimentos (`personagens/animacoes/`, 42):** acenar, agachar, ajoelhado, ajoelhar, andar, andar_ginga, andar_mulher, andar_velho, apontar, assustado, atirar_flecha, beber, bravo, cair, carregar, comemorar, correr, derrotado, descer_escada, dormir, estender_mao, golpe_cima, golpe_lateral, jogar, levantar, levantar_sentado, nadar, olhar_em_volta, olhar_para_cima, parado, parado_feliz, parado_mulher, parado_velho, pegar_chao, pular, puxar_flecha, sentado, sentar, subir_escada, surpreso, vitoria, voar.

**Ajustes finos que o `cena.py` já faz:** trocar de movimento num quadro com mistura (`trocar_acao`), girar a cabeça com quadros (`cabeca`), respirar, abrir e fechar os olhos, fechar a mão no item, pegar e soltar item, andar por um trajeto (`no_lugar`), câmera com trajeto, mira que segue um osso e foco.

**Cenário pronto no `cena.py`:** céus (ESCURO, DOURADO, AMANHECER, ENTARDECER, LILAS, MATA, NOITE), chão com relevo, chão do Orum, água e oceano, bruma, nuvens, árvore, mata, muro de folhas, banco, casa, aldeia (com casas que surgem), trilha, portal, rio de luz, corrente do Orum, luz de Olodumarê e feixe, faíscas, estouro, redemoinho de poeira, galinha que cisca.

**Limites da máquina (RTX 3050 6 GB, 7,7 GB RAM):** até 3 personagens com tecido no mesmo plano; mata com até ~60 árvores; sem neblina volumétrica (apaga o céu); planos de até ~12 s; render plano a plano.

Movimento ou objeto que não está nessas listas vai para "o que falta" com a solução: baixar do Mixamo, gerar no Tripo ou escrever função nova.

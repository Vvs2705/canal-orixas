# Decupagem do Ep. 4: A Criação, Parte 3, "A disputa entre Obatalá e Oduduwa"

Padrão: `docs/DECUPAGEM.md`. Narração e tempos: `roteiro.md` e `audio/final/tempos.json` (voz já gravada; nada da fala muda). Status: **produzida em 2026-11-11** (aguarda a validação do Vinicius). O que mudou na prática está em "Como ficou na produção", no fim.

## Ficha do episódio

- **Duração:** 88,9 s (voz até 82,4 s; cartela de 82,9 a 88,9 s).
- **Planos:** 13 (antes eram 8). Um plano por fala, com média de 6,8 s. Os cortes ficam no meio da pausa entre as falas; o montador pode mexer até 0,5 s.
- **Sets:** A) beira do Orum; B) terra nova de Ifé; C) barro à beira da água parada.
- **Elenco:** Obatalá, Oduduwa, galinha de cinco dedos, luz de Olodumarê.
- **Itens:** opaxorô (Obatalá), cabaça vazia (Obatalá, herança do Ep. 2), concha vazia (Oduduwa, herança do Ep. 2), adê com véu de contas (Oduduwa), corrente de ouro do Orum.
- **História visual que a narração não diz, mas a imagem conta:** Obatalá desce pela corrente e chega por trás de Oduduwa, que está de costas olhando a terra. Oduduwa ouve os passos e os sininhos do cajado e se vira. É a primeira vez que os dois se encaram.
- **Intenção geral (Diretor):** começa silencioso e dourado, aperta no meio (terra, vento, céu pesado, câmera baixa e inclinada) e se resolve na luz, sem vencedor e sem violência. Termina íntimo, nas mãos de Obatalá, com a pergunta que puxa a Parte 4.

## Plantas baixas (vista de cima; x para a direita, y para o fundo)

**Set A, beira do Orum (z = 30)**
```
            fundo (+y): nuvens douradas
   . . . . . . . . . . . . . . . . . . .
              [BEIRA]  (0, 2,2)  ← o chão do Orum acaba aqui; embaixo, a 30 m, a terra
                 ^
                 |  Obatalá anda 2 m (P02)
              banco (0, 0,12)
   cabaça tombada (−0,45, 0,05)   opaxorô encostado no banco (0,4, 0,2)
              OB sentado (0, 0) rot 0
        C1 (0,5, −1,3)   C2 grua (0,9, −0,6) → (0,25, 1,6)
            frente (−y)
```

**Set B, terra nova de Ifé (z = 0).** A terra é recém-espalhada: ilha larga de terra escura, com montinhos onde a galinha ciscou, poças nas bordas e as águas primordiais no horizonte em toda a volta. Quase nada nasceu ainda.
```
  (−5, 3) CORRENTE de ouro desce do céu
     |                       árvore jovem T1 (−3,5, 6)   T2 (4, 7)   T3 (6,5, 4)
     |   concha vazia (−4,2, 2,4)
     v
  Obatalá anda (−3,5, 0,6) → (−0,85, 0)        OD (0,85, 0) rot 90 → −90
                OB ●───── 1,7 m ─────● OD           → olha para o leste (+x), o sol nasce ali
                     eixo dos 180° (linha OB–OD)
          galinha (2,5, −1,5)  (foge para +x no P08)
  ───────────────────────────────────────────── câmera sempre do lado −y do eixo
          C6 OTS (1,6, −0,55)       C7 OTS (−1,6, −0,55)       C8 (0, −8,5)
  águas primordiais: anel de oceano calmo a partir de r = 40 m
  casas de Ifé (visão, P11): em volta de (0, 16), raio 6
```

**Set C, barro à beira da água parada (z = 0)**
```
        água parada, lisa, refletindo o céu lilás (0, 3) → fundo
        juncos (−1,5, 2) (1,8, 2,3)
   barro úmido escuro, brilhante
        OB ajoelhado (0, 0) rot 0      opaxorô fincado (0,6, 0,3)
        C13 (0,4, −1,0, 0,35)
```

## Continuidade

| Coisa | P01-P02 | P03-P11 | P12 | P13 |
|---|---|---|---|---|
| Opaxorô | encostado no banco; Obatalá pega com a **direita** no P02 | na mão **direita** | fincado no chão à direita dele (mãos livres) | fincado no barro, à direita |
| Cabaça | vazia, tombada ao lado do banco (fica no Orum) | – | – | – |
| Adê de Oduduwa | – | na cabeça, véu de contas cobre os olhos: ele atua com o corpo, não com o rosto | na cabeça | – |
| Concha | – | vazia, de boca para baixo no chão (ele já espalhou a terra) | – | – |
| Hora e céu | DOURADO | AMANHECER (P03-P07) → ENTARDECER pesado (P08-P09) → dourado limpo (P10-P12) | dourado | LILAS (a cor de Nanã, que chega na Parte 4) |
| Vento | leve | leve → forte no P08 → para de repente no P09 | calmo | calmo |
| Lados | – | Obatalá sempre à **esquerda** (−x) olhando para a direita; Oduduwa à **direita** | – | – |

---

## Fichas de plano

### P01, Obatalá desperta   [L01] · 0,00 a 7,29 s (175 q)
**Intenção:** silêncio e calma; o primeiro orixá acorda devagar, sem saber o que perdeu.
**Cenário (A):** chão do Orum, nuvens douradas atrás, o banco baixo de madeira. A cabaça do vinho de palma tombada, vazia, a 45 cm à esquerda do banco (é a lembrança do Ep. 2). O opaxorô encostado no banco, à direita.
**Personagens:**
- Obatalá: (0, 0, 30), rot 0, sentado, cabeça caída para a frente (40° para baixo), olhos fechados, respiração lenta e funda. q1-60 parado. q60-110 a cabeça sobe até 10° (`cabeca`). q88 os olhos abrem (`fechar_olhos(abrir=88)`). q110-175 a cabeça vira 15° para a direita, como quem procura algo.
**Figurino:** branco marfim completo; manto nas costas mexendo com vento leve; contas brancas no peito.
**Câmera:** CL · normal, um pouco abaixo do olho (1,05 m acima do chão do Orum) · 85 mm · 0,85 m do rosto · f/2,0 (fundo vira mancha dourada) · dolly lento para a frente, 25 cm em 7 s · rosto no terço de cima (y 450 a 800), levemente à esquerda.
**Luz:** DOURADO. Chave quente e suave do alto à esquerda (sol de Orum), contra dourado forte desenhando o cabelo branco, preenchimento lilás baixo do lado direito.
**Efeitos:** poeira dourada lenta no ar, flutuando para cima.
**Som:** ambiente do Orum (vento alto e macio, quase nada) · q60 tecido roçando quando a cabeça sobe · q88 um sininho único do opaxorô, baixinho, quando os olhos abrem · trilha: só um pad grave, quase inaudível.
**Continuidade:** sai deste plano com a cabeça voltada 15° para a direita.
**Corte:** seco para P02.
**Implementação:** `ator("obatala", acao="sentado", manter=("Head","Neck"))`, `banco`, `objeto` da cabaça (`personagens/obatala/itens/cabaca`), `soltar` do opaxorô encostado, `cabeca`, `fechar_olhos`, `respirar(1.4)`. Igual ao P1 atual, com lente 85 e a cabaça.
**Regras:** ok (o vinho já foi bebido no Ep. 2; aqui só a cabaça vazia).

### P02, a terra lá embaixo   [L02] · 7,29 a 15,64 s (200 q)
**Intenção:** a descoberta. O público vê a terra junto com Obatalá, por cima do ombro dele.
**Cenário (A):** a beira do Orum a 2,2 m do banco; depois dela, o vazio. 30 m abaixo: a terra nova, uma mancha de terra escura no meio das águas azul-petróleo, com um ponto pequeno de pé no meio (Oduduwa) e a corrente de ouro descendo.
**Personagens:**
- Obatalá: q1-60 levanta (`levantar_sentado`); q45 a mão direita fecha no opaxorô (`pegar`); q60-130 anda 2 m até a beira, passos firmes e lentos (`andar`, vel 0,8, `no_lugar`); q130 para; q135-170 a cabeça desce 35° (olha para baixo); q170-200 imóvel, só respira.
**Figurino:** opaxorô na direita, a partir daqui até o P11.
**Câmera:** começa PM, termina POV sobre o ombro · normal → plongée forte · 40 mm → (a lente não muda) · grua: de (0,9, −0,6, 31,3) passa pelo ombro direito e termina em (0,25, 1,6, 31,8) olhando para baixo, para a terra · f/4 no começo, foco muda para a terra (f/8) no q150 · o ombro e a cabeça dele ocupam o canto de cima à esquerda no fim; a terra fica no centro.
**Luz:** DOURADO. A mesma do P01. Lá embaixo, a terra tem luz de amanhecer (contraste dourado em cima, frio embaixo).
**Efeitos:** nuvens finas passando abaixo da beira (dão a altura).
**Som:** q1-60 tecido e o banco rangendo · passos descalços no chão macio do Orum, um a cada 14 q, com sininhos do opaxorô a cada passo · q150 o vento sobe de baixo (a altura) · trilha: entra um tambor grave e lento.
**Continuidade:** no P03 a câmera "cai" de onde este plano termina.
**Corte:** seco para P03 (o mergulho continua no plano seguinte).
**Implementação:** set A + `chao_orum` com beira; a terra lá embaixo é o set B simplificado (chão + oceano, sem personagens com tecido: Oduduwa aqui pode ser uma silhueta simples de 1,8 m ou o modelo sem simulação). `trocar_acao` (levantar_sentado → andar → parado), `pegar`, `cabeca`, `camera` com 3 pontos.
**Regras:** ok.

### P03, Ifé   [L03] · 15,64 a 20,55 s (118 q)
**Intenção:** a terra existe e é grande. E tem dono: um homem de pé, de costas, olhando o horizonte.
**Cenário (B):** a ilha de terra nova, montinhos de terra ciscada, poças. Três árvores jovens (2 a 3 m), capim ralo. A concha vazia de boca para baixo. A galinha ciscando em (2,5, −1,5). A corrente de ouro pendurada do céu em (−5, 3). Águas primordiais no horizonte, o sol nascendo à direita.
**Personagens:**
- Oduduwa: (0,85, 0, 0), rot 90 (olha para o leste, de costas para onde Obatalá vai chegar), parado, peito aberto, respiração larga.
- Galinha: cisca em loop.
**Figurino:** adê de contas terracota e branco, véu de contas na frente do rosto, pano terracota na cintura, contas brancas, braceletes de bronze. O véu e o pano mexem com a brisa.
**Câmera:** GPG → PG · zenital → plongée · 24 mm · grua descendo de (−2, −6, 26) até (−1,5, −4,5, 3,0), mira de (0, 0, 0) a Oduduwa (0,85, 0, 1,4) · f/8 · Oduduwa termina no centro, um pouco acima do meio, de costas.
**Luz:** AMANHECER. Sol baixo à direita (+x), recorte quente na silhueta de Oduduwa, sombras longas para a esquerda.
**Efeitos:** poeira fina na luz rasante.
**Som:** vento de altura que diminui enquanto a câmera desce · a galinha cacarejando baixo · ondas calmas longe · trilha: o tambor continua.
**Continuidade:** Oduduwa de costas para −x; a galinha no lugar.
**Corte:** seco.
**Implementação:** `ife()` refeito: `chao` raio 40 + `oceano(calmo=True)` em volta + 3 `arvore` jovens no lugar da `mata`; `corrente((-5,3,30), 30)`; `galinha((2.5,-1.5,0), ciscar=...)`; `objeto` da concha virada.
**Regras:** ok.

### P04, "o chão agora era dele"   [L04] · 20,55 a 27,86 s (175 q)
**Intenção:** Oduduwa é forte e seguro do que fez. E, sem ele perceber, Obatalá está chegando.
**Cenário (B):** igual. No fundo, à esquerda, a corrente: Obatalá desce por ela, pequeno, e toca o chão no q150.
**Personagens:**
- Oduduwa: (0,85, 0), rot 90. q1-30 parado; q30-110 abre o braço direito devagar, palma para baixo, mostrando a terra de um lado ao outro (`estender_mao`); q110-175 recolhe o braço e ergue o queixo 8°.
- Obatalá (fundo, a ~7 m): desce pela corrente de q1 a q150 (`descer_escada`, preso à corrente), toca o chão e fica parado.
**Câmera:** PA · contra-plongée leve · 0,7 m de altura · 32 mm · 2,4 m de Oduduwa, de frente para ele: (3,1, −1,3, 0,7) mirando (0,85, 0, 1,5) · f/5,6 (Obatalá no fundo legível, um pouco desfocado) · fixa, com tremor leve · Oduduwa no centro-direita, cabeça em y ≈ 500; a corrente e Obatalá no alto à esquerda.
**Luz:** AMANHECER, sol de frente para Oduduwa (ele olha o sol): chave quente no peito e nas contas, véu brilhando.
**Efeitos:** brisa no véu e no pano.
**Som:** o pano estalando na brisa · as contas do véu tilintando quando ele ergue o queixo (q115) · ao longe, a corrente rangendo baixinho (q1-150) e um baque leve no q150 · trilha: um acorde firme no q30.
**Continuidade:** Obatalá pousa em (−5, 3) e no P05 já está andando.
**Corte:** seco.
**Implementação:** `ator("odudua", acao="estender_mao", inicio=30, repetir=False)` + `trocar_acao` para parado; Obatalá com `descer_escada` e `anima` de location ao longo da corrente.
**Regras:** ok.

### P05, os passos   [L05] · 27,86 a 33,41 s (133 q)
**Intenção:** o susto contido. Oduduwa ouve alguém atrás de si, primeiro vira a cabeça, depois o corpo, e os dois ficam frente a frente pela primeira vez.
**Personagens:**
- Obatalá: anda de (−3,5, 0,6) até (−0,85, 0) de q1 a q80 (`andar`, vel 0,8), rot 90; o cajado acompanha o passo. Para no q80. q96 apoia o pé do cajado no chão com firmeza.
- Oduduwa: (0,85, 0), rot 90, de costas para Obatalá. **Gatilho:** passos e sininhos cada vez mais perto (q1-80). **Reação:** q26 o corpo endurece (para de respirar fundo, ombros sobem 2 cm); q32-46 a cabeça vira 70° para a esquerda, olhando por cima do ombro; q46-84 o corpo gira 180° pela frente (passa de frente para a câmera), de rot 90 a rot −90; q84-133 parado, peito aberto, encarando.
**Figurino:** véu de contas balança forte no giro (q46-84) e assenta no q100.
**Câmera:** PC · normal, 1,35 m · 40 mm · (2,4, −2,2, 1,35) mirando (−0,4, 0,2, 1,4) · f/2,8 · **troca de foco:** q1 em Oduduwa (primeiro plano à direita, nítido), q18-30 o foco passa para Obatalá (que vem do fundo à esquerda), q40-50 volta para Oduduwa quando ele vira a cabeça · arco lento de 10° para a esquerda durante o giro · Oduduwa do centro para a direita, cabeça em y ≈ 600 (fora da janela de Libras).
**Luz:** AMANHECER. Obatalá chega com o sol nas costas (contraluz).
**Som:** passos descalços na terra fofa, um a cada 15 q, com os sininhos do opaxorô em cada passo, subindo de volume · q26 a trilha corta para silêncio · q46-84 o arrastar dos pés de Oduduwa e as contas do véu · q96 baque surdo do cajado no chão com um sininho · q100 a trilha volta, tensa.
**Continuidade:** a partir daqui, Obatalá em (−0,85, 0) rot 90 e Oduduwa em (0,85, 0) rot −90 até o P09. O eixo é a linha entre os dois; câmera do lado −y.
**Corte:** seco.
**Implementação:** falta o movimento de virar (ver "O que falta"). Enquanto não houver: `cabeca` (q32-46) + rotação do rig com easing (função nova `girar`) + `andar` no lugar com vel 0,5 nos q46-84. `camera(..., foco=...)` com troca de foco por quadros (falta: `camera` aceita só um foco; ver "O que falta").
**Regras:** sem gesto violento: ninguém avança sobre o outro; o cajado só apoia no chão.

### P06, a palavra de Obatalá   [L06] · 33,41 a 40,55 s (171 q)
**Intenção:** Obatalá não grita: lembra. Ele aponta para o alto, para quem lhe deu a missão.
**Personagens:**
- Obatalá: (−0,85, 0), rot 90, de frente para Oduduwa. q1-40 parado, firme no cajado. q40-70 a cabeça sobe 25° e a mão esquerda se ergue apontando para o céu (q50-110). q110-140 a mão volta ao peito, cabeça volta a Oduduwa. q140-171 parado.
- Oduduwa: de costas para a câmera, no primeiro plano à direita, quase imóvel; q120 vira a cabeça 5° (escuta, não concorda).
**Câmera:** OTS sobre o ombro esquerdo de Oduduwa · normal, 1,62 m · 50 mm · (1,6, −0,55, 1,62) mirando o rosto de Obatalá (−0,85, 0, 1,62) · f/2,4 · ombro de Oduduwa fora de foco ocupando a borda direita de cima · dolly de 15 cm para a frente · rosto de Obatalá no terço de cima, centro-esquerda.
**Luz:** AMANHECER, chave no rosto de Obatalá vindo da direita (o sol atrás de Oduduwa bate nele).
**Som:** brisa · o tecido do braço subindo (q50) · trilha baixa, um sopro de flauta quando ele aponta o céu.
**Continuidade:** cajado na direita; mão que aponta é a esquerda.
**Corte:** seco para o contraplano.
**Implementação:** falta movimento de apontar para cima e de "conversa calma" (ver "O que falta"); até lá, `cabeca` + pose própria do braço esquerdo por chaves.
**Regras:** ok (gesto de lembrar, não de rezar: mão aberta apontando, sem mãos juntas).

### P07, a resposta de Oduduwa   [L07] · 40,55 a 45,54 s (120 q)
**Intenção:** Oduduwa mostra a obra: "fui eu que desci, eu espalhei". Orgulho, não ameaça.
**Personagens:**
- Oduduwa: (0,85, 0), rot −90. q1-10 parado. q10-70 abre o braço direito num arco largo, mostrando a terra atrás de Obatalá (`estender_mao`). q70-120 leva a mão ao peito e ergue o queixo (`bravo`, mistura suave, vel 0,7).
- Obatalá: de costas, primeiro plano à esquerda, imóvel, cajado firme.
**Câmera:** contraplano OTS sobre o ombro direito de Obatalá · normal, 1,62 m · 50 mm · (−1,6, −0,55, 1,62) mirando (0,85, 0, 1,58) · f/2,4 · ombro de Obatalá e o topo do opaxorô desfocados na borda esquerda · fixa · Oduduwa centro-direita, cabeça em y ≈ 520.
**Luz:** AMANHECER. O sol agora vem de trás da câmera, à direita: Oduduwa bem iluminado, contas brilhando.
**Som:** as contas do adê no gesto · os braceletes de bronze batendo leve (q15 e q75) · trilha: o tambor dobra.
**Continuidade:** mesmo lado do eixo do P06.
**Corte:** seco.
**Implementação:** `ator("odudua", acao="estender_mao", inicio=10, repetir=False)` + `trocar_acao(..., "bravo", 70, vel=0.7)`.
**Regras:** sem punho fechado nem avanço.

### P08, o céu pesa   [L08] · 45,54 a 52,78 s (174 q)
**Intenção:** a briga vira clima. A terra inteira sente: vento, poeira, céu escuro, até a galinha foge.
**Cenário (B):** céu ENTARDECER com nuvens pesadas cobrindo o sol. As três árvores jovens se curvam ao vento.
**Personagens:**
- Os dois frente a frente, imóveis, a 1,7 m, só o pano e o véu se mexem. q120 Oduduwa dá meio passo para a frente; Obatalá não recua (só firma o cajado).
- Galinha: q40 se assusta e corre para fora do quadro pela direita (+x), batendo as asas.
**Câmera:** PC em GPG · contra-plongée rente ao chão, 0,35 m · 24 mm · dolly de (0, −8,5, 0,35) a (0, −7, 0,5) mirando (0, 0, 1,0) · holandês crescendo de 0° a 6° · f/5,6 · poeira passando desfocada na frente da lente · os dois no meio do quadro, de corpo inteiro, cabeças em y ≈ 700; o chão e a poeira ocupam o canto da Libras.
**Luz:** ENTARDECER. Chave alaranjada fraca, sombras grandes, céu mais claro que os personagens.
**Efeitos:** dois redemoinhos de poeira (esquerda e direita), faíscas de terra subindo, vento 2,5 da esquerda.
**Som:** vento crescendo até rugir · terra batendo na lente · q40 a galinha cacarejando e as asas · q150 trovão longe, seco, sem chuva · trilha: some no q160, fica só o vento.
**Continuidade:** escurece até o fim do plano; no P09 o vento ainda está forte nos primeiros quadros.
**Corte:** seco (o clarão vem no P09).
**Implementação:** como o P4 atual + `galinha` com trajeto de fuga (função nova) + inclinação da câmera (roll no `camera`, falta).
**Regras:** sem gesto violento: tensão só pelo clima.

### P09, a luz   [L09] · 52,78 a 60,33 s (181 q)
**Intenção:** o mundo para. Do alto vem uma luz sem corpo e sem rosto, e os dois param de brigar para olhar.
**Cenário (B):** as nuvens se abrem no alto (q40-100) e a esfera de luz desce de 18 m a 6,5 m.
**Personagens:**
- q1-40 ainda tensos, o vento forte. q40 o vento para de vez: pano e véu caem. q45-70 os dois erguem a cabeça e olham para cima (`olhar_para_cima`, os dois com 8 q de diferença: Obatalá primeiro). q100-181 imóveis, olhando a luz.
**Câmera:** PG · contra-plongée forte, 0,5 m · 20 mm · (1,8, −5, 0,5) mirando (0,2, 2, 4,5) · f/8 · grua lenta subindo 40 cm · os dois de corpo inteiro do centro para a esquerda, cabeças em y ≈ 950; a luz no terço de cima; o canto da Libras fica com chão.
**Luz:** começa ENTARDECER escuro; do q60 em diante a luz de Olodumarê vira a chave: dourada, de cima, contornando os dois. Feixe suave chega ao chão no q110.
**Efeitos:** raios suaves, poeira dourada subindo devagar no feixe.
**Som:** q40 corte seco do vento (silêncio de 1 s) · q60 um tom dourado sustentado, coral sem palavras, muito baixo · sininhos do opaxorô sozinhos, sem ninguém mexer, quando o feixe chega (q110).
**Continuidade:** já na transição de clarão branco que vem do `video.json` (fadewhite entra neste plano).
**Corte:** fusão pelo branco (fadewhite) no início, como já está.
**Implementação:** P5 atual com câmera e momentos novos; `bruma` não (neblina volumétrica apaga o céu).
**Regras:** **Olodumarê é só luz:** sem silhueta, rosto, mãos ou voz. Os dois só olham; ninguém se ajoelha nem reza.

### P10, a escuta   [L10] · 60,33 a 65,64 s (127 q)
**Intenção:** a luz escuta os dois com calma. É o ponto de vista de cima, de quem ouve.
**Personagens:**
- Os dois de rosto erguido, dentro de um círculo de luz no chão (raio 2,6 m). q30-80 os ombros de Oduduwa descem e a mão dele se abre (relaxa). q60-110 Obatalá baixa a cabeça devagar, sereno.
**Câmera:** PC · plongée quase zenital · 9 m de altura · 28 mm · (0, −2,5, 9) mirando (0, 0, 0,8) · f/8 · arco lento de 20° em volta do círculo · os dois no centro do quadro, pequenos, dentro do círculo dourado.
**Luz:** dourada de cima, círculo no chão com borda macia; fora do círculo, a terra ainda em tom frio.
**Efeitos:** a poeira assenta (partículas descendo).
**Som:** o tom dourado continua · vento nenhum · um pássaro canta ao longe uma vez (q90), o primeiro som de vida depois da tensão.
**Corte:** seco.
**Implementação:** `feixe` + `ponto` de luz + `camera` em arco.
**Regras:** ok.

### P11, o trono de Ifé   [L11] · 65,64 a 70,96 s (128 q)
**Intenção:** Oduduwa recebe a terra e o trono. A câmera sobe e mostra o que essa terra vai virar.
**Personagens:**
- Oduduwa: (0,85, 0), q1-20 vira o corpo para a terra (rot −90 → −30). q20-128 parado, ereto, a luz brilhando nas contas do adê.
- Obatalá: fora do quadro a partir do q40 (fica à esquerda, atrás).
**Cenário (B):** no fundo, em volta de (0, 16), as casas de Ifé surgem em luz dourada transparente, uma a uma (q40-128), como visão do que virá.
**Câmera:** PA → GPG · normal → plongée · 35 mm · grua de (2,2, −2,0, 1,4) a (3,5, −8, 7), mira de Oduduwa (0,85, 0, 1,75) até as casas (0, 14, 0,5) · f/4 → f/8 · Oduduwa começa no centro-esquerda e termina pequeno no terço de baixo à esquerda, com a cidade dourada no alto.
**Luz:** dourada limpa, céu abrindo em AMANHECER claro.
**Efeitos:** faíscas douradas subindo das casas quando aparecem.
**Som:** trilha volta inteira, solene, tambores e shekere · um acorde de cordas no surgimento de cada casa, bem baixo.
**Continuidade:** adê na cabeça; concha ainda no chão em (−4,2, 2,4).
**Corte:** seco.
**Implementação:** `aldeia((0,16,0), n=8, raio=6, surgir=...)` com material transparente dourado; `trocar_acao` de rotação (ou `girar`).
**Regras:** a coroa é a do canal (cônica de contas com pássaros), nunca a coroa real do Ooni.

### P12, as mãos de Obatalá   [L12] · 70,96 a 78,75 s (187 q)
**Intenção:** a tarefa de Obatalá é só dele e é delicada: moldar os corpos. Tudo está nas mãos.
**Personagens:**
- Obatalá: (−0,85, 0), rot 20 (meio de frente para a câmera). q1 o opaxorô já está fincado no chão à direita dele. q1-50 olha para baixo, sereno. q50-110 ergue as duas mãos abertas, palmas para cima, à altura do peito. q110-187 imóvel; os dedos se abrem um pouco mais (q140).
**Câmera:** PP → PD · normal → plongée leve · 85 mm · 0,9 m do rosto · começa no rosto (1,6 m) e desce em tilt até as mãos (1,05 m) entre q70 e q120 · f/2,0 · o rosto no terço de cima; no fim, as mãos no centro.
**Luz:** dourada, chave de cima à esquerda; recorte quente nos dedos.
**Efeitos:** faíscas douradas caem devagar do alto e pousam nas palmas (q100-187).
**Som:** a trilha baixa até sobrar o pad · q100 um brilho sonoro suave (sininho longo, sem ritmo).
**Continuidade:** opaxorô fincado, não na mão.
**Corte:** fusão lenta (0,5 s) para o P13.
**Implementação:** `soltar` do opaxorô de pé no chão; pose própria das duas mãos abertas (falta); `faiscas`.
**Regras:** mãos abertas no peito, sem gesto de prece (as mãos não se juntam).

### P13, com o quê se molda um corpo?   [L13 + cartela] · 78,75 a 88,94 s (245 q)
**Intenção:** a pergunta fica no ar. Mãos vazias, barro úmido e uma água parada que já anuncia Nanã na Parte 4.
**Cenário (C):** barro escuro e brilhante; água parada e lisa ao fundo refletindo o céu lilás; dois tufos de juncos.
**Personagens:**
- Obatalá: (0, 0), rot 0, ajoelhado. q1-50 as mãos apoiadas espalmadas no barro. q50-100 ergue as mãos, vazias, sujas de barro nos dedos, e olha para elas (cabeça 30° para baixo). q100-245 imóvel.
**Câmera:** PD · contra-plongée leve, 0,35 m · 65 mm · (0,4, −1,0, 0,35) mirando (0, −0,35, 0,15) · f/2,4 · dolly lento para a frente, 20 cm · as mãos e os joelhos no centro do quadro, o opaxorô fincado no alto à direita (fora da janela da Libras).
**Luz:** LILAS. Chave baixa e fria pela água, recorte quente fraco nas mãos.
**Efeitos:** marca dos dedos no barro onde as mãos estavam (q50).
**Som:** barro úmido (as mãos saindo, q50) · água parada, uma gota (q120) · trilha: só o pad, até a cartela, que entra com o acorde da série no q100 (82,9 s).
**Continuidade:** fica assim até o fim; a imagem escurece a 40% sob a cartela.
**Corte:** a cartela "NA PARTE 4 / OS HUMANOS DE BARRO / SIGA O CANAL" sobre o plano escurecido.
**Implementação:** set C novo: `chao("Barro")` com brilho úmido, `agua` lisa ao fundo, juncos (função nova simples ou `muro_folhas` baixo); pose própria ajoelhado com as mãos no barro (falta); marca no barro (decal simples).
**Regras:** ok (a lama de Nanã só é sugerida pela cor e pela água; ela entra na Parte 4).

---

## Como ficou na produção (2026-11-11)

Tudo da lista "O que falta" foi feito, com estas diferenças:
- **Mixamo:** baixados `virar_180` (Right Turn), `olhar_por_cima_ombro` (Look Over Shoulder) e `conversar` (Talking, pergunta com uma mão), e gravados nos .blend de Obatalá e Oduduwa com `personagens/scripts/adicionar_acoes.py` (não refaz roupa nem itens). Não existe "apontar para cima" no Mixamo: o gesto do P06 é por chaves de osso (`mirar`).
- **Gestos por osso (cena.py):** `congelar`, `mirar` (aponta o osso e gira a palma), `chave_pose`, `abrir_maos`. Usados no P06 (apontar), P12 (mãos abertas) e P13 (tronco inclinado, mãos no barro e depois palmas para cima).
- **P02:** o opaxorô já está na mão desde o início (pegar o cajado encostado deixava o cajado torto no levantar). Obatalá levanta, vira 180° e anda; a terra fica 30 m abaixo e 30 m à frente (olhando a pique, a plataforma de nuvens tapava a vista). O fim é a vista da terra, sem o ombro dele.
- **P04:** Obatalá desce pela corrente de pé, parado com o cajado, em vez de `descer_escada` (o movimento de escada de longe virava borrão de braços e cajado). Câmera em (3,0; −2,4) para a corrente ficar no alto à esquerda.
- **P05:** o giro do Oduduwa é a rotação do corpo (`girar`) com a cabeça olhando por cima do ombro (`cabeca`); o `virar_180` do Mixamo gira o quadril por dentro e voltava ao lugar na troca para "parado". Lente 30 mm (com 40 mm Obatalá saía do quadro).
- **P07:** câmera em (−1,9; −1,45; 1,5), quase frontal: por cima do ombro direito o opaxorô tapava Oduduwa. O gesto depois do `estender_mao` é `conversar` (calmo), não `bravo`.
- **P08:** as árvores não curvam com o vento (só pano, poeira e redemoinhos).
- **P11:** casas de Ifé em ouro translúcido surgindo do chão; a câmera termina mais baixa para Oduduwa ficar dentro da moldura segura.
- **P12:** lente 50 mm a 1,7 m (com 85 mm não cabiam as duas mãos).
- **P13:** câmera na altura das mãos, levemente de cima (de baixo, as palmas para cima pareciam "mãos ao alto"). As mãos encostam no barro com o tronco inclinado 45°.
- **Cortes:** seco = fusão de 1 quadro; fadewhite do P09 e fusão P12→P13 com 0,25 s (a sobra de render por plano é 0,3 s).
- **Roupa do Obatalá:** a pele aparecia nas costas, nos ombros e no alto dos braços. A causa era o recorte do `vestir_tripo.py` (cortava pela cor da pele, e a sombra do manto e da manga parecia pele). Recorte novo: o tronco nunca é cortado pela cor, a manga tem barra reta onde o modelo vestido muda de pano para pele, a pele sob a manga e o ombro é escondida e há um forro branco (`Forro`) dentro do `obatala.blend`. Obatalá e Oduduwa foram revestidos assim (no Oduduwa resta um retalho pequeno da alça no ombro nu, que já existia no modelo); o `cenas.py` ainda chama `cobrir_pele` em todo ator, por segurança.
- **Som:** 6 efeitos novos (passos_sinos, galinha_assustada, vento_rugindo, coral_dourado, braceletes_bronze, barro_gota) e 10 reaproveitados de outros episódios; a trilha abaixa a 8% nos dois silêncios (P05 q26-100 e P08 q160 → P09 q60, `trilha_volume`). Sem whoosh nos cortes.

## O que falta para produzir

**Movimentos (Mixamo, sem custo; o Vinicius já autorizou baixar):**
1. `virar_180`: virar no lugar 180° (P05). Procurar "turn 180" ou "standing turn".
2. `olhar_por_cima_ombro`: olhar para trás por cima do ombro (P05).
3. `conversar`: falar gesticulando com calma, sem agressão (P06, P07, e vai servir em muitos episódios).
4. `apontar_cima`: apontar para o alto (P06).

**Poses próprias (Blender, por chaves de osso, como a `pose_cajado`):**
5. Duas mãos abertas com as palmas para cima, à altura do peito (P12).
6. Ajoelhado com as mãos espalmadas no chão (P13).

**Funções novas no `cena.py`:**
7. `girar(ator, de, para, q0, q1)`: gira o personagem no lugar com easing (P05, P11).
8. Troca de foco por quadros na `camera` (P02, P05) e inclinação (roll) para o holandês (P08).
9. `galinha` com trajeto de fuga e asas batendo (P08).
10. `ife()` novo: ilha de terra com oceano em volta e árvores jovens no lugar da mata (P03 a P11).
11. Juncos e barro úmido com brilho (P13).

**Som (ElevenLabs, efeitos sonoros; poucos créditos):** passos descalços em terra fofa, sininhos do opaxorô (passo e baque), contas do véu, braceletes de bronze, corrente rangendo, galinha assustada com asas, vento crescendo e corte seco, trovão longe sem chuva, tom dourado (coral sem palavras), pássaro distante, barro úmido e gota d'água. Depois, `audio/fonte/plano.json` e remontar o áudio com a voz atual.

**Modelos novos no Tripo:** nenhum. Tudo usa o que já existe (Obatalá, Oduduwa, galinha, opaxorô, cabaça, concha, adê).

**Render:** os planos antigos em `planos/P1` a `P7` deixam de valer e serão substituídos quando a produção voltar. Estimativa: 13 planos, cerca de 45 min de render.

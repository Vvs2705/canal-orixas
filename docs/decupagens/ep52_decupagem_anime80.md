# Decupagem anime80 · Ep. 52, Nações, Parte 1: A criação contada pelo povo Jeje

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep52/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas pausas longas do roteiro, 0,8 s de silêncio no início); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Traduções do roteiro: o "vazio escuro" do P1 vira um vazio de pérola e lilás luminoso; nada é preto nem sombrio. Esta é a criação da tradição fon (nação Jeje), contraponto dos Ep. 1 e 2 (Ketu): a diferença de nação só aparece onde o roteiro pede (a bruma lilás de Nana Buluku, as duas luzes gêmeas, a serpente sustentando o mundo, os nomes Jeje, voduns e Daomé nas legendas); o resto reaproveita a gramática visual dos originais (céu pérola e dourado, terra ocre, barro cru que ganha vida). Nana Buluku, Mawu e Lisa SEM corpo e SEM rosto (só bruma e luz); sem Olodumarê (é outra cosmologia); sem rito, sem oferenda, sem búzios; a serpente é calma, sem presas.

## 1. Ficha do episódio
- Série: Nações, Parte 1. Título: "A criação contada pelo povo Jeje". Duração estimada: ~78,7 s de fala (inclui 0,8 s de silêncio inicial) + 7 s de cartela = ~85,7 s (alvo 1:10 a 1:30), estimada. 155 palavras, 13 falas.
- 7 planos, os mesmos P1 a P7 do roteiro, um por grupo de falas. Pausas longas (1,4 s) nas trocas para P2, P3, P4, P5, P6 e antes da L13, como no roteiro. P4 é o mais longo (~15 s, três falas): uma imagem larga com travelling lateral.
- Continuidade: abre a série Nações; vem depois do Ep. 51 (Origens: Aganju) e é o contraponto dos Ep. 1 e 2 (A Criação, versão iorubá/Ketu). A serpente é a mesma de Oxumaré (Ep. 30), agora como Aido Hwedo; as figuras de barro são as do Ep. 6. O Ep. 53 (Parte 2, Dan) reaproveita as imagens do P4 e do P7 daqui. A cartela final chama a Parte 2.

```python
GROUPS = [['L01', 'L02'], ['L03', 'L04'], ['L05', 'L06'], ['L07', 'L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Aido Hwedo, a serpente (P4, P6, P7) | `episodios/ep30/anime80/arte/cenarios/C_oxumare.png` (fichas 4.20 e 4.35 do `PERSONAGENS_ANIME80.md`) | referência prevista (nasce no Ep. 30). Mesma serpente de faixas largas verde `#2E8B57` e amarelo-ouro `#F2C230`, barriga clara, reflexos de arco-íris só como brilho, cabeça elegante, olho calmo, boca fechada, sem presas, sem língua à mostra; aqui é Aido Hwedo, "a serpente do arco-íris" fon |
| Humano e humana de barro (P5) | `ep06/anime80/arte/cenarios/C_homem_barro.png`, `C_mulher_barro.png` (fichas 4.2 e 4.3, variante "barro cru" `#A5653F`) | referências previstas (nascem no Ep. 6) |
| Nana Buluku (P1, P3), SEM corpo | sem folha (ficha 4.37) | só bruma lilás `#9B7DB8` e branco `#F2EEF5` (a cor pública de Nanã, que no Jeje é vodum; não é a Nanã do Ketu), sem rosto, sem mãos, sem silhueta humana |
| Mawu e Lisa (P3, P4, P5, P6), SEM corpo | sem folha (ficha 4.37) | duas luzes gêmeas, cada uma com halo e quatro pontas de brilho: Mawu em luz pérola-prata `#E8EEF5` com borda dourada (na tradição fon, a lua) e Lisa em luz dourada `#FFE6A3` (o sol). Mawu viaja como luz pérola-dourada na boca da serpente (P4) |
Savana do Daomé, vales, colinas, montanhas, esfera da terra e arco-íris são cenário, sem folha. Sem Olodumarê, sem Obatalá, sem povo.

## 3. Lista de imagens
Novas (7), em `episodios/ep52/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_bruma_nana_buluku.png | P01 |
| B2_savana_daome.png | P02 |
| B3_luzes_gemeas.png | P03 |
| B4_serpente_mawu.png | P04 |
| B5_barro_cor_de_pele.png | P05 |
| B6_esfera_pesada.png | P06 |
| B7_serpente_circulo.png | P07 |
Reaproveitadas: nenhuma imagem pronta serve (a criação Jeje é outra história); o que se reaproveita são as FOLHAS (`C_oxumare.png`, `C_homem_barro.png`, `C_mulher_barro.png`) e o estilo de céu pérola e dourado dos Ep. 1 e 2 (`ep01/.../B1_orum_mar.png` como referência de céu). Sem folhas novas para gerar.

## 4. Cartelas
- Abertura: "NAÇÕES · PARTE 1" (dourado, 50) + "A CRIAÇÃO CONTADA" / "PELO POVO JEJE" (branco, 70), nos primeiros 4 s do P1 (o título entra no 0,8 s de silêncio).
- Legendas douradas de nome: "Daomé" em L02; "Jeje" e "voduns" em L03; "Ketu" em L04; "Nana Buluku" em L05; "Mawu" e "Lisa" em L06; "Aido Hwedo" em L07; "Dan" em L13.
- Final: "NA PARTE 2" / "DAN, A SERPENTE DO ARCO-ÍRIS" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A mãe que ninguém viu   [L01, L02] · ~0,8 a 11,6 s (estimado)
Intenção: Abrir com o mistério de uma presença antes do mundo, feita só de bruma e luz.
Narração: L01 "Antes de existir o mundo, havia uma mãe que ninguém jamais viu." L02 "Essa história vem do povo fon, do antigo Daomé, na África Ocidental."
Imagem: NOVA B1_bruma_nana_buluku.png
Prompt da imagem: Um vazio luminoso e sem chão, plano vertical: uma bruma densa e macia de lilás `#9B7DB8` e branco `#F2EEF5` enche todo o quadro em camadas largas e onduladas, como véus de nuvem; no centro-esquerda a bruma se adensa em um coração de luz branco-pérola mais forte, sem forma, sem corpo, sem rosto, sem mãos, sem silhueta; pontinhos de luz pérola flutuando em volta, e um brilho muito suave rosa-dourado na borda de cima. Coração de luz entre y 500 e 1000. Canto inferior direito: bruma calma. [ESTILO]. Referência de cor ← ep31 B2_lago_nana.png (lilás e branco de Nanã), só a cor. Sem pessoa, sem forma humana, sem preto, sem terra.
Câmera (código): avança devagar para dentro da bruma: (0,5, 0,5, zoom 1,0) → (0,45, 0,48, zoom 1,4), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título nos primeiros 4 s; `particles` de pérola subindo e girando devagar; `glow_at` branco-pérola no coração, pulsando; camadas da bruma deslizando em parallax (duas camadas em velocidades diferentes); legenda "Daomé" em L02.
Som: vazio com um tom grave e longo, um sino suave quando o título entra; sem ambiente de terra; música de mistério e respeito.
Continuidade: abre a série e o episódio; a bruma volta a se abrir no P3.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: Nana Buluku sem corpo e sem rosto; sem Olodumarê; luminoso. Ok.

### P02, A savana do Daomé   [L03, L04] · ~13,0 a 25,1 s (estimado)
Intenção: Situar a história no seu lugar e na sua nação (Jeje, voduns) e avisar que é outra versão da criação.
Narração: L03 "Ela é contada no candomblé Jeje, onde as divindades se chamam voduns." L04 "A criação iorubá, a da nação Ketu, o canal já contou. Esta é outra versão."
Imagem: NOVA B2_savana_daome.png
Prompt da imagem: Savana do antigo Daomé ao amanhecer, plano geral vertical largo: terra ocre-avermelhada e capim dourado até o horizonte, palmeiras de dendê altas e esparsas em grupos, algumas acácias de copa chata, um céu limpo em degradê de azul-claro, rosa e dourado com o sol nascendo baixo no horizonte (em y 800), uma névoa fina de pérola rente ao chão e pássaros pequenos cruzando; sem gente, sem casa, sem animais grandes. Palmeiras entre y 450 e 900; horizonte em y 800. Canto inferior direito: capim e terra calmos. [ESTILO]. Referência de céu ← ep01 B1_orum_mar.png (mesma luz de amanhecer). Sem pessoas, sem rito, sem oferenda.
Câmera (código): panorâmica lenta da esquerda para a direita: (0,3, 0,55, zoom 1,3) → (0,7, 0,52, zoom 1,3), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Jeje" e "voduns" em L03 e "Ketu" em L04; `sweep` de luz do sol nascendo; poeira dourada; pássaros em `particles`; folhas das palmeiras em seno leve.
Som: savana ao amanhecer, vento no capim, pássaros ao longe; música de maravilha e calma.
Continuidade: a luz do amanhecer é a da cena seguinte e o chão ocre é o da terra que será moldada; leva ao P3 (o céu se abre).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem gente; luminoso. Ok.

### P03, As luzes gêmeas   [L05, L06] · ~26,5 a 38,6 s (estimado)
Intenção: Nana Buluku dá à luz Mawu e Lisa, e se retira: a bruma se abre, duas luzes saem juntas, a bruma some.
Narração: L05 "Nana Buluku deu à luz dois filhos gêmeos e, depois disso, se retirou." L06 "Os gêmeos se chamam Mawu e Lisa, e a eles coube criar o mundo."
Imagem: NOVA B3_luzes_gemeas.png
Prompt da imagem: Céu aberto em pérola e dourado, plano vertical: no alto, a bruma lilás e branca se abre em duas grandes cortinas para os lados, ficando mais fina e transparente nas bordas, e deixa ver um céu limpo azul-pérola e rosa; no centro-esquerda saem e flutuam juntas duas luzes gêmeas, bem próximas e girando uma em volta da outra: uma luz pérola-prata `#E8EEF5` (Mawu) e uma luz dourada `#FFE6A3` (Lisa), cada uma com um halo e quatro pontas de brilho, rastros de luz curvos entre elas; faíscas e pontinhos de pérola caindo; bem embaixo, ao longe, uma faixa de terra ocre ainda sem forma. Luzes entre y 500 e 850 (x 250 a 550). Canto inferior direito: céu e terra calmos. [ESTILO]. Referências: bruma ← B1_bruma_nana_buluku.png. Sem corpo, sem rosto, sem mãos, sem silhueta humana, sem preto.
Câmera (código): acompanha as luzes subindo e se afastando da bruma: (0,5, 0,7, zoom 1,1) → (0,4, 0,4, zoom 1,4), ease in-out, 12,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Nana Buluku" em L05 e "Mawu" e "Lisa" em L06 (cada nome ao lado da luz certa, ao lado do halo, nunca sobre a janela de Libras); as duas luzes em órbita em código (raio 40 px); a bruma sai das bordas em fade e se afasta; glints; trilhas em `particles`.
Som: um sino suave de dois tons que se enlaçam; vento muito leve; música de nascimento e ternura.
Continuidade: a bruma do P1; as luzes são as mesmas dos P4 a P6; leva ao P4 (a serpente).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: nenhuma forma humana; sem Olodumarê; luminoso. Ok.

### P04, A serpente que molda a terra   [L07, L08, L09] · ~40,0 a 55,0 s (estimado)
Intenção: Mawu viaja na boca da serpente enorme, e por onde ela passa a terra plana ganha vales, colinas e montanhas.
Narração: L07 "Mawu viajava na boca de uma serpente enorme, Aido Hwedo, enquanto moldava a terra." L08 "Onde a serpente se retorcia, a terra ganhava vales e colinas." L09 "Onde ela parava para descansar, erguiam-se as montanhas."
Imagem: NOVA B4_serpente_mawu.png
Prompt da imagem: Plano geral vertical largo da terra recém-moldada ao amanhecer dourado, câmera baixa: da esquerda para a direita, uma serpente enorme, nobre e calma, de faixas largas e suaves de verde `#2E8B57` e amarelo-ouro `#F2C230`, barriga clara, reflexos de arco-íris só como brilho, avança em curvas largas pelo chão ocre; a cabeça elegante, olho grande e tranquilo, boca fechada sem presas, segura entre os lábios uma luz pérola-dourada brilhante (Mawu, só luz, sem corpo), que ilumina o chão à frente; atrás da cabeça, por onde o corpo passou, a terra plana já tem vales suaves e colinas verdes e douradas com filetes de água brilhante; no fundo à direita, onde a serpente repousa numa curva larga, erguem-se montanhas azul-esverdeadas e rosadas com topos de luz. Cabeça e luz entre y 700 e 1000 (x 150 a 450); colinas entre y 850 e 1250; montanhas entre y 400 e 850 (x 450 a 1000). Canto inferior direito: chão ocre calmo. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; savana ← B2_savana_daome.png. Sem presas, sem língua à mostra, sem corpo na luz da boca, sem gente, sem preto.
Câmera (código): travelling lateral baixo da esquerda para a direita: (0,3, 0,6, zoom 1,3) → (0,72, 0,55, zoom 1,3), ease in-out, 15,0 s (em L07 a cabeça com a luz; em L08 os vales e colinas; em L09 as montanhas); tremida leve (amplitude 3 px) só quando as montanhas se erguem em L09.
Cel: nenhum.
Luz e efeitos: legenda dourada "Aido Hwedo" em L07; luz da boca em `glow_at` pérola-dourado pulsando; faíscas; as colinas sobem 30 px e as montanhas 60 px em código (efeito de erguer); poeira dourada; reflexos de arco-íris em `sweep` lento nas escamas; água dos vales em glints.
Som: deslizar suave e grave de serpente grande, terra se acomodando, um estrondo longo e baixo nas montanhas (L09); música de maravilha e criação.
Continuidade: a luz da boca é uma das gêmeas do P3 (Mawu); a serpente é a de Oxumaré; o Ep. 53 reaproveita esta imagem (P4); leva ao P5.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: serpente calma, sem presas; Mawu só luz; luminoso. Ok.

### P05, O barro que ganha cor   [L10] · ~56,4 a 61,2 s (estimado)
Intenção: Mawu molda os primeiros humanos em barro e a vida vem com a luz: ternura, sem rito.
Narração: L10 "Depois, numa das versões, Mawu moldou os primeiros humanos em barro."
Imagem: NOVA B5_barro_cor_de_pele.png
Prompt da imagem: Margem de um rio de barro claro em luz dourada de amanhecer, plano médio vertical, plongée suave: duas figuras humanas adultas lado a lado e de frente em três quartos, de pé, um homem e uma mulher de uns 30 anos, olhando uma para a outra e depois para a luz; ambas moldadas em barro cru fosco `#A5653F` com marcas de dedo; um feixe suave de luz pérola-dourada desce do alto à esquerda (a luz de Mawu, sem corpo, sem mãos) e toca primeiro a cabeça e os ombros do homem, onde o barro vira pele marrom-média quente e viva, e a cor já desce pelo peito; a mulher ao lado ainda em barro cru, com o primeiro brilho de cor na testa; panos de algodão cru `#D8C7A3` (na cintura dele; sob os braços dela), descalços, braços soltos; juncos e água calma na margem, palmeiras de dendê ao fundo. Rostos entre y 450 e 720. Canto inferior direito: margem e água calmas. [ESTILO]. Referências ligadas: homem → C_homem_barro.png (variante barro cru); mulher → C_mulher_barro.png (variante barro cru). Sem oleiro, sem mãos desenhadas na luz, sem rito, sem corpo de Mawu, sem preto.
Câmera (código): plongée suave descendo e aproximando: (0,45, 0,38, zoom 1,0) → (0,42, 0,52, zoom 1,3), ease in-out, 4,8 s; sem tremida.
Cel: opcional, duas versões do rosto (cru e vivo) em fade cruzado de 1 s, o da esquerda primeiro, o da direita 1 s depois.
Luz e efeitos: o feixe de Mawu desce em `rays_layer`; poeira dourada; glints na água; o fade de cor do barro em código (de `#A5653F` fosco para pele viva).
Som: um sopro leve de vento, um som macio de barro que se firma e um acorde quente; música de ternura.
Continuidade: as figuras de barro do Ep. 6, mas aqui sem Nanã nem Obatalá; a luz é a de Mawu do P4; leva ao P6.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem rito; sem corpo para Mawu; luminoso. Ok.

### P06, A terra pesada demais   [L11, L12] · ~62,6 a 72,1 s (estimado)
Intenção: O mundo é pesado demais e a serpente se enrola embaixo dele para sustentá-lo.
Narração: L11 "Só que a terra ficou pesada demais." L12 "Então Mawu pediu à serpente que se enrolasse embaixo do mundo e o sustentasse."
Imagem: NOVA B6_esfera_pesada.png
Prompt da imagem: Céu aberto de pérola e lilás claro com pequenas estrelas de luz, plano vertical: no alto-centro, a esfera da terra, grande e carregada de montanhas, vales, colinas verdes e douradas e mares azul-petróleo claros, parecendo pesada, com anéis de luz suave ao redor como pressão; embaixo dela, a serpente enorme e calma de faixas verde `#2E8B57` e amarelo-ouro `#F2C230`, olho tranquilo e luminoso, boca fechada, se enrolando em voltas largas para recebê-la, a cabeça erguida e a cauda ainda aberta; ao lado da cabeça, a luz pérola-dourada de Mawu, pequena, com halo. Esfera entre y 400 e 950 (x 200 a 700); serpente entre y 800 e 1350, x abaixo de 650. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; terra ← B4_serpente_mawu.png (montanhas e vales). Sem presas, sem gente, sem preto, sem monstro.
Câmera (código): órbita aproximada em pan e zoom: (0,35, 0,45, zoom 1,05) → (0,6, 0,6, zoom 1,3), ease in-out, 9,5 s; sem tremida.
Cel: opcional, a esfera da terra (recorte) descendo 80 px em código durante L11, e a serpente se fechando em volta dela em L12.
Luz e efeitos: anéis de pressão em `rays_layer`; leve tremida só no instante em que a esfera desce (amplitude 3 px, 0,3 s); glow pérola-dourado de Mawu; reflexos de arco-íris nas escamas.
Som: um grave profundo e pesado quando a esfera desce, e um deslizar longo e suave da serpente; música de peso e cuidado.
Continuidade: a esfera de terra feita das montanhas do P4; a serpente do P4; leva ao P7 (o círculo se fecha).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: serpente calma, sem presas; luminoso. Ok.

### P07, O círculo sem fim   [L13] · ~73,5 a 78,7 s (estimado) + cartela
Intenção: A serpente fecha o círculo debaixo do mundo, e um arco-íris tênue nasce: Aido Hwedo e o nome Dan.
Narração: L13 "Ela ficou lá, mordendo a própria cauda. Muitos a chamam de Dan."
Imagem: NOVA B7_serpente_circulo.png
Prompt da imagem: O mesmo céu de pérola e lilás claro, plano vertical: a serpente enorme de faixas verde `#2E8B57` e amarelo-ouro `#F2C230` forma um grande anel fechado e luminoso sob a esfera da terra, a cabeça elegante segurando suavemente a ponta da própria cauda entre os lábios, boca fechada em volta da cauda, sem presas à mostra, olho calmo; a esfera da terra repousa estável sobre o anel, com seus montes, vales e mares; atrás do globo, no horizonte do céu, um arco-íris tênue e translúcido de sete cores em névoa curva-se, só uma promessa de cor; pontinhos de luz subindo do anel. Anel entre y 650 e 1300 (x 80 a 700); arco-íris entre y 300 e 700. Canto inferior direito: céu calmo. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; terra ← B6_esfera_pesada.png. Sem presas, sem sangue, sem expressão de ataque, sem preto.
Câmera (código): recua devagar: (0,4, 0,6, zoom 1,4) → (0,5, 0,5, zoom 1,0), ease in-out, 5,2 s; depois cartela.
Cel: nenhum.
Luz e efeitos: legenda dourada "Dan" em L13 (depois de "Muitos a chamam de"); o anel pulsa em `glow_at` pérola; `sweep` de reflexos de arco-íris correndo pelas escamas; o arco-íris tênue aparece em fade (alfa 0 a 60%); fade suave para dourado na cartela.
Som: um grave longo e quente; o som suave de um círculo se fechando (um sino baixo); silêncio na cartela; música calma e de mistério.
Continuidade: a serpente do P6, agora com o círculo fechado; o Ep. 53 reaproveita esta imagem; leva à cartela da Parte 2.
Corte: fade para a cartela final.
Regras: boca fechada em volta da cauda, sem presas e sem violência; luminoso. Ok.

## 5. Notas para o Vinicius
1. Cor das luzes gêmeas: o roteiro propõe Mawu dourada e Lisa prateada. Na tradição fon que o próprio roteiro cita (Wikipedia, Mawu-Lisa), Mawu é a lua e Lisa é o sol; segui a referência pública (Mawu pérola-prata, Lisa dourada). Para não divergir do roteiro, a luz na boca da serpente é pérola com borda dourada.
2. A ficha 4.20 da serpente diz "a cabeça fica junto da cauda, sem morder", mas a narração do Ep. 52 diz "mordendo a própria cauda"; fiz a cabeça segurar de leve a ponta da cauda, boca fechada, sem presas.
3. A bruma lilás e branca de Nana Buluku é cor de Nanã (a mesma cor pública), só como luz e sem corpo; não é a Nanã do Ketu (Ep. 6 e 7).

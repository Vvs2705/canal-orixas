# Decupagem anime80 · Ep. 53, Nações, Parte 2: Dan, a serpente do arco-íris

Padrão: `docs/DECUPAGEM_ANIME80.md`. Roteiro: `episodios/ep53/texto/roteiro.md` (narração intocada). Tempos ESTIMADOS (palavras ÷ 2,3 por segundo, +0,35 s entre falas, +1,4 s nas pausas longas do roteiro, 0,8 s de silêncio no início); trocar pelos reais do `tempos.json` quando houver voz. Os cortes caem no meio da pausa entre falas.

[ESTILO] = "estilo anime de TV dos anos 80, cel shading, traço limpo, cores quentes e luminosas, formato vertical 9:16, canto inferior direito calmo (sem rosto, mão ou objeto), nada importante em x 678–930 / y 1164–1500". Esta é a versão Jeje de Oxumaré (Ep. 30 e 31): a serpente, o arco-íris e o rio vêm dos originais; a diferença de nação aparece só onde o roteiro pede (Dan e Aido Hwedo ligados, o antigo Daomé, os voduns, a savana ocre, a ponte entre as pessoas e os voduns, o gancho da Kaiala). Dan é vodum, não orixá. Serpente calma, sem presas, sem língua à mostra, boca fechada. Mawu e Kaiala SEM corpo e SEM rosto (só luz e água). Sem rito, sem oferenda, sem altar, sem figurantes (o "símbolo de devoção" do P6 é a serpente sobre o reino, nunca gente adorando). Sem sincretismo católico.

## 1. Ficha do episódio
- Série: Nações, Parte 2. Título: "Dan, a serpente do arco-íris". Duração estimada: ~91,3 s de fala (inclui 0,8 s de silêncio inicial) + 7 s de cartela = ~98 s, estimada. 184 palavras, 13 falas. O alvo é 1:10 a 1:30: ver Riscos (a fala sozinha já passa de 1:30 com as pausas longas; não mexi na narração).
- 8 planos. O P1 do roteiro (L01 a L03, ~18 s) foi dividido em dois: P1 com L01 e L02 (a serpente no céu) e P2 com L03 (a savana, onde a nação é dita), para a imagem acompanhar a fala; os outros seguem o roteiro. Pausas longas (1,4 s) antes de L04, L06, L08, L10, L11 e L13, como no roteiro.
- Continuidade: segue o Ep. 52 (Parte 1, a criação Jeje) e reaproveita três imagens dele (savana, serpente com luz na boca, serpente em círculo) e uma do Ep. 30 (arco-íris sobre o vale). É a mesma serpente de Oxumaré (`C_oxumare.png`), aqui como Dan e Aido Hwedo. O P8 abre o gancho da Parte 3 (Kaiala, Ep. 54): mar sem personagem.

```python
GROUPS = [['L01', 'L02'], ['L03'], ['L04', 'L05'], ['L06', 'L07'], ['L08', 'L09'], ['L10'], ['L11', 'L12'], ['L13']]
```

## 2. Elenco
| Personagem | Referência | Estado |
|---|---|---|
| Dan, a serpente (P1, P3, P4, P5, P6, P7 pequena) | `episodios/ep30/anime80/arte/cenarios/C_oxumare.png` (fichas 4.20 e 4.35 do `PERSONAGENS_ANIME80.md`) | referência prevista (nasce no Ep. 30). Serpente enorme, nobre e esguia, faixas largas e suaves de verde `#2E8B57` e amarelo-ouro `#F2C230`, barriga clara, reflexos de arco-íris só como brilho nas escamas, cabeça elegante, olho grande, calmo e luminoso, boca fechada, sem presas, sem língua, sem asas, sem chifres; aqui é Dan (o roteiro: "muitos ligam" à Aido Hwedo; a mesma serpente) |
| Mawu (P4, só luz na boca da serpente) | sem folha | luz pérola-dourada com halo, sem corpo, sem rosto (como no Ep. 52, B4) |
| Kaiala (P8, gancho) | sem imagem | só o mar; ela aparece no Ep. 54 |
Savana do Daomé, rio, chuva, reino de muros de barro ocre, arco-íris e mar são cenário, sem folha. Sem figurantes, sem Olodumarê, sem orixás.

## 3. Lista de imagens
Novas (4), em `episodios/ep53/anime80/arte/cenarios/`:
| Arquivo | Plano |
|---|---|
| B1_dan_circulo_ceu.png | P01 |
| B3_dan_rio_arcoiris.png | P03 |
| B6_reino_muros_ocre.png | P06 |
| B8_mar_gancho.png | P08 |
Reaproveitadas (4):
- P02 = REUSO `/mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B2_savana_daome.png` (a savana ocre e as palmeiras ao amanhecer; câmera em sentido contrário ao do Ep. 52).
- P04 = REUSO `/mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B4_serpente_mawu.png` (a serpente com a luz pérola-dourada na boca, vales e colinas surgindo; aqui os vales são "rios e vales" com glints de água).
- P05 = REUSO `/mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B7_serpente_circulo.png` (a serpente em círculo fechado sob a esfera da terra).
- P07 = REUSO `/mnt/project-files/canal-orixas/episodios/ep30/anime80/arte/cenarios/B5_arco_iris_chuva.png` (o grande arco-íris sobre o vale verde e dourado, com a serpente pequena deitada ao longo do arco).
Dependência: o Ep. 52 e o Ep. 30 geram as imagens reaproveitadas antes. Referências de cenário ligadas nas novas: `ep52/.../B2_savana_daome.png`, `ep30/.../B3_oxumare_emerge.png`, `ep30/.../B5_arco_iris_chuva.png`. Sem folhas novas para gerar.

## 4. Cartelas
- Abertura: "NAÇÕES · PARTE 2" (dourado, 50) + "DAN, A SERPENTE" / "DO ARCO-ÍRIS" (branco, 70), nos primeiros 4 s do P1 (entra no 0,8 s de silêncio).
- Legendas douradas de nome: "Dan" e "Daomé" em L02; "Jeje" e "voduns" em L03; "Oxumaré" e "Dan" em L04; "Mawu" em L06; "Angola" e "Kaiala" em L13.
- Final: "NA PARTE 3" / "KAIALA, A SENHORA DO MAR" / "SIGA O CANAL". Entra ~0,4 s depois de L13.

---

### P01, A serpente que veste todas as cores   [L01, L02] · ~0,8 a 12,5 s (estimado)
Intenção: Apresentar Dan: uma serpente imensa, calma, que sustenta o mundo, sobre a terra do antigo Daomé.
Narração: L01 "Existe uma serpente que sustenta o mundo e veste todas as cores." L02 "Ela se chama Dan, e a história vem do povo fon, do antigo Daomé."
Imagem: NOVA B1_dan_circulo_ceu.png
Prompt da imagem: Savana do antigo Daomé ao amanhecer dourado vista de baixo, plano vertical: terra ocre-avermelhada e capim dourado, palmeiras de dendê esparsas embaixo e um céu em degradê de azul-claro, rosa e dourado com nuvens de bordas douradas; no céu, enorme e acima da savana, uma serpente nobre e esguia forma um grande círculo aberto, o corpo longo e liso em faixas largas e suaves de verde `#2E8B57` e amarelo-ouro `#F2C230`, barriga mais clara, com reflexos de arco-íris correndo pelas escamas só como luz; a cabeça elegante, de olho grande, calmo e luminoso, boca fechada, sem presas, repousa perto da cauda sem tocá-la. Serpente entre y 250 e 950 (x 100 a 900); palmeiras entre y 1000 e 1300. Canto inferior direito: capim e terra calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; savana ← ep52 B2_savana_daome.png. Sem presas, sem língua, sem gente, sem preto, sem bandeira de arco-íris.
Câmera (código): orbita devagar (pan e zoom): (0,35, 0,42, zoom 1,1) → (0,65, 0,48, zoom 1,3), ease in-out, 11,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: título nos primeiros 4 s; `sweep` de reflexos de arco-íris correndo pelas escamas; legendas douradas "Dan" e "Daomé" em L02; poeira dourada; pássaros pequenos em `particles`; palmeiras em seno leve.
Som: vento largo no capim, um tom longo e grave de ambiente (sem voz, sem canto), sino suave quando o título entra; música de mistério e maravilha.
Continuidade: abre o episódio; a savana é a do Ep. 52; leva ao P2 (a mesma terra, vista de baixo).
Corte: seco.
Regras: serpente calma, sem presas; sem gente; luminoso. Ok.

### P02, A nação dos voduns   [L03] · ~12,8 a 18,9 s (estimado)
Intenção: Dizer de onde vem a história: o candomblé Jeje, a nação dos voduns, na África e no Brasil.
Narração: L03 "É contada no candomblé Jeje, a nação dos voduns, na África e no Brasil."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B2_savana_daome.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: savana do antigo Daomé ao amanhecer, terra ocre-avermelhada, capim dourado, palmeiras de dendê em grupos, céu azul-claro, rosa e dourado com sol baixo no horizonte em y 800, sem gente, canto inferior direito calmo).
Câmera (código): panorâmica lenta, em sentido contrário ao do Ep. 52: (0,7, 0,52, zoom 1,25) → (0,3, 0,55, zoom 1,25), ease in-out, 6,1 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Jeje" e "voduns"; sol baixo com `sweep`; poeira dourada; pássaros em `particles`.
Som: savana ao amanhecer, vento no capim; música calma.
Continuidade: a terra do P1 vista de frente; leva ao P3 (o rio).
Corte: seco, depois da pausa longa de 1,4 s (a pausa vem antes do P3).
Regras: sem gente, sem rito; luminoso. Ok.

### P03, Dan sai do rio   [L04, L05] · ~20,3 a 34,1 s (estimado)
Intenção: Ligar Dan a Oxumaré (a mesma serpente do arco-íris em outra nação) e mostrar a serpente emergindo depois da chuva, cheia de vida e movimento.
Narração: L04 "O canal já contou Oxumaré, do Ketu. No Jeje, o vodum que corresponde a ele é Dan." L05 "Dan é a serpente do arco-íris, ligada à força da vida e ao movimento."
Imagem: NOVA B3_dan_rio_arcoiris.png
Prompt da imagem: Câmera baixa, quase na altura da água, na savana do antigo Daomé logo depois de uma chuva, luz dourada de fim de manhã, plano geral vertical: de um rio largo e calmo azul-claro e prata, entre margens de capim molhado e palmeiras de dendê, emerge uma serpente enorme e nobre de faixas largas de verde `#2E8B57` e amarelo-ouro `#F2C230` com reflexos de arco-íris, subindo em curva alta e elegante, a cabeça calma e bela erguida, olho grande e tranquilo, boca fechada, sem presas, a água escorrendo do corpo em fios de prata; atrás dela, no céu, um arco-íris amplo de sete faixas em névoa luminosa se abre de um lado ao outro entre nuvens de chuva que se afastam com bordas douradas; gotas brilhando no ar e nas folhas. Cabeça entre y 350 e 650; curva do corpo entre y 600 e 1250, x abaixo de 650; arco entre y 250 e 850. Canto inferior direito: água e capim calmos. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; rio e pose ← ep30 B3_oxumare_emerge.png; arco ← ep30 B5_arco_iris_chuva.png; savana ← ep52 B2_savana_daome.png. Sem presas, sem língua, sem gente, sem bandeira, sem preto.
Câmera (código): sobe acompanhando a serpente: (0,5, 0,75, zoom 1,1) → (0,5, 0,35, zoom 1,3), ease in-out, 13,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legendas douradas "Oxumaré" e "Dan" em L04; gotas em `particles` caindo; o arco-íris acende em fade (alfa 30% a 100%) durante L05; glints na água; reflexos de arco-íris em `sweep` pelas escamas.
Som: chuva que termina, gotas, água escorrendo, um grave suave de vida; música quente e de movimento.
Continuidade: a serpente é a mesma de Oxumaré (Ep. 30) e a do P1; o rio e a pose lembram o Ep. 30 P4; leva ao P4.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: serpente calma; Dan vodum, não orixá; luminoso. Ok.

### P04, A serpente que abriu os rios   [L06, L07] · ~35,5 a 49,3 s (estimado)
Intenção: Mostrar a serpente da criação fon carregando Mawu, e os rios e vales abertos pelo corpo dela, ligados a Dan por "muitos".
Narração: L06 "Na criação fon, uma serpente gigante carregava Mawu na boca, enquanto ela moldava a terra." L07 "Muitos ligam essa serpente a Dan e dizem que o corpo dela abriu rios e vales."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B4_serpente_mawu.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: serpente enorme de faixas verde e amarelo-ouro avançando por uma terra ocre ao amanhecer, com uma luz pérola-dourada na boca, vales e colinas surgindo atrás dela e montanhas ao fundo; sem presas, sem gente).
Câmera (código): travelling lateral baixo, da direita para a esquerda (contrário ao do Ep. 52): (0,7, 0,58, zoom 1,3) → (0,3, 0,6, zoom 1,3), ease in-out, 13,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: legenda dourada "Mawu" em L06; a luz da boca pulsando; em L07 os fios de água dos vales ganham `sweep` azul-claro e prata (rios se abrindo); glints; poeira dourada.
Som: deslizar suave e grave, água começando a correr, terra se acomodando; música de maravilha.
Continuidade: imagem do Ep. 52; leva ao P5.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: Mawu só luz; serpente calma; luminoso. Ok.

### P05, O círculo que sustenta o mundo   [L08, L09] · ~50,7 a 61,5 s (estimado)
Intenção: O círculo sem fim: a serpente embaixo do mundo, mordendo a própria cauda, símbolo de continuidade, riqueza e energia.
Narração: L08 "Depois, ela se enrolou embaixo do mundo, mordendo a própria cauda, para sustentá-lo." L09 "Esse círculo sem fim lembra continuidade, riqueza e energia da vida."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep52/anime80/arte/cenarios/B7_serpente_circulo.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: serpente enorme de faixas verde e amarelo-ouro em anel fechado sob a esfera da terra, a cabeça segurando de leve a ponta da cauda, boca fechada, sem presas, céu de pérola e lilás claro, arco-íris tênue ao fundo).
Câmera (código): órbita aproximada em pan e zoom, mais ampla que a do Ep. 52: (0,6, 0,55, zoom 1,1) → (0,35, 0,5, zoom 1,35), ease in-out, 10,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: o anel pulsa em `glow_at` pérola; `sweep` de arco-íris em volta do anel durante L09; partículas douradas girando em volta (energia da vida).
Som: um grave longo e quente, o sino baixo de um círculo; música calma.
Continuidade: imagem do Ep. 52; leva ao P6.
Corte: seco, depois da pausa longa de 1,4 s.
Regras: boca fechada em volta da cauda, sem presas; luminoso. Ok.

### P06, O símbolo do reino   [L10] · ~62,9 a 68,6 s (estimado)
Intenção: Dar escala histórica: no antigo Daomé, a serpente Dan é o maior símbolo de devoção, sobre o reino ao entardecer.
Narração: L10 "No antigo Daomé, a serpente Dan se tornou o maior símbolo de devoção."
Imagem: NOVA B6_reino_muros_ocre.png
Prompt da imagem: Câmera baixa em contra-plongée, entardecer rosa e dourado, plano geral vertical: um grande reino do antigo Daomé visto de longe, com muros baixos e largos de barro ocre com relevos geométricos simples (losangos e ondas), telhados de palha, palmeiras de dendê, ruas largas e vazias de terra batida em luz dourada; no céu sobre o horizonte, enorme e calma, a serpente de faixas verde `#2E8B57` e amarelo-ouro `#F2C230`, em curva larga e elegante, os reflexos de arco-íris nas escamas, olho sereno, boca fechada; a luz do pôr do sol dourando as bordas dos muros e das escamas. Serpente entre y 300 e 850; muros entre y 900 e 1300. Canto inferior direito: terra calma. [ESTILO]. Referências ligadas: serpente → C_oxumare.png; terra ← ep52 B2_savana_daome.png. SEM gente, SEM altar, SEM oferenda, SEM templo em uso, sem figuras nos relevos, sem presas, sem preto.
Câmera (código): contra-plongée, sobe de baixo: (0,45, 0,78, zoom 1,05) → (0,5, 0,42, zoom 1,3), ease in-out, 5,7 s; sem tremida.
Cel: nenhum.
Luz e efeitos: `sweep` dourado do pôr do sol nos muros; reflexos de arco-íris nas escamas; pássaros em `particles`; poeira dourada.
Som: o vento largo do entardecer e pássaros voltando; sem tambor e sem cantiga (nada que sugira rito); música de respeito.
Continuidade: o mesmo tom de terra e céu dos P2 e P3; leva ao P7 (o arco-íris).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: sem gente, sem rito (a devoção é dita, não mostrada); luminoso. Ok.

### P07, A ponte entre as pessoas e os voduns   [L11, L12] · ~70,0 a 83,8 s (estimado)
Intenção: O arco-íris como ponte entre as pessoas e os voduns, e o fecho do paralelo: dois nomes, duas nações, o mesmo arco.
Narração: L11 "Quando o arco-íris aparece depois da chuva, ele é visto como uma ponte sagrada entre as pessoas e os voduns." L12 "Dois nomes, duas nações, um mesmo arco de cores no céu."
Imagem: REUSO /mnt/project-files/canal-orixas/episodios/ep30/anime80/arte/cenarios/B5_arco_iris_chuva.png
Prompt da imagem: (reuso, não gerar de novo; se faltar: grande vale verde e dourado depois da chuva, luz de fim de tarde, enorme arco-íris suave e translúcido de sete cores em névoa ligando o horizonte à esquerda às nuvens de pérola e ouro à direita, a serpente pequena de verde e amarelo deitada ao longo do arco, rio azul-claro e prata e campo molhado embaixo, sem gente).
Câmera (código): panorâmica lenta ao longo do arco, da base ao alto: (0,2, 0,7, zoom 1,2) → (0,75, 0,35, zoom 1,2), ease in-out, 13,8 s; sem tremida.
Cel: nenhum.
Luz e efeitos: `sweep` de luz correndo ao longo do arco (da terra ao céu); gotículas em `particles`; em L12, os nomes "Oxumaré" e "Dan" (douradas) surgem um de cada lado do arco e se encontram no alto; glints no rio.
Som: gotas, um acorde grave e suave de ambiente (sem voz, sem canto), vento leve; música de maravilha.
Continuidade: o arco do Ep. 30; a serpente do P1; leva ao P8 (o mar).
Corte: seco, depois da pausa longa de 1,4 s.
Regras: arco-íris em luz e névoa, nunca bandeira; sem gente; luminoso. Ok.

### P08, O mar de outra nação   [L13] · ~85,2 a 91,3 s (estimado) + cartela
Intenção: O gancho: em outra nação, a Angola, uma senhora cuida do mar. Só o mar, grande e aberto, sem personagem.
Narração: L13 "Em outra nação, a Angola, quem cuida do mar é uma senhora chamada Kaiala."
Imagem: NOVA B8_mar_gancho.png
Prompt da imagem: Mar aberto ao entardecer rosa e dourado, plano geral vertical: ondas largas e longas em azul-claro `#8FC3E6` perto e azul-profundo luminoso `#2A6FA6` ao longe, espuma com luz prateada e pérola nas cristas, uma linha de luz dourada no horizonte (em y 750), céu em degradê rosa, dourado e azul-claro com nuvens suaves; um brilho prateado discreto sobre a água no centro-esquerda, como uma promessa de presença, sem forma, sem silhueta; sem barco, sem costa, sem gente. Horizonte em y 750; brilho entre y 800 e 1000. Canto inferior direito: mar calmo. [ESTILO]. Sem pessoa, sem silhueta humana, sem sereia, sem barco, sem preto.
Câmera (código): desliza sobre a água e se afasta: (0,5, 0,62, zoom 1,25) → (0,5, 0,45, zoom 1,0), ease in-out, 6,1 s; depois cartela.
Cel: nenhum.
Luz e efeitos: legendas douradas "Angola" e "Kaiala" em L13; ondas e brilho em `sweep` prata; glints; o brilho prateado pulsa uma vez na palavra "Kaiala"; fade suave para a cartela.
Som: mar largo e calmo, ondas longas; uma nota grave e acolhedora; silêncio na cartela.
Continuidade: abre a Parte 3 (Ep. 54): o mar do Ep. 54 será o mesmo mar, com o azul-profundo (nota 2).
Corte: fade para a cartela final.
Regras: Kaiala sem corpo nem rosto; sem sereia; luminoso. Ok.

## 5. Notas para o Vinicius
1. Duração: 184 palavras e seis pausas longas somam ~91 s de fala (estimado) mais 7 s de cartela, ~98 s, acima do alvo de 1:30. A voz real pode ser mais rápida; se não for, a saída é encurtar as pausas longas de 1,4 s para ~1,0 s (economiza ~2,4 s) ou cortar uma pausa. Não toquei na narração.
2. Cor do mar do gancho: o roteiro pede azul-claro `#8FC3E6` (a cor pública da Iemanjá), o Ep. 54 propõe azul-profundo `#2A6FA6` para o mar de Kaiala. Fiz o mar do P8 azul-claro perto e azul-profundo ao longe para ligar os dois.
3. Mawu como luz pérola-dourada (e não dourada pura) segue a nota 1 do Ep. 52.

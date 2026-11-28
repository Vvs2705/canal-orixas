# 07 — Edição | O bosque sagrado à beira do rio de Oxum

Referências: `references/07`, `playbooks/shorts.md` (passo 6), PERFIL §5, §6, §7, §11. Ferramenta: **pipeline anime80** do PERFIL §11 (`pipeline_anime80/gen_ep.py`, `render_ep.py`, 100% Python, sem crédito) ou **CapCut** em 9:16 como reserva. O pipeline é organizado por `episodios/epNN/`; este Short não tem número de episódio: **como entra no pipeline é decisão do dono** (não li os scripts). Nada foi gerado; tudo abaixo é instrução.

## Totais (CSV `04-cenas.csv`)
| Item | Valor |
|---|---|
| Imagens-base (cenas) | **22** (21 de narração + 1 de fechamento) |
| Cenas com movimento do pipeline (câmera, luz, partículas) | **22 de 22** |
| Clipes animados por IA (Hailuo/Veo/Flow) | **0** (PERFIL §5: não há vídeo de IA; §11: Flow e Higgsfield só se o dono pedir) |
| Cenas com personagem (Oxum) | **2** (cenas 6 e 15, 7,0 s no total) |
| Folha de referência | `C:\Users\VINICIUS\Videos\MEUS PROJETOS\Canal dark Orixas\episodios\ep19\anime80\arte\cenarios\C_oxum.png` (existe; ligar ao gerador nas cenas 6 e 15 e na capa C). Seed: não se aplica ao GPT Image 2/Tripo Canvas, que usam a folha ligada (DEC80 §3); se usar ferramenta com seed fixa, anotar a seed da cena 6 e repetir na 15 |
| Duração das cenas (soma do CSV) | 65,9 s (áudio ≈ 63 s + cartela 2,5 s) |
| Imagens a gerar (custo) | 22 + 3 capas + 3 miniaturas = 28 × 4 créditos (PERFIL §11) = **112 créditos**, só com o "sim" do dono |
| Voz | ≈ 720 caracteres falados (bloco de cima do `03-narracao.txt`); ElevenLabs sem créditos até ~06/12 (PERFIL §4, §11) |

## Quadro e janelas (PERFIL §5; vencem qualquer regra de edição)
- 1080x1920. Tudo que importa em **x 60–1020, y 250–1500**. Rostos no terço de cima (y 400–800).
- **Janela de Libras: 252x336 px em (678,1164)**, ou seja x 678–930, y 1164–1500, placa preta a 38%. Nenhum rosto, mão, legenda ou cartela nessa área. Por isso todas as cenas pedem "canto inferior direito calmo e liso".
- Libras: VLibras, avatar Ícaro retinto de roupa branca, sem logo, atraso máximo ~4 s da narração. **Glosa revisada por pessoa fluente em Libras, de preferência surda, antes de postar** (PERFIL §7).

## Ritmo (tempos estimados; refazer com o áudio real)
Troca de imagem a cada 2,0–4,0 s (`shorts.md`; PERFIL: sem outro número), um corte por frase ou meia frase, nunca no meio de uma palavra.
| Tempo | Cenas | O que acontece |
|---|---|---|
| 0:00–0:02 | 1 | frame 1 já com o rio e o ponto de luz; **sem intro, sem logo, sem vinheta**; voz entra em ≤ 0,3 s |
| 0:02–0:07 | 2–3 | mapa; **pausa longa 1,4 s** depois de "Ocidental" (dentro da cena 3) |
| 0:07–0:12 | 4–5 | grafia: cartela **"Osun"** na cena 4 e cartela **"Oxum"** na cena 5 (uma palavra por cena, grande, centro-alto, dentro de y 250–1500) |
| 0:12–0:19 | 6–7 | Oxum (cena 6, única com movimento de adereço) e a mata |
| 0:19–0:25 | 8–9 | [LOOP] "título internacional... já te conto qual"; **pausa longa 1,4 s** no fim da cena 9 |
| **0:25** | 10 | **quebra de padrão visual e sonora** (`references/07`, regra 6: 20–30 s): corte para a abóbada de luz, a trilha sobe ~2 dB por 1 s |
| 0:25–0:32 | 10–11 | contexto (cidade de barro junto da mata) |
| 0:32–0:39 | 12–13 | pagamento do loop: cartela **"UNESCO · 2005"** em texto simples (sem logotipo) na cena 12; **pausa longa 1,4 s** no fim da cena 13 |
| 0:39–0:47 | 14–16 | ponte com o Brasil; Oxum de frente (cena 15) e as cores (cena 16) |
| 0:47–0:51 | 17 | "Rito e fundamento são assunto de cada casa": a porta entreaberta |
| 0:51–0:57 | 18–19 | callback ao mapa e ao rio do início; **pausa longa 1,4 s** no fim da cena 19, antes da última fala (PERFIL §4) |
| 0:57–1:03 | 20–21 | CTA: pergunta em legenda/cartela, fora da janela de Libras |
| 1:03–1:06 | 22 | cartela **"Feito com IA · Libras: VLibras"** por 2,5 s, acima da janela de Libras; o áudio já terminou (Portão item 4) |
Pausas longas de 1,3 a 1,5 s: 4 no total (PERFIL §4: "antes da última fala e nas trocas de plano"); o texto da voz marca cada uma com `...` e a pausa entra na montagem. Tempos reais saem de `tempos.json`/`palavras.json` depois da voz.

## Movimento (PERFIL §5: não há vídeo de IA)
- Todas as imagens com movimento de **câmera, luz e partículas** do pipeline, conforme as colunas `camera` e `prompt_animacao` do CSV (`prompt_animacao` = instrução de luz/partícula do pipeline, não prompt de Hailuo/Veo).
- Zoom sutil por quadro-chave de escala (início e fim de cada imagem), no máximo um efeito por cena. Sem espelhar, sem zoom exagerado para "driblar" nada (`references/07`).

## Cartelas e textos na tela (todos entram na edição, nunca no prompt de imagem)
"Osun" (cena 4) · "Oxum" (cena 5) · "UNESCO · 2005" (cena 12) · pergunta do CTA (cenas 20–21) · "Feito com IA · Libras: VLibras" (cena 22). Fonte Titan One ou Lilita One, contorno `#1E0E28`, destaque `#FFE878`→`#F7A028`. **Conferir cada imagem gerada: se o gerador escrever letras no mapa ou na mata, regenerar.**

## Legenda: **NÃO CONFIRMADO**
O PERFIL §5 tem conflito (DEC80 "sem legenda" × descrição do Ep. 1 e ENG "legenda/karaokê"). O comando não preenche campo NÃO CONFIRMADO: **pergunta ao Vinicius**. Se ele confirmar legenda: fonte que não quebre acento, grande, dentro de y 250–1500 e **fora da janela de Libras**, uma frase por vez; escrever "Nigéria", "África" e "Patrimônio" com acento.

## Trilha e som (PERFIL §6)
- **Só trilha própria.** Short de 61–90 s no YouTube: nunca música comercial (Content ID). Opções: reaproveitar uma trilha já gerada dos episódios (custo zero; conferir se existe separada do `mix.wav`) ou gerar nova na ElevenLabs (só com o "sim" do dono).
- Instrumental/ambiente, calma, **sem batida**, ≈ −25 dB sob a voz; nada de funk ou letra ao lado de orixá (ENG §3). SFX só o "swell" de 1 s aos 0:25 e, opcional, água em volume muito baixo.
- **Voz:** ElevenLabs "Thiago – Warm and inviting", `eleven_v3`. Colar **só uma** das duas versões do `03-narracao.txt` (a de cima, limpa, ou a de baixo, com as tags `[warmly] [mysteriously] [cheerfully]` do PERFIL §4); a linha de separação é só um divisor, não faz parte do texto. **Testar a primeira geração antes de gastar o resto**; a alternativa VoiceStudio tem licença de pesos não comercial (PERFIL §4): evitar em vídeo monetizado.

## Exportação
MP4 1080x1920, mesma taxa de quadros dos 55 episódios (conferir `render_ep.py`; o curso aceita 30 ou 60 fps). Arquivo com o nome do título escolhido. Sem nenhum áudio de terceiros no mix.

## Anúncios intermediários
Não se aplica (Short não tem mid-roll).

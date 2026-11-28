# 07 — Edição | Oxum, o rio e o ouro: você se trata assim?

Referências: `references/07`, `playbooks/shorts.md` (passo 6), PERFIL §5, §6, §7, §11. Ferramenta: **pipeline anime80** do PERFIL §11 (`pipeline_anime80/gen_ep.py`, `render_ep.py`, 100% Python, sem crédito) ou **CapCut** em 9:16 como reserva. O pipeline é organizado por `episodios/epNN/`; este Short não tem número de episódio: **como entra no pipeline é decisão do dono** (não verifiquei os scripts).
Nada foi gerado. Tudo abaixo é instrução.

## Quadro e janelas (PERFIL §5; vencem qualquer regra de edição)
- 1080x1920. Tudo que importa em **x 60–1020, y 250–1500**. Rostos no terço de cima (y 400–800).
- **Janela de Libras: 252x336 px em (678,1164)**, ou seja x 678–930, y 1164–1500, placa preta a 38%. Nenhum rosto, mão, legenda ou cartela nessa área. Por isso todas as cenas pedem "canto inferior direito calmo".
- Libras: VLibras, avatar Ícaro retinto de roupa branca, sem logo, atraso máximo ~4 s da narração. **Glosa revisada por pessoa fluente em Libras, de preferência surda, antes de postar** (PERFIL §7). Gerar a glosa gasta tempo, não crédito, mas a fila de Libras já tem prioridade de outros episódios (PERFIL §7).

## Ritmo
| Tempo (estimado) | O que acontece | Regra |
|---|---|---|
| 0:00–0:04 | cena 1 já no frame 1, **sem intro, sem logo, sem vinheta**; voz entra em ≤ 0,3 s | gancho 1–3 s, `shorts.md` |
| 0:04–0:20 | cenas 2–7, troca a cada 2,5–4 s; **cartela "NÃO É REZA · NÃO É RITUAL"** na cena 5 (texto na edição, dentro do quadro seguro) | critério da skill: 2–4 s por plano |
| **~0:20–0:22** | **quebra de padrão visual e sonora**: primeiro corte depois dos 20 s (cena 8): a trilha sobe ~2 dB por 1 s e o plano muda de céu/água calma para correnteza em movimento | `references/07` regra 6 (20–30 s) |
| 0:30–0:37 | cenas 12–13: [LOOP] "E VOCÊ?" com a figura virando o rosto | retenção |
| 0:37–0:44 | cena 14: respiro; trilha cai ~3 dB; pausa de ~2,5 s | único momento lento |
| 0:44–0:59 | cenas 15–18, pagamento do loop | |
| 0:59–1:04 | cena 19 (Oxum, **[CHAVE]**): única cena com movimento de personagem e de adereço (brilho do abebé, pano ao vento) | |
| 1:04–1:10 | cena 20: legenda da pergunta e, nos **últimos 1,5 s**, cartela "Feito com IA · Libras: VLibras" (fora da janela de Libras, ou acima dela) | Portão item 4 |
Cortes seguem as frases da voz (um corte por frase, nunca no meio). **Pausas longas de 1,3 a 1,5 s** inseridas nas trocas de plano em F1→F2, F3→F4, F5→F6 e F7→F8 (PERFIL §4); o texto da voz usa só `...`. Tempos reais saem de `tempos.json`/`palavras.json` depois da voz.

## Movimento (PERFIL §5: não há vídeo de IA)
- Todas as imagens com movimento de **câmera, luz e partículas** do pipeline, conforme as colunas `camera` e `prompt_animacao` do CSV (aqui `prompt_animacao` = instrução de luz/partícula do pipeline, **não** prompt de Hailuo/Veo: o PERFIL §11 diz que Higgsfield/Flow só se o dono pedir).
- Zoom sutil por quadro-chave de escala (início e fim de cada imagem), no máximo um efeito por cena. Sem espelhar, sem zoom exagerado para "driblar" nada (`references/07`, 🚫).
- Cena 11 ("por brilhar"): um único clarão na palavra, nada além.

## Legenda: **NÃO CONFIRMADO**
O PERFIL §5 tem conflito (DEC80 "sem legenda" × descricao do Ep. 1 e ENG "legenda/karaokê"). O comando não preenche campo NÃO CONFIRMADO: **pergunta ao Vinicius**. Se ele confirmar legenda: fonte que não quebre acento, grande, dentro de y 250–1500 e **fora da janela de Libras**, contorno `#1E0E28`, destaque dourado `#FFE878`→`#F7A028`, uma frase por vez; corrigir "NÃO", "VOCÊ" e "Ora yê yê ô" na grafia final.

## Trilha e som (PERFIL §6)
- **Só trilha própria.** YouTube Short de 61–90 s: nunca música comercial (Content ID bloqueia). Biblioteca de terceiros só com licença anotada. Opções: reaproveitar uma trilha já gerada dos episódios (custo zero; conferir no `mix.wav` se a trilha separada existe) ou gerar nova na ElevenLabs (créditos zerados até ~06/12; só com o "sim" do dono).
- Instrumental/ambiente, calma, **sem batida**, ≈ −25 dB sob a voz; nada de funk ou letra ao lado de orixá (ENG §3). Sem SFX, exceto o "swell" de 1 s aos ~20 s e, opcional, som de água em volume muito baixo.
- **Voz:** ElevenLabs "Thiago – Warm and inviting", `eleven_v3`, tags do `03-narracao.txt` (`[warmly] [mysteriously] [cheerfully]`). ~650 caracteres. Sem créditos até ~06/12; a alternativa VoiceStudio tem **licença de pesos não comercial** (PERFIL §4): evitar em vídeo monetizado.
- Pronúncia a conferir de ouvido: Oxum, candomblé, "Ora yê yê ô". Tags de emoção em inglês são lidas como direção, não faladas; **testar a primeira geração antes de gastar o resto** (a convenção `...` para pausa e as maiúsculas para ênfase não está confirmada no PERFIL §4; é teste, não regra).

## Exportação
MP4 1080x1920, mesma taxa de quadros dos 55 episódios (conferir `render_ep.py`; o curso aceita 30 ou 60 fps). Arquivo com o nome do título escolhido. Sem nenhum áudio de terceiros no mix.

## Anúncios intermediários
Não se aplica (Short não tem mid-roll).

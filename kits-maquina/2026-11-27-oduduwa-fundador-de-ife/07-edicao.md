# 07 — Edição | Oduduwa tem 4 histórias. Qual você conhecia?

Pipeline: o do PERFIL §11 (Pipeline Python anime80: `pipeline_anime80/gen_ep.py`, `render_ep.py`; movimento só de câmera, luz, partículas e cels, **sem vídeo de IA**), ou CapCut se o dono preferir montar à mão. Nada daqui foi renderizado. Formato: **16:9, 1920x1080** (o pipeline atual é 9:16 1080x1920; ver `08-checklist.md`, risco 3).

## Insumos que o dono precisa gerar (todos gastam crédito ou tempo; nada foi executado)
1. Voz: `03-narracao.txt` em **2 blocos** (< 5.000 caracteres cada, limite a conferir na ferramenta): bloco 1 = do início até antes de "Terceira versão." (≈ 4.000 caracteres); bloco 2 = de "Terceira versão." até o fim (≈ 4.400). ElevenLabs "Thiago – Warm and inviting", `eleven_v3`. Créditos renovam ~06/12 (PERFIL §4); VoiceStudio local é a alternativa (licença não comercial; o Vinicius está ciente).
2. Imagens: as 70 de `04-cenas.csv` (≈ 4 créditos por imagem no Tripo/GPT Image 2 = ≈ 280 créditos; saldo 8.342 em 26/11). Ligar a folha de modelo do Oduduwa (`C_oduduwa.png`) e a do Obatalá. Conferir em cada imagem: rosto e chorão, cores, adê, contas, mão, ferramenta (DEC80 §3).
3. **Medir a duração real do áudio** antes de montar (`03-narracao.txt` estima 10:16). Se sair fora de 8–30 min, voltar ao roteiro.
4. Libras: ver abaixo (o atual é só 9:16).

## Estrutura de ritmo (por minuto, tempos estimados; reajustar com o áudio real)
| Minuto | O que acontece | Marca |
|---|---|---|
| 0:00–0:19 | gancho frenético: troca de imagem a cada 5–7 s, poeira dourada, sino suave | impacto aos 5 s ("o mundo começou") |
| **0:19–0:36** | **quebra de padrão** visual e sonora: as quatro luzes e os sete pontos; corte seco de trilha por 1 s e volta | quebra aos 20–30 s |
| 0:38–1:51 | ritmo documental calmo, livros e luz de lamparina; legenda em destaque nos nomes (Johnson, Ellis) | combinado |
| 1:51 | cartela curta "PRIMEIRA VERSÃO" (≤ 2 s, sem vinheta) | marca de bloco |
| 3:07 | "Guarde esse nome: Obatalá" com close do rosto e um som único de sino | `[LOOP]` |
| 3:40 | "SEGUNDA VERSÃO" + mudança da paleta para estrada e colinas (mesma luz dourada) | reviravolta 1 |
| 4:11 | tela dividida em duas metades (descendo do céu / atravessando a estrada) | reviravolta 2 |
| 4:52 | "TERCEIRA VERSÃO" + os sete caminhos acendendo no ritmo da lista | `[LOOP]` |
| 5:19 | Ketu em destaque (coroa de luz maior), som de sino | pagamento do loop do hook |
| **6:16** | **CTA do meio** (14 s): livros numerados em luz; a fala não sai do tom do conto | CTA 1 |
| 7:12 | "QUARTA VERSÃO", névoa dourada, silhueta de luz (sem rosto, sem paramenta) | reviravolta 3 |
| 8:28 | "DE VOLTA AO COMEÇO": quatro raios e quatro portas iluminadas, ritmo mais lento | síntese |
| 9:06 | Obatalá volta (pagamento do loop de 3:07) | loop pago |
| 9:43–10:16 | pergunta na tela + fala; cartela final "A SAGA CONTINUA / A DISPUTA PELO COMANDO DE IFÉ / SIGA O CANAL" | CTA final |

## Regras de montagem
- 1 imagem a cada 4–16 s (média 8,8 s: mais rápido que a faixa de 10–15 s da SKILL, de propósito, para reter; juntar cenas vizinhas se o custo pesar). Sempre com movimento (zoom sutil, pan, partículas); nunca imagem parada; uma troca de imagem por frase em trechos de B-roll.
- Um efeito por cena; quadro-chave de escala (zoom 100→108%) ou combinação de movimentos; copiar e colar atributos entre cenas parecidas.
- Legenda na tela (karaokê de até 3 palavras, `scripts/legenda.py` do projeto; atenção: o PERFIL §5 registra CONFLITO entre "sem legenda" e "legenda/karaokê"; o `descricao.txt` do Ep. 5 promete legenda. **Confirmar com o dono**). Fonte que não quebre acento; nomes sagrados em dourado claro; dentro do quadro seguro.
- **Quadro seguro 16:9: NÃO CONFIRMADO.** O PERFIL só define o 9:16 (x 60–1020, y 250–1500). Proposta a validar: margem de 5% em cada lado, rostos no terço de cima, **canto inferior direito livre** para a janela de Libras (as imagens já saem com esse canto calmo).
- **Janela de Libras:** só existe a especificação 9:16 (252x336 px em (678,1164), placa preta a 38%). Para 16:9 NÃO CONFIRMADO: proposta, janela no canto inferior direito com a mesma proporção (3:4), mesma placa a 38%, atraso máximo ~4 s. VLibras (`libras_ep.sh`) precisa do texto do longo; **as glosas exigem revisão de pessoa fluente em Libras, de preferência surda, antes de postar** (PERFIL §7). Um vídeo de 10 min tem ≈ 6× o volume de glosas de um Short: tempo de revisão a combinar.
- Trilha: instrumental do canal (dùndún, shekere, marimba, kalimba; as já geradas em `episodios/ep01/audio/fonte/`) a ≈ −25 dB sob a voz; **sem música comercial** (Content ID, PERFIL §6); trilha própria ou licenciada. Efeitos sonoros suaves (sino, vento) só nas marcas da tabela.
- Apagar o áudio original de qualquer clipe de apoio. Vinheta ≤ 3 s ou nenhuma. Sem "oi pessoal" e sem agradecimento no início.
- Anúncios intermediários (só depois que o canal for monetizado e o vídeo passar de 8 min): cortes naturais entre versões (1:51, 3:40, 4:52, 7:12, 8:28), nunca no meio de frase, nunca em 0:00–0:38 nem nos 20 s finais, ≈ 1 a cada 2 min no máximo.
- Exportar MP4 1080p, 60 fps (curso) / 24 fps (nativo do pipeline anime80; usar o do pipeline se 60 fps encarecer o render). Nome do arquivo = título.
- Render: o PC "HOUSE" faz ≈ 6 min por episódio de Short; um longo de 10 min tende a levar bem mais (estimativa minha, não medida); só uma frente pesada por vez e fechar o Google Drive se faltar memória (PERFIL §11).

## Elementos visuais obrigatórios (PERFIL §8)
- Olodumarê só luz; Oduduwa e Obatalá sem arma (opaxorô em repouso); nada de Exu, nada de Iku neste vídeo.
- Cores, adê e contas = representação pública (P80 3.2); chorão fino e translúcido, olhos e boca legíveis.
- Quarta versão: só silhueta de luz, sem rosto e sem paramenta inventada.
- Nenhuma pessoa real (Johnson e Ellis não aparecem; só livros). Nenhum Santo católico, sem auréola.

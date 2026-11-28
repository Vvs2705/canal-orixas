# 07 — Edição (CapCut) | Meditação guiada: o espelho de ouro de Oxum

Base: `references/07`, `playbooks/video-oracao.md` passo 7, PERFIL §5 e §7. O pipeline anime80 em Python do PERFIL §11 é de **Short 9:16**; este longo (16:9) é montado no **CapCut**. Nada aqui gasta crédito: gerar voz e imagens só com o "sim" do dono (ver `08-checklist.md`).

## 1. Voz (antes de editar)
- Ferramenta do PERFIL: ElevenLabs, voz "Thiago – Warm and inviting" (`ELBrtmIkk40wCZ5YnlwM`), modelo `eleven_v3`. Tag usada: só `[warmly]` no início; as pausas estão em `[pausa Ns]` no texto.
- **Os marcadores `[pausa Ns]` não são tags nativas da ElevenLabs**: troque por `...` ou `<break time="Ns"/>` conforme o modelo aceitar (conferir na hora) ou insira silêncio no CapCut. Teste um parágrafo curto primeiro (custo pequeno, mas **só com o "sim" do dono**).
- Texto total com marcações: **5.402 caracteres**, acima do bloco de 5.000. **Dividir em 2 blocos**: bloco 1 = P1 a P14 (3.600 caracteres) · bloco 2 = P15 a P21 (1.802), com o corte logo **antes de "Chegamos à curva do rio."** Gerar os dois com a mesma voz e as mesmas configurações; no CapCut, fechar a emenda dentro da pausa de 8 s de P14 (a emenda some no silêncio).
- Ritmo mais lento que o dos Shorts (estabilidade alta, velocidade ~0,9–1,0, conferir). Crédito: plano Creator **sem crédito até ~06/12** (PERFIL §4). Alternativa local sem crédito: VoiceStudio (licença dos pesos é não comercial; o dono já está ciente, PERFIL §4).
- Pronúncia de "Oxum", "abebé" e "Ora yê yê ô" de ouvido antes de seguir.
- **Medir o áudio real** e reajustar as pausas para ficar entre 12 e 15 min.

## 2. Linha do tempo (tempos estimados, ajustar ao áudio real)
| Tempo | Bloco | Cenas do `04-cenas.csv` | Ritmo | Efeito |
|---|---|---|---|---|
| 0:00–0:36 | Gancho | 1–6 (6 s cada) | rápido para o formato (5–7 s por imagem) | **quebra de padrão aos 30 s**: clarão dourado + som de água curto entre as cenas 5 e 6 (o espelho aparece) |
| 0:36–1:48 | Propósito e aviso | 7–10 (18 s) | calmo | cartão de texto "Feito com IA · Inspirada em imagens associadas a Oxum" em 0:40, ~6 s |
| 1:48–2:57 | Posição e respiração | 11–14 | calmo | ondas de luz sincronizadas com "puxe o ar... solte" |
| 2:57–5:21 | O rio | 15–23 | calmo, 14–19 s | neblina leve entre cenas; camada de profundidade nas cenas de água |
| 5:21–5:40 | CTA do meio | 24 | calmo | ícone discreto de "Inscreva-se" (mesma paleta da marca), 4 s, sem som |
| 5:40–8:20 | A pedra | 25–34 | calmo | folhas animadas na camada de cima, brilho sutil |
| 8:20–10:26 | **O espelho de ouro** | 35–41 | calmo, o ponto alto | zoom in mais lento; **flare dourado** suave na entrada do espelho (35→36); sem exagero |
| 10:26–12:13 | Fortalecimento e fechamento | 42–47 | calmo, luz subindo | luz do amanhecer crescendo nas cenas 46–47 |
| 12:13–12:47 | Encerramento | 48–49 | calmo | pergunta dos comentários em texto na tela; cartão final de 6 s |

49 cenas, soma 767 s (12:47). Fora o gancho, cada cena fica entre 12 e 22 s (o curso admite até ~20 s depois do gancho; `references/06`). **Todas** com movimento (zoom ou pan do `04-cenas.csv`), nunca imagem parada.

## 3. Imagens e animação
- Gerar as 49 imagens em 16:9 (≥ 1920×1080) com os prompts do `04-cenas.csv`. As 8 cenas marcadas **`[CHAVE]`** (1, 6, 7, 23, 35, 36, 44, 48) são as únicas candidatas a animação por IA (Hailuo/VEO/Higgsfield: **gastam crédito, só com o "sim"**; o PERFIL diz que Higgsfield está sem crédito e "não reabrir sem pedido"; Google Flow só se o dono pedir). **As outras 41 usam keyframes de zoom e pan no CapCut**, de graça.
- A cena de Oxum (7, 44, 48) depende da **folha de modelo de Oxum**, que ainda é "CRIAR FOLHA" (PERFIL §9 / P80 4.13). Sem a folha, trocar essas 3 cenas por paisagem ou pelo abebé.
- **Variação real:** não repetir o mesmo cenário em cenas seguidas (cada descrição do CSV é diferente). Evitar o aspecto de "mesmo modelo com troca de imagem".

## 4. Legenda
- **Ligar legenda** (o playbook de oração: o público acompanha lendo). Há um **conflito aberto no PERFIL §5** (DEC80 diz "sem legenda" nos Shorts; descrição e ENG falam em legenda/karaokê): para este longo, usei legenda por frase, fonte que não quebre acento e cedilha, e peço a decisão do dono.
- Posição: terço inferior, **à esquerda da janela de Libras**, sem encostar nela.

## 5. Janela de Libras (PERFIL §5 e §7)
- O PERFIL só define a janela no **quadro vertical 9:16** (252×336 px em x 678–930 e y 1164–1500, placa preta a 38%). Para 16:9 **NÃO CONFIRMADO**: proposta proporcional no **canto inferior direito**, avatar VLibras (Ícaro, retinto, roupa branca, sem logo), com cerca de 18% da altura do quadro e placa preta a 38%; **o dono confirma**.
- Todos os prompts de cena já deixam o canto inferior direito calmo. Atraso máximo da Libras em relação à voz: ~4 s (PERFIL §7).
- **As glosas precisam ser revisadas por pessoa fluente em Libras, de preferência surda, antes de postar** (PERFIL §7). As frases de afirmação (P17 e P19) e o aviso de P2 são os trechos mais sensíveis para a glosa. Comando do PERFIL (Shorts): `ferramentas/libras/libras_ep.sh epNN`; para este longo, a rotina ainda não existe: **NÃO CONFIRMADO** como gerar a Libras de 12 min.

## 6. Trilha e SFX
- Trilha **instrumental, ambiente, calma, sem batida** da **Biblioteca de áudio do YouTube** (ou trilha própria do canal; **nunca música comercial**, PERFIL §6), em torno de **−25 dB** sob a voz, com a mesma música em quase todo o vídeo e uma leve subida no flare do espelho. Conferir a licença do arquivo escolhido e anotar nome e link em `08-checklist.md`.
- SFX discretos: som de água corrente (loop suave), pássaros ao fundo no amanhecer, 1 clarão suave no espelho. Nada de som alto, sino ou tambor (evita ser lido como ritual).
- Música da ElevenLabs só se o dono liberar (os créditos acabaram em 25/11).

## 7. Exportação
- 1080p, 60 fps, MP4 (`references/07`); renomear o arquivo com o título escolhido (`01-titulos.md`).
- Checagem de direitos antes de publicar (~20 min).
- Sem vinheta longa (intro ≤ 3 s ou nenhuma). Sem pessoa real, sem logotipo de terceiros.

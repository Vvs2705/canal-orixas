# 07 — Edição (CapCut; o pipeline anime80 do canal é de Short 9:16 e não serve a este 16:9)

Tudo abaixo é instrução para o dono. Nada foi gerado: voz, imagem e animação gastam crédito (Portão de Custo).

## Voz (ElevenLabs, PERFIL §4)
- Voz "Thiago – Warm and inviting" (id `ELBrtmIkk40wCZ5YnlwM`), modelo `eleven_v3`. Créditos do plano Creator esgotados em 25/11, **renovam ~06/12**: não gerar antes sem o "sim" do dono. Alternativa local sem custo: VoiceStudio (pesos de licença não comercial, o dono já sabe).
- O texto tem 9.222 caracteres. O limite por geração é de 5.000 (conferir o limite atual da ferramenta). **Cortar em três blocos, sempre no fim de um item:**
  - Bloco A: do gancho até o fim do Nº 6 (≈ 3.260 caracteres, 0:00–4:20).
  - Bloco B: Nº 5, CTA do meio, Nº 4 e Nº 3 (≈ 2.830 caracteres, 4:20–8:07).
  - Bloco C: Nº 2, Nº 1 e encerramento (≈ 3.130 caracteres, 8:07–12:17).
- As marcas `[warmly]`, `[cheerfully]` e `[mysteriously]` são as tags do v3 do PERFIL. Convenção de ÊNFASE em maiúsculas: **o PERFIL não define**, então o texto não usa; testar 1 trecho e registrar no PERFIL §4. Pausas: `...` e linha em branco.
- Pronúncia a conferir de ouvido antes da geração final (PERFIL §4): Olodumarê, Olorun, Ketu, ewê-fon, ijexá, inquices, ialorixás, Oxóssi, Gantois, Alaketo, Menininha, Iansã, Olojá, Iphan. "I B G E" está soletrado de propósito; "Iphan" lido como palavra. Se algum nome sair errado, usar o dicionário de pronúncia da ferramenta.
- **Medir a duração real do áudio** (decide o número de cenas) e transcrever com minutagem; se ficar fora de 10–12 min, voltar ao `02-roteiro.md` (ordem de corte indicada lá). Reajustar `duracao_s` do `04-cenas.csv` pela transcrição.

## Imagem
- 63 cenas em `04-cenas.csv` (9 com animação; as demais recebem zoom/pan na edição), duração média de 11,7 s, que respeita "1 imagem a cada 10–15 s". Gancho: duas cenas de 6 s e depois ~13 s.
- Ferramenta do PERFIL: Tripo Canvas / GPT Image 2, com a folha de referência do personagem ligada (só a cena 02 do bloco do Exu usa personagem, ver abaixo) e a imagem conferida (rosto, cores, mão, ferramenta). Custo do PERFIL: 4 créditos por imagem; 63 imagens ≈ 252 créditos (saldo de 8.342 em 26/11); animar as 9 cenas-chave em Google Flow PRO só se o dono pedir (créditos renovam 18/12). **Não executei nada.**
- Todo prompt do CSV é o prompt-base do PERFIL + cena em português + complemento 16:9. O playbook sugere prompt em inglês; mantive o português para colar o prompt-base do PERFIL sem alterar. Se a ferramenta render pior em português, traduzir só a parte da cena.
- **Exu (cena 52 do CSV, bloco "Exu"):** vermelho `#B3121B` + preto `#141414`, ogó, sorriso enviesado, **sem chifre, rabo, tridente, fogo, pele vermelha, cartola ou capa** (PERFIL §8). Conferir a imagem antes de usar; se qualquer elemento parecer "diabo", refazer ou trocar por uma cena sem personagem (a cena 53, cartas de luz, já serve).
- **Nenhuma cena traz santo católico**; "Iansã não é Santa Bárbara" é ilustrado só com luz, vento e raio em dourado e coral.
- Quadro seguro: assunto principal no centro/centro-esquerda; canto inferior direito livre para a janela de Libras.

## Ritmo e retenção (`references/07`)
- Gancho frenético só nos primeiros 30 s; depois ritmo documental (público de TV, não só de celular).
- **Quebra de padrão em 0:22–0:30** (marca do roteiro): a encruzilhada de luz (cena 3) entra em 0:12; em 0:22 troca a trilha por uma mais densa e, em 0:26, o corte para as lanternas se acendendo (cena 4) vem com um som de sino suave. Ajustar os segundos com a minutagem do áudio real.
- Troca de imagem por frase ou assunto; um efeito por cena (zoom suave por quadro-chave de escala, ou Animação → Combinação com copiar/colar atributos); sem vinheta; abertura ≤ 3 s sem logo longa.
- Marcar a cada item uma **cartela de número** (1 a 2 s, sem texto falado por cima): "8", "7"... em Titan One dourado com contorno `#1E0E28` (texto na edição, nunca na imagem da IA). A voz já diz "Número oito"; a cartela reforça e vira capítulo visual.
- CTA do meio em 5:16–5:32: cena da lanterna sendo acesa (cenas 28 e 29); sem pedir curtida em cima da fala.

## Legenda e Libras (PERFIL §5 e §7)
- **Legenda: decisão do dono** (conflito no PERFIL). Se ligada: legenda automática, fonte que não quebre acento, dentro do quadro seguro e fora da janela de Libras.
- **Libras em todos os vídeos:** VLibras (Governo Federal), avatar Ícaro retinto, roupa branca, sem logo, atraso máximo de ~4 s em relação à narração (`ferramentas/libras/libras_ep.sh` no projeto; hoje o script é por episódio de Short, então para este longo o dono precisa dizer como gerar). A janela do Short (252x336 px em 1080x1920, placa preta a 38%) não se aplica a 16:9: **proposta, a confirmar com o dono:** canto inferior direito, mesma proporção 3:4, placa preta a 38%, sem cobrir rosto nem objeto-chave. As glosas precisam de revisão de pessoa fluente em Libras, de preferência surda, **antes de postar** (PERFIL §7); glosas padrão do canal: Olodumarê/Olorum = SUPREMO, orixá = ORIXÁ, Iansã = MÃE 9, Santa Bárbara = soletrar, ialorixá = soletrar I-A-L-O-R-I-X-Á ou "MÃE DE SANTO" (a revisar).

## Trilha e SFX
- Instrumental/ambiente, ≈ −25 dB sob a voz, **só trilha própria (a que o canal já gera na ElevenLabs), biblioteca de áudio do YouTube ou licenciada**. Nada de música comercial (PERFIL §6: Content ID). Sem funk com letra explícita ao lado de orixás (PERFIL §8). Trilha sem voz cantada, para não competir com a narração e com a Libras.
- SFX: sino suave nas cartelas de número e na quebra de 0:22–0:30; silêncio de 0,5 s antes do "Número um". Apagar o áudio original de qualquer clipe de apoio.

## Anúncios intermediários (só acima de 8 min; este tem 10–12)
Cortes naturais, nunca no meio de frase, no início ou no fim: **1:55, 4:20, 6:48 e 9:53** (trocas de item, tempos estimados; reconferir no áudio real). Automático + manual; no máximo ~1 a cada 2 min.

## Exportação
MP4, 1080p, 60 fps, 16:9; arquivo renomeado com o título (ver `06-seo.md`). Verificar direitos (~20 min) e agendar ≥ 30 min depois do upload.

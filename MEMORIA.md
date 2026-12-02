# MEMÓRIA DO PROJETO — Canal Dark Orixás

Arquivo de memória do projeto: tudo o que foi decidido e feito até agora, em ordem, para qualquer pessoa ou Claude retomar sem perguntar de novo.
Atualizado em 26/11/2026, 00:50 (Brasília). Detalhe técnico completo: `docs/CANAL.md` (seção "STATUS: CONTINUAR DAQUI"), `docs/PERSONAGENS_ANIME80.md`, `docs/DECUPAGEM_ANIME80.md`.
Lista de episódios com situação de cada um: `VIDEOS FINAIS/LISTA_EPISODIOS.md`.

---

## 1. O que é o canal

- Shorts verticais 9:16 (TikTok, YouTube Shorts, Reels), 61–90 s, contando a mitologia iorubá: a criação do mundo, os orixás e os itãs.
- Só narração (voz "Thiago – Warm and inviting" da ElevenLabs, modelo eleven_v3, tom de conto de fadas). Sem diálogo entre personagens.
- Sem rito, oferenda, dança ritual ou fundamento. Toda afirmação com fonte (Johnson, Ellis, tradição oral, fontes abertas); versões diferentes são ditas como "numa das versões".
- Cada roteiro e descrição leva a linha "Nação" (Ketu, Jeje, Angola, Ijexá).
- Libras em todos os vídeos (VLibras do Governo Federal, avatar Ícaro personalizado retinto, de roupa branca, sem logo). Crédito "Libras: VLibras (Governo Federal)" e aviso "feito com IA" na descrição.
- "Dark" no nome quer dizer só **canal sem rosto** (nenhuma pessoa real aparece). O visual NÃO pode ser sombrio: religiões de matriz africana já são associadas ao mal sem motivo.

## 2. Séries

| Série | O que é | Episódios |
|---|---|---|
| **A Criação** | saga contínua em Partes numeradas (Parte 1 a 26) | Ep. pares + Ep. 1 |
| **Origens** | um orixá por vídeo, como surgiu | Ep. ímpares (3 a 51) |
| **Nações** | a mesma história contada por outra nação (Jeje, Angola) | Ep. 52 a 55 |
| **Dúvidas** | curiosidades e dúvidas de quem não conhece a religião (criada em 26/11) | Dúvida Nº 1 a 20 |

Postagem alternada: uma Parte da saga, depois uma Origem. O número `epNN` é a ordem de postagem. Pauta completa com títulos: `docs/CANAL.md`, seção "Séries".

## 3. Regras do Vinicius (valem sempre)

- Qualidade acima de custo; pode gastar créditos do Tripo quando precisar. Prefere gastar a ter retrabalho.
- Seguir sempre a opção mais recomendada sem esperar resposta. Se a dúvida tiver resposta em referência pública (internet ou livro), aplicar, anotar a fonte e avisar depois, sem cartão de pergunta (25/11).
- Produção contínua, sem paradas: fechar um lote e seguir para o próximo sem pedir confirmação.
- No PC, **só uma frente pesada por vez** (render, Libras, imagens). Pode fechar programas para liberar memória. PC principal: DESKTOP "HOUSE" (RTX 3050 6 GB, 7,7 GB RAM). Não usar o laptop.
- Só a última versão de cada arquivo na pasta (sobrescrever, sem `_v2`). Pastas por tipo e por série.
- Não mandar vídeos no chat: salvar na pasta do projeto.
- Arquivar threads que terminaram.
- **Cores, roupas, adê e ferramentas de cada orixá = os da representação pública real**, nunca ajustados à paleta do canal (o público acredita no que vê). Fonte anotada em `docs/PERSONAGENS_ANIME80.md`.
- **Nomes e grafia corretos** em títulos, capas, cartelas e roteiros. É **Oduduwa** (não "Odudua"). A pronúncia da narração já estava certa; foi só correção de escrita (26/11).
- Olokun é mulher ("a senhora do fundo do mar").
- Omolu bebê e criança com rosto visível; só o adulto usa o filá de palha cobrindo o rosto.
- Obá: vermelho-tijolo #B5352A + ocre #D9A441 (escolha do Vinicius).
- Exu sem chifre nem tridente. Armas só em repouso; fogo e raio como luz dourada; sem violência gráfica; Iku (a Morte) sem caveira.
- Trabalho de texto (roteiros, fichas) pode ir para subagentes com modelo Sonnet.

## 4. Linha do tempo (o que foi feito)

**05/11/2026**
- Pasta do projeto, decisões e fichas dos personagens. Imagem conceitual do Obatalá escolhida. Primeiro modelo 3D do Obatalá no Tripo com rig.

**06/11**
- Ep. 1 "A criação do mundo" pronto em 3D (Blender), 85,9 s, com Libras. Voz Thiago escolhida (a "Nassif" foi descartada).
- Roteiros dos Ep. 2 a 51 escritos (agente roteirista-mitologia via ORQUESTRADOR) e Ep. 52 a 55 (Nações).
- Vozes e trilhas de todos os 55 episódios geradas na ElevenLabs (~125 mil créditos). Cada ep tem `audio/final/` com mix.wav, tempos.json, palavras.json.
- 42 animações do Mixamo baixadas; elenco criado no Tripo.
- Avaliados e descartados: Higgsfield (não compensa), alternativas grátis à ElevenLabs (Vinicius renovou a ElevenLabs).

**07/11**
- Glosas de Libras (rascunho) dos Ep. 2 a 55. Ep. 1 a 10 renderizados com Libras.

**08/11**
- Vídeos e capas separados por série (`A Criação` e `Origens`).
- Fichas de referência visual pública de cada personagem (`docs/REFERENCIAS_VISUAIS.md`).
- Roupas refeitas no Tripo (pele atravessando, segunda mão). Fila parada a pedido do Vinicius em 09/11.
- 1ª avaliação da Lemo-Opuscar (vídeo em código).

**11/11 – 12/11**
- Padrão de decupagem plano a plano ("equipe de filme"): `docs/DECUPAGEM.md`. Ep. 4 refeito pela decupagem.
- BlenderMCP + 94 skills instalados no PC. Tripo Canvas testado no Obatalá: pior que o fluxo atual, não adotado.

**20/11**
- Vinicius achou os vídeos do Blender ruins. Ep. 1 refeito no Google Flow (conta PRO no Chrome do desktop; créditos renovam 18/12).

**25/11 — virada para o estilo anime anos 80**
- Releitura da Lemo-Opuscar 2.0 com 10 estilos; Vinicius escolheu **anime anos 80** (cel-anime-80s).
- Movimento por deformação em código reprovado ("ficou uma bosta"). Ficou a 1ª versão do piloto: cels + animação de câmera, luz e pós em Python.
- **Piloto do Ep. 1 em anime80 aprovado.** Decisão: refazer TODOS os episódios em anime80 e apagar todos os vídeos do Blender (feito, sem backup). Libras 30% menor: 252×336 em (678,1164), placa preta 38%.
- Ep. 1 a 5 montados em anime80 (estão em `videos/`).
- Créditos da ElevenLabs acabaram (renovam ~06/12). Imagens passaram a ser geradas no **Tripo** (GPT Image 2, promoção Black Friday, 0 crédito até agora), pelo Chrome do PC, numa sessão de Controle Remoto.
- Redesenho pelas referências públicas: **Obatalá todo de branco com adê branco com chorão; Oduduwa de branco.** Folhas novas `C_obatala.png` e `C_oduduwa.png` aprovadas. Ep. 1 a 5 viram provisórios e serão refeitos.
- Decupagens anime80 dos 55 episódios prontas (`episodios/epNN/texto/decupagem_anime80.md`, cópia em `docs/decupagens/`). Fichas até 4.38 em `docs/PERSONAGENS_ANIME80.md`.
- Fila de imagens montada: `docs/fila_imagens.json` (420 cenas + 43 folhas de personagem). 43 folhas prontas.
- Libras: regra de atraso máximo de ~4 s em relação à narração. Ambiente refeito em `ferramentas/libras/vlibras/`.
- VoiceStudio (TTS local) instalado em `MEUS PROJETOS\_ferramentas\voicestudio\` para qualquer projeto (licença não comercial dos pesos; Vinicius ciente).
- Limpeza grande no PC (personagens 3D, planos e scripts do Blender, capas antigas, Flow, Kaggle).

**26/11 (madrugada)**
- "Oduduwa" corrigido em 63 arquivos de texto. Regravação de voz cancelada (pronúncia já certa).
- Série **Dúvidas** criada: roteiros Nº 1 a 15 prontos, 16 a 20 em andamento.
- Libras pronta (libras_252.webm) para Ep. 1–13, 16–45 e 49–55; remontagem com a regra dos 4 s em andamento. Ep. 14, 15, 46, 47 e 48 sem Libras (fim da fila).
- Imagens anime80 prontas dos Ep. 6 a 17 (137 de 420), fila seguindo sozinha no Tripo.
- Pasta `VIDEOS FINAIS` criada com os vídeos prontos numerados e nomeados por série (este arquivo e a lista de episódios também).

**26/11 (manhã)**
- Imagens anime80 dos Ep. 1 a 5 refeitas no Tripo (fila `docs/fila_ep01_05.json`, 39 itens): 36 feitas, 3 em `revisar` (B5_tensao, B4_oduduwa_fala, B3_ade: personagem invade o canto da Libras). Cels `C_obatala_andando` e `C_oduduwa_corrente` com versão `_alpha.png`.
- Refeitos da fila principal: 249 (Oxóssi com arco em repouso) e 214 (exatamente 5 silhuetas).
- GPT Image 2 passou a custar 4 créditos por imagem: 60 gerações = 240 créditos (saldo 8.582 → 8.342).

## 5. Situação agora (27/11, 09:50)

- **Vídeos prontos:** 55 de 55 em anime anos 80, em `VIDEOS FINAIS/<série>/` (Ep. 6 a 55 em 26/11; Ep. 1 a 5 refeitos com as imagens novas em 27/11, provisórios antigos na Lixeira do Windows). Ep. 1 a 5 montados por `pipeline_anime80/gen_ep01_05.py` (não têm decupagem anime80).
- **Postados nas redes:** nenhum.
- **Capas prontas:** 55 de 55 em `VIDEOS FINAIS/<série>/capas/` (9:16 1080×1920 e miniatura YouTube 1280×720), feitas por `pipeline_anime80/gen_capas.py` (Pillow, sem créditos; o plano de cada capa fica no dicionário ESCOLHA).
- **Falta antes de postar:** revisão das glosas de Libras por pessoa surda/fluente; marcar "feito com IA"; conferir as imagens 308, 342, 359, 382, 401 e 412 da fila (opcional). O braço do Oduduwa no canto da Libras (Ep. 5, plano do adê) foi aceito como está em 27/11.
- **Libras** (thread "Completar voz e Libras dos episódios"): remontando 06–09, 11–13, 16–33, 35, 36 com a regra dos 4 s; depois 14, 15, 46–48.
- **Engajamento, hashtags e músicas em alta**: thread "Aumentar engajamento nas redes sociais".
- **Antes de postar qualquer episódio:** revisão das glosas de Libras por pessoa surda/fluente; conferir as páginas de Johnson/Ellis citadas; marcar "feito com IA".
- Cores ainda sem fonte pública (confirmar com terreiro): Kaiala, Tempo, Ajalá, marrom do Aganju.

## 6. Pipeline anime80 (como um episódio é feito)

1. Roteiro: `episodios/epNN/texto/roteiro.md` + `descricao.txt`.
2. Voz e trilha: `episodios/epNN/audio/final/` (mix.wav, tempos.json, palavras.json) — já existem para os 55.
3. Decupagem: `episodios/epNN/texto/decupagem_anime80.md` (planos, imagem nova ou reuso, câmera, Libras).
4. Imagens: Tripo (GPT Image 2), sempre com a folha de referência do personagem, conferindo cada imagem. Fila em `docs/fila_imagens.json` / `docs/TAREFA_FILA_IMAGENS.md`. Arte em `episodios/epNN/anime80/arte/`.
5. Libras: `ferramentas/libras/libras_ep.sh epNN` → `episodios/epNN/libras/libras.mov` e `libras_252.webm`.
6. Montagem no PC: em `pipeline_anime80/`, `python gen_ep.py NN` gera `epNN.py` a partir da decupagem (lê `docs/fila_imagens.json`); `python render_ep.py NN --still` gera um still por plano em `_render_tmp/epNN` para conferir (imagem certa, nada no canto da Libras x 678–930 / y 1164–1500, título legível, cabeça inteira; ajuste no `pan(...)` do epNN.py); `python render_ep.py NN` renderiza (PROCS=3 cabe em 8 GB de RAM; ~6 min por episódio) e grava direto em `VIDEOS FINAIS/<série>/Ep NN - ... .mp4`, substituindo a versão anterior.
7. Depois do render: atualizar `VIDEOS FINAIS/LISTA_EPISODIOS.md` e apagar `seg*.mp4`/`final.mp4` de `_render_tmp/epNN`. Se o PC ficar sem memória, o culpado costuma ser o Google Drive (GoogleDriveFS.exe chegou a 15 GB): sair dele pelo ícone e reabrir.

## 7. Onde fica cada coisa

| O quê | Onde |
|---|---|
| Pasta no PC | `C:\Users\VINICIUS\Videos\MEUS PROJETOS\Canal dark Orixas` |
| Cópia na nuvem (arquivos do projeto) | `canal-orixas/` |
| Decisões e status técnico | `docs/CANAL.md` |
| Fichas visuais anime80 | `docs/PERSONAGENS_ANIME80.md` |
| Referências públicas por orixá | `docs/REFERENCIAS_VISUAIS.md` |
| Vídeos de trabalho (produção grava aqui) | `videos/A Criação/`, `videos/Origens/` |
| **Vídeos finais para postar** | `VIDEOS FINAIS/<série>/` |
| Lista de episódios e situação | `VIDEOS FINAIS/LISTA_EPISODIOS.md` |
| Ferramentas de áudio e Libras | `ferramentas/audio/`, `ferramentas/libras/` |
| VoiceStudio (todos os projetos) | `MEUS PROJETOS\_ferramentas\voicestudio\` |

## 8. Contas e créditos

- ElevenLabs: plano Creator, créditos esgotados em 25/11 (renovam ~06/12). Não usar para imagens.
- Tripo: imagens GPT Image 2 a 4 créditos cada (desde 26/11; antes grátis na Black Friday); saldo 8.342 em 26/11.
- Google Flow: conta PRO no Chrome do desktop; créditos renovam 18/12; usar só se o Vinicius pedir.
- Higgsfield: sem créditos; não reabrir sem pedido.

## 9. Regra de memória (26/11)

Toda thread, ao terminar por completo, atualiza a memória do projeto e este MEMORIA.md com o que foi feito, onde estão os arquivos e o que falta.

## Marca do canal (27/11)

- **Nome: "Contos Ancestrais"** (escolha do Vinicius, 27/11). Amplo de propósito: o canal vai ter conteúdo de **candomblé e umbanda**, então o nome não cita "orixás" ("Saga dos Orixás" foi descartado). Slogan: "Histórias do candomblé e da umbanda". @ sugerido: `@contosancestrais` (conferir ao criar).
- **Logo 800x800**, **capa do YouTube 2560x1440** e **textos de bio** (YouTube, TikTok, Instagram) prontos em `MARCA DO CANAL\` (ver MARCA.md). Feitos com a arte aprovada e Pillow, sem créditos; `gen_marca.py` refaz os dois.
- Falta: criar/renomear o canal e o @ nas redes, subir logo, capa e bio. Quando houver arte de guias da umbanda, dá para pô-los no banner.
- Onde parou (02/12): marca entregue e thread encerrada; legenda e hashtags da 1ª postagem no TikTok (Ep. 1) passadas ao Vinicius em 27/11. Resumo também no repositório `vstack-agentes`, `_memoria/canal-orixas.md` (PR #35).

## Fila de publicação (27/11)

- Canal no YouTube criado em 27/11 na conta vinisouz2705: **Contos Ancestrais**, @ **@contos.ancestrais** (o @contosancestrais já tinha dono). Logo já subido.
- Agenda: `VIDEOS FINAIS/agenda_youtube.json` (título, descrição, tags, data, hora, status e link de cada um). 3 por dia (8h, 13h, 19h, horário de Brasília), de 29/11 a 16/12; 28/11 tem Ep. 1 às 12h e Ep. 2 às 19h. Fila e kits das outras redes: `C:\Users\VINICIUS\projetos\maquina-canais-dark\producao\orixas\publicacao\` (fila.csv, RESUMO.md, ep01-04.md), com as mesmas datas.
- Os 55 episódios entram, sem revisar a Libras (decisão do Vinicius em 27/11: ajusta só se alguém comentar).
- **Nada cita IA** (decisão do Vinicius, que assume o risco): a linha "Conteúdo feito com IA" saiu dos 55 `descricao.txt`, e no YouTube "Conteúdo alterado ou sintético" fica "Não". Os "a conferir" das fontes também saíram das descrições.
- Reels: o Vinicius posta à mão, para usar as músicas em alta.
- TikTok (@contos.ancestrais), situação em 01/12 12h45: Ep. 1 a 3 postados à mão; Ep. 4 no ar desde 01/12 8h (capa trocada para um quadro do vídeo). Os agendados sem capa foram apagados (com o ok do Vinicius) e Ep. 5 a 35 foram reagendados com a capa 9:16 de `VIDEOS FINAIS/<série>/capas` (01/12 13h até 11/12 13h, 3 por dia às 8h, 13h e 19h). Cada um leva "Desfile Bélico" (TOKIODK & Pietro Zucaratto) a -40 dB (1%) com o som original a 100%, legenda de `kits-maquina/publicacao/TIKTOK_REELS_55.md` e "Conteúdo gerado por IA" desligado. Grade e status: `VIDEOS FINAIS/agenda_tiktok.csv`.
- Falta no TikTok: Ep. 36 a 55 (11/12 19h até 18/12 8h). O TikTok só aceita 30 agendados de cada vez, e cada vídeo publicado abre uma vaga (3 por dia). Post agendado não aceita troca de capa, então a capa vai antes de agendar. Como subir pelo Chrome (envio em pedaços de 9,5 MB, capa e música pela aba Recente): ver a memória `tiktok-contos-ancestrais`. Próximo passo (tarefa encerrada em 02/12): a cada 1 ou 2 dias, conferir quantos agendados há em tiktokstudio/content e agendar os próximos da grade com capa até o Ep. 55 (rascunho do Ep. 54 com capa pode existir em Rascunhos).
- Situação em 01/12, 01h30: Ep. 1 a 20 agendados no YouTube na ordem certa (Ep. 1 a 8 já no ar), sem capa; limite de 10 envios por dia bateu no Ep. 21. Faltam os Ep. 21 a 55 e as capas dos 55. O canal precisa de verificação por telefone (youtube.com/verify), que libera as capas e tira o limite de 10 envios por dia.
- Próximo passo no YouTube (tarefa encerrada em 02/12): subir os Ep. 21 a 55 em lotes de 10 por dia (limite do canal sem verificação), na ordem da `agenda_youtube.json` e só os de status `pendente`. O Ep. 21 vai ao ar em 05/12 às 8h, então o lote 21–30 precisa subir até 04/12. Antes de subir, olhar a aba Rascunhos do Studio: o envio do Ep. 21 bateu no limite e pode ter deixado um rascunho; se houver, completar esse em vez de subir de novo. Depois que o Vinicius verificar o telefone (youtube.com/verify), subir o resto de uma vez e pôr as capas 9:16 nos 55 (`VIDEOS FINAIS/<série>/capas/`). Em cada envio: título e descrição da agenda, tags, "Não é conteúdo para crianças", "Conteúdo alterado" = Não, data pelo calendário e hora pela lista.
- Como subir: no Chrome do PC, o Claude serve `VIDEOS FINAIS` em 127.0.0.1:8765 (script `ferramentas/publicacao/serve_vf.py`; a agenda sai de `ferramentas/publicacao/plano_yt.py`) e preenche o envio do YouTube Studio por JavaScript, porque a ferramenta de envio de arquivo do Chrome só aceita até 10 MB.
- Skills de YouTube (`yt-*`) estão na biblioteca `Agentes\skills\`, não instaladas como comando; o prompt para o orquestrador instalá-las como plugin da conta foi passado ao Vinicius.

## Repositório no GitHub (thread encerrada em 02/12)

- Repositório privado **`Vvs2705/canal-orixas`**, galho **`acervo`** (os ganchos do dono barram push na `main`). A pasta do projeto no PC virou o próprio repositório (`git init` em 28/11), no modelo do `ps-automovel`: o código e os textos vão para o git, os vídeos ficam fora.
- `.gitignore`: `*.mp4`, `*.mov`, `*.parcial`, `node_modules/`, `__pycache__/`, `.ruff_cache/`, `_render_tmp/`.
- **Já no remoto (1º lote, commit 3158af4):** docs, pesquisa, pipeline_anime80, ferramentas, MARCA DO CANAL, capas, LISTA_EPISODIOS, agenda e `kits-maquina/` (cópia de `projetos\maquina-canais-dark\producao\orixas`, que tinha 3 commits sem subir no galho `feat/canal-dark`), mais este MEMORIA.md e as agendas atualizadas (2º lote).
- **Falta subir:** `episodios/` (~3,5 GB sem os `libras.mov`: roteiros, decupagens, áudio `mix.wav`/`voz.wav`, trilhas, falas, `libras_252.webm`, arte anime80). Mandar em lotes de até ~900 MB (uns 12 episódios por commit), cada push em comando direto: `git -C "<pasta>" push origin acervo`.
- **Fica fora do git:** `VIDEOS FINAIS/*.mp4` (ficam no PC até postar), os 55 `episodios/epNN/libras/libras.mov` (27,7 GB, mestre ProRes; o render usa o `libras_252.webm`), `episodios/ep31/libras/libras.mov.parcial` (474 MB, download incompleto) e `videos/` (Ep. 1 a 5 provisórios antigos, 0,77 GB, substituídos pelos de VIDEOS FINAIS).
- **Depois de subir `episodios/`, para liberar o HD (precisa do OK do Vinicius, item por item):** conferir no servidor (`gh api repos/Vvs2705/canal-orixas/git/trees/acervo?recursive=1`) e apagar do PC tudo menos `VIDEOS FINAIS/` e este MEMORIA.md, inclusive a pasta `.git` (~4 GB); apagar os `libras.mov`, o `.parcial` e `videos/`. Ganho estimado: ~37 GB. Os vídeos de `VIDEOS FINAIS` saem à medida que forem postados no YouTube e no TikTok.
- Restaurar: `git clone -b acervo https://github.com/Vvs2705/canal-orixas.git`.

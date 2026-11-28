# Guia de engajamento: chamadas para ação, hashtags e músicas

Atualizado em 26/11/2026. Vale para TikTok, YouTube Shorts e Instagram Reels.

## 1. Chamadas para ação (CTA)

O algoritmo mede comentário, compartilhamento, salvamento e tempo assistido. A pergunta certa no momento certo faz a pessoa comentar; o comentário puxa outros comentários.

### Regras do canal

- **Uma pergunta por vídeo**, curta, que qualquer pessoa consegue responder em uma palavra ou um lado ("Time Ogum ou time Xangô?").
- **Respeito acima de polêmica.** É religião viva e alvo de intolerância. A discussão é sobre a história, nunca sobre se a fé de alguém é "certa". Em vez de "isso é mentira?", use "na sua casa contam igual?" ou "qual versão você conhecia?". O canal já diz que "há outras versões do mito"; transformar isso em pergunta gera comentário sem briga.
- **"Será que é verdade?"** funciona muito bem na série **Dúvidas** (quebra de mito: "Exu é o diabo? Será que é verdade?"). Na saga e em Origens, troque por "você conhecia essa versão?".
- **Saudação do orixá** puxa comentário de quem é da religião: Kaô (Xangô), Eparrei (Oyá), Odoyá (Iemanjá), Ora yê yê ô (Oxum), Okê arô (Oxóssi). Quem é de axé responde a saudação nos comentários.

### Onde colocar no vídeo (falas)

| Momento | O quê | Exemplo |
|---|---|---|
| 0 a 2 s (gancho) | Pergunta ou frase que prende antes de contar | "Você sabia que o mundo nasceu de uma concha de terra?" |
| Meio do vídeo (≈ 40 s) | Microchamada, sem parar a história | "Fica até o fim, porque o final ninguém espera." |
| Antes da cartela | A pergunta do episódio, falada e escrita na tela | "E você, conhecia essa história? Comenta aqui." |
| Cartela final | Próximo episódio + seguir | "NA PARTE 3 / A DISPUTA... / SIGA O CANAL" (já existe) |

Modelos prontos para a fala final (escolha um por episódio):
- Saga A Criação: "E aí, quem tem razão? Comenta o seu lado. A próxima parte já está chegando."
- Origens: "Você conhecia essa história? Comenta qual orixá você quer ver na próxima Origem."
- Dúvidas: "Será que é verdade? Agora você já sabe. Manda a sua dúvida nos comentários: ela pode virar o próximo vídeo."
- Compartilhamento: "Manda para aquela pessoa que sempre pergunta sobre os orixás."
- Salvamento (bom para a saga): "Salva para assistir a saga inteira em ordem."

### Como aplicar nos roteiros

- **Episódios que ainda não foram gravados (Ep. 6 em diante e toda a série Dúvidas):** o roteirista acrescenta uma última fala, logo antes da cartela, com a pergunta do episódio (está em `💬` na descrição de cada um). São cerca de 12 palavras, 4 s de voz; cabe nos 61 a 90 s. A legenda karaokê mostra a pergunta na tela.
- **Ep. 1 a 5 (já prontos em anime80):** não precisa regravar. Coloque a pergunta como texto na tela nos últimos 4 s, antes da cartela, e repita no comentário fixado. Se quiser a voz, grave só a frase final com a mesma voz (Thiago, eleven_v3) e cole antes da cartela.
- **Comentário fixado:** em toda postagem, o próprio canal comenta a pergunta do episódio e fixa o comentário. Responda os primeiros comentários na primeira hora; isso conta muito.
- **Responder com vídeo:** no TikTok, responda as melhores dúvidas com um vídeo (recurso "responder com vídeo"). É pauta pronta para a série Dúvidas.

### O que já foi aplicado (26/11)

As descrições de **Ep. 1 a 55** e **Dúvidas 1 a 15** ganharam, logo depois da sinopse, um bloco de três linhas:

```
💬 <pergunta do episódio>
❤️ Curte se você não conhecia essa história e salva para ver a saga inteira.
👉 Segue o canal: a próxima parte da saga já está chegando.
```

O texto da 2ª e 3ª linha muda por série (saga, Origens, Dúvidas). O script `docs/engajamento/aplicar_cta.py` faz isso e pode rodar de novo sem duplicar (pula arquivo que já tem 💬). Para Dúvidas 16 a 20 ou episódios novos, acrescente a pergunta no dicionário `Q` do script e rode de novo.

## 2. Hashtags

### O que a pesquisa mostrou

- **Instagram limita a 5 hashtags por post e Reel** desde dezembro de 2025 ([Social Media Today](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/), [Tecnoblog](https://tecnoblog.net/noticias/instagram-limita-numero-de-hashtags-em-posts/)). O Metricool também recomenda de 3 a 5 no TikTok ([Metricool](https://metricool.com/pt/melhores-hashtags-tiktok/)). Por isso as descrições passaram de 7 para **5 hashtags**, e o mesmo texto serve para as três redes.
- Hashtags do tema no Instagram (contagem de posts, [IQ Hashtags](https://iqhashtags.com/hashtags/hashtag/candomblé), nov/2026): #candomblé 5,7 mi; #umbanda 5,7 mi; #axe 3,7 mi; #axé 2,2 mi; #exu 2,1 mi; #pombagira 1,6 mi; #oxum 1,5 mi; #umbandasagrada 1,5 mi; #orixás 1,0 mi. O TikTok não publica contagem aberta por hashtag.
- Gerais mais usadas em 2026 ([Buffer](https://buffer.com/pt/resources/hashtags-tiktok), [Metricool](https://metricool.com/pt/melhores-hashtags-tiktok/)): #fyp, #foryou, #foryoupage, #viral, #trending, #tiktok, #explore. Elas não fazem o vídeo viralizar sozinhas; ajudam pouco e só uma basta.

### Fórmula adotada (5 hashtags)

- **Saga, Origens e Nações:** `#orixás #candomblé #mitologiaafricana #<orixá do episódio> #fyp`
- **Dúvidas:** `#candomblé #umbanda #<tema> #curiosidades #fyp`
- **No YouTube Shorts:** troque `#fyp` por `#shorts` (o YouTube mostra as 3 primeiras acima do título).
- Hashtag de nicho (orixá do episódio) é a que traz o público certo: quem segue #oxum vê o vídeo de Oxum.
- Evite #pombagira e #exu em vídeos que não falam deles: o público cobra e denuncia.

## 3. Músicas em alta (fundo)

### Mais usadas agora (24 e 25/11/2026)

Brasil, [Tokchart músicas](https://tokchart.com/pt-br/musicas-do-tiktok) e [áudios](https://tokchart.com/pt-br/audios-do-tiktok):

| # | Música | Artista | Gênero | Vídeos/dia | Serve para o canal? |
|---|---|---|---|---|---|
| 1 | Resenha dos Amigos 2.0 | Arapuca Hits | Forró | +31,7 mil | Não combina com o clima (festa) |
| 2 | DESFILE BÉLICO | TOKIODK, Pietro Zucaratto | Rap | +25,6 mil | Sim, trecho instrumental; letra a conferir |
| 3 | Ai Bebê | Zé Felipe, Felipe Amorim | Forró | +44,7 mil | Não combina |
| 4 | **Flower In A Hurricane** (trilha de GTA VI) | Tame Impala, SZA, Justice | Eletrônica | +44,2 mil | **Sim, a melhor opção**: atmosférica, em alta no mundo e no Brasil |
| 5 | **MOOO!** | Doja Cat | R&B | +38,1 mil | Só o trecho instrumental, volume baixo |
| 6 | **G.T.A. – Grand Trance Audio** | Tahara (BR) | Trance | +20,9 mil | **Sim**: instrumental, artista brasileiro, em alta no mundo |
| 7 | Nada Pra Fazer (Casa das P*) | MC GP e outros | Funk | +22,6 mil | **Não**: letra explícita |
| 8 | Rechazame | Prince Royce | Salsa | +46,5 mil | Não combina |
| 9 | AQUECIMENTO DAS INDIAS | MC NV7 e outros | Baile funk | +19,2 mil | Não combina |
| 10 | Tema de GTA San Andreas | Michael Hunter | Trilha | +44,5 mil | Sim, instrumental |

Mundo ([Tokchart](https://tokchart.com/tiktok-trending-sounds), [SocialPilot](https://www.socialpilot.co/blog/tiktok-trends)): **"my moon my man" (cover de niki)**, o áudio que mais cresce no mundo (+71 mil vídeos/dia, 1 mi no total), suave e bom para fundo; "boom clap"; "Flower In A Hurricane". "All I Want for Christmas Is You" (Mariah Carey) vai dominar dezembro, mas não combina com o canal.

**Recomendação:** começar com **Flower In A Hurricane**, **G.T.A. – Grand Trance Audio (Tahara)** e **"my moon my man" (niki)**, alternando entre vídeos. Volume da música bem abaixo da narração (cerca de 20 a 25 dB abaixo), para a voz continuar clara. Evitar funk com letra explícita: ao lado de orixás, isso alimenta ataque de intolerância e denúncia do vídeo.

### Como pôr a música (importante)

- **Adicione o som dentro do app, na hora de postar**, e não grave no arquivo. Assim o TikTok conta o vídeo dentro da trend daquele som (é isso que dá o alcance) e a licença é a do próprio TikTok. Exporte o vídeo final só com a narração e a trilha própria do canal.
- No TikTok, ao escolher o som, baixe o volume do "som adicionado" e deixe o "som original" (narração) em 100%.
- A lista muda toda semana. Antes de postar, confira a aba "Sons em alta" do TikTok ou o Tokchart Brasil.

### Restrições de uso comercial (aviso)

- **Conta Comercial (Business) no TikTok não pode usar as músicas populares acima**; só as da Biblioteca de Música Comercial (CML), liberadas para uso comercial ([Shopify](https://www.shopify.com/br/blog/como-encontrar-sons-em-alta-no-tiktok), [Buffer](https://buffer.com/resources/trending-songs-tiktok/)). Usar música popular em conta comercial ou em post patrocinado pode deixar o vídeo mudo ou removido. Nenhuma fonte confirma que alguma das músicas da tabela está na CML; todas devem ser tratadas como **só para conta pessoal ou de criador**.
- **Recomendação:** manter o TikTok do canal como **conta pessoal/criador** (não Comercial). Para o Creator Rewards (monetização do TikTok), isso já é o certo. Se um dia a conta virar Comercial ou o vídeo for patrocinado, use só sons da CML (no app aparecem como "aprovado para uso comercial").
- **YouTube Shorts com mais de 1 minuto (nossos vídeos têm 61 a 90 s):** se a música tiver reivindicação de Content ID, o Short fica **bloqueado no mundo todo** ([ajuda do YouTube](https://support.google.com/youtube/answer/15424877?hl=en)). Por isso, no YouTube, **não use música comercial em alta**; use só a trilha própria ou músicas da Biblioteca de Áudio do YouTube.
- **Instagram Reels:** música do catálogo do próprio Instagram, adicionada no app, pode em conta pessoal ou de criador; conta comercial tem catálogo limitado.

### Resumo por rede

| Rede | Música em alta? | Como |
|---|---|---|
| TikTok (conta pessoal/criador) | Sim | Adicionar no app, volume baixo |
| TikTok (conta Comercial) | Só CML | Filtro "uso comercial" |
| Instagram Reels | Sim (catálogo do app) | Adicionar no app |
| YouTube Shorts (61 a 90 s) | **Não** | Só trilha própria ou Biblioteca de Áudio |

## Fontes

- Tokchart Brasil: https://tokchart.com/pt-br/musicas-do-tiktok e https://tokchart.com/pt-br/audios-do-tiktok
- Tokchart mundo: https://tokchart.com/tiktok-trending-sounds
- SocialPilot: https://www.socialpilot.co/blog/tiktok-trends
- Buffer (músicas): https://buffer.com/resources/trending-songs-tiktok/
- Buffer (hashtags): https://buffer.com/pt/resources/hashtags-tiktok
- Metricool: https://metricool.com/pt/melhores-hashtags-tiktok/
- IQ Hashtags: https://iqhashtags.com/hashtags/hashtag/candomblé
- Shopify (conta comercial): https://www.shopify.com/br/blog/como-encontrar-sons-em-alta-no-tiktok
- Instagram, limite de 5 hashtags: https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/
- YouTube, Shorts de 3 minutos e Content ID: https://support.google.com/youtube/answer/15424877?hl=en
- Intercom 2025 (TikTok e religiões afro, cuidado com descontextualização): https://sistemas.intercom.org.br/pdf/submissao/regional/19/3331/050520251802186819275aa5e92.pdf

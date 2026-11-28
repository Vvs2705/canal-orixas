# Canal dark Orixás

Shorts (TikTok, YouTube Shorts, Reels) em animação 3D narrada sobre a mitologia iorubá: a criação do mundo, as batalhas e os itãs passados de geração em geração.

## Decisões (2026-11-05)
- **Formato:** só narração. Sem diálogo entre personagens. Sem rito, dança ou fundamento.
- **Duração:** 61 a 90 s (o Creator Rewards do TikTok pede vídeo com mais de 1 min).
- **Voz:** ElevenLabs, voz grave de locutor (da biblioteca ou criada no Voice Design). Sem clone de pessoa real. Iorubá pelo próprio Eleven v3; se a pronúncia sair errada, usar dicionário de pronúncia.
- **Estrutura (Vinicius, 2026-11-06):** duas séries alternadas, para não ficar monótono. Ver "Séries".
- **Roteiro:** todo episódio é escrito pelo agente `roteirista-mitologia` da biblioteca (`C:\Users\VINICIUS\Videos\MEUS PROJETOS\Agentes\AGENTE ROTEIRISTA MITOLOGIA IORUBA SHORTS.md`), acionado pelo ORQUESTRADOR. Ele grava `episodios/epNN/texto/roteiro.md` e `descricao.txt` e lista os modelos 3D que faltam.
- **Decupagem (Vinicius, 2026-11-11):** antes de produzir, cada episódio ganha `episodios/epNN/texto/decupagem.md`, o roteiro técnico plano a plano (cenário com posições, personagens, reações, câmera com lente e distância, luz, som, continuidade), feito pelo agente `equipe-de-filme` (`Agentes/AGENTE EQUIPE DE FILME ORIXAS.md`) no padrão de `docs/DECUPAGEM.md`. O Blender só monta o que está nela. Primeiro exemplo: Ep. 4, produzido em 2026-11-11 e aguardando a validação do Vinicius.
- **Visual:** 3D estilizado com textura pintada à mão, render Eevee, cores fixas por orixá (ver `docs/PERSONAGENS.md`).
- **Pipeline:** Tripo (corpo base + itens separados + rig) → Blender 5.2 (encaixe, tecido, efeitos, câmera, render) → Python + ffmpeg (narração, legenda, montagem) → postagem manual.
- **Qualidade acima de custo (Vinicius, 2026-11-05):** em toda geração (imagem, 3D, voz), usar sempre a opção de melhor qualidade, mesmo paga. Ex.: no editor de imagem do Tripo, GPT Image 2.5 em vez de Nano Banana.
- **Máquina:** RTX 3050 6 GB e 7,7 GB de RAM: modelos low-poly, texturas 2K, render plano a plano, um processo pesado por vez.
- **Só a última versão (Vinicius, 2026-11-06):** a pasta guarda apenas o que vamos usar. Versão nova sobrescreve a anterior no mesmo nome; nada de cópias `_v2`, prévias antigas, testes, logs ou variações não escolhidas. Fica só o que a versão atual lê para ser refeita.
- **Organização (Vinicius, 2026-11-06):** tudo em pastas por tipo, nenhum arquivo solto e só o mínimo necessário. Referência que já cumpriu o papel (conceito, multivisão, imagem de conferência) é apagada.
  - `docs/`: CANAL.md (este) e PERSONAGENS.md.
  - `ferramentas/libras/`: gravador do VLibras (`npm install` antes de usar).
  - `personagens/<nome>/`: `blend/`, `modelo/` (rig do Tripo) e `itens/<item>/`; `personagens/scripts/` monta o .blend.
  - `videos/`: só o MP4 de postar de cada episódio, todos juntos (`epNN_<titulo>.mp4`). Sem pasta por episódio.
  - `capas/`: só a capa de cada episódio, todas juntas (`epNN_<titulo>.jpg`, mesmo nome do vídeo).
  - `episodios/epNN/`: o material de produção: `texto/` (roteiro e descrição), `scripts/`, `audio/fonte/` e `audio/final/`, `libras/` e `planos/` (quadros renderizados).

## Séries (ordem a confirmar nas fontes ao roteirizar)
Postagem alternada: uma Parte da saga, depois uma Origem, e assim por diante. O número `epNN` do arquivo segue a ordem de postagem; a capa mostra a série.

**1. A Criação, saga em Partes numeradas, em ordem cronológica.** Capa e abertura com "PARTE N" em dourado; a cartela final chama a próxima Parte ("NA PARTE 2 / O VINHO DE PALMA"), não o próximo vídeo.
- Parte 1: A criação do mundo (Ep. 1, pronto). Parte 2: O vinho de palma (Obatalá adormece e Oduduwa cria a terra). Parte 3: A disputa entre os dois. Parte 4: Os humanos de barro. Parte 5: Exu, o mensageiro. Parte 6: Ogum e o ferro que abre caminhos.
- Depois: arco "Reis e guerras" (Xangô rei de Ọ̀yọ́, Oyá, a rivalidade com Ogum, "Obá Kossô") e arco "As águas" (Iemanjá, Oxum, Oxumaré, Nanã), seguindo a numeração das Partes.

**2. Origens: a história de como cada orixá surgiu, um vídeo por orixá, sem rito.** Capa com "ORIGENS" e o nome do orixá na cor dele (ver `docs/PERSONAGENS.md`). Cada vídeo fecha convidando para a saga.
- A Origem de cada orixá sai logo depois da Parte em que ele aparece, reaproveitando o modelo pronto: Obatalá (depois da Parte 1), Oduduwa (depois da Parte 2), Exu, Ogum…
- Entre as Partes, entram também orixás fora da saga, para variar: Iemanjá, Oxum, Xangô, Oyá, Oxóssi, Nanã.
- Cuidado: na origem de Exu valem as regras de imagem (sem chifre nem tridente); nenhuma origem conta oferenda ou fundamento.

**Pauta Ep. 2 a 51 (roteiros escritos em 2026-11-06).** Ep. par = A Criação (Parte N contínua); ep. ímpar = Origens. Origem em dois vídeos leva "Parte 1/Parte 2". O título abaixo é o título do vídeo (capa, descrição e nome do arquivo). Arcos da saga: Partes 2-7 "O começo do mundo"; 8-12 "Reis e guerras"; 13-16 "As águas"; 17-19 "A mata e as folhas"; 20-21 "A palha e o vento"; 22-26 "A morte, o mar e o destino". A Parte 26 fecha a temporada com "NA PARTE 27 / A SAGA CONTINUA".

| Ep | Série | Título do vídeo | Foco (o que esse vídeo conta) |
|---|---|---|---|
| 02 | A Criação, Parte 2 | O vinho de palma | Obatalá bebe na festa e adormece; Oduduwa pega a concha, desce a corrente, a galinha espalha a terra; nasce Ifé (versão Johnson: Oduduwa homem/rei) |
| 03 | Origens | Obatalá, o rei do pano branco | quem é Obatalá: o mais antigo, por que o branco, o cajado; continua a saga na Parte 3 |
| 04 | A Criação, Parte 3 | A disputa entre Obatalá e Oduduwa | Obatalá acorda, a terra já existe; disputa pelo comando; Olodumarê (luz) reparte as tarefas: a Obatalá cabe moldar os corpos |
| 05 | Origens | Oduduwa, o fundador de Ifé | Oduduwa como primeiro rei de Ifé e ancestral dos reis (Johnson); há versão em que é deusa (Ellis) |
| 06 | A Criação, Parte 4 | Os humanos de barro | Obatalá molda os humanos; Nanã cede a lama do fundo do lago (versão brasileira); Olodumarê dá o sopro; a lama volta à terra no fim da vida (sem tom mórbido) |
| 07 | Origens | Nanã, a senhora da lama | Nanã mais velha das águas paradas; a lama, o ibiri; a mais antiga |
| 08 | A Criação, Parte 5 | Exu, o mensageiro | Exu leva recados entre Orum e Aiyê; dono das encruzilhadas; nada sai sem passar por ele (sem oferenda descrita) |
| 09 | Origens | Exu, o primeiro a ser criado | versões em que Exu nasce primeiro / é o guardião do caminho; regras de imagem rígidas |
| 10 | A Criação, Parte 6 | Ogum e o ferro que abre caminhos | os orixás descem e a mata fechada impede; só o facão de ferro de Ogum abre o caminho |
| 11 | Origens | Ogum, o ferreiro guerreiro | Ogum rei de Irê, o ferreiro; a retirada para a mata (sem violência gráfica) |
| 12 | A Criação, Parte 7 | O dia em que o céu se afastou da terra | Orum e Aiyê eram perto; alguém toca o céu com mãos sujas / tira pedaços; Olodumarê afasta o céu |
| 13 | Origens | Oxaguiã, o inventor do pilão | Oxalá jovem, guerreiro; inventa o pilão para comer inhame |
| 14 | A Criação, Parte 8 | Xangô, o rei de Oyó | Xangô alafim de Oyó (Johnson), rei de justiça e trovão |
| 15 | Origens | Xangô, o filho do trovão | nascimento: filho de Oraniã (Johnson genealogia), a infância, o oxê |
| 16 | A Criação, Parte 9 | Oyá e o fogo de Xangô | Oyá prova a preparação de Xangô e passa a soltar fogo / domina o raio |
| 17 | Origens | Oyá, a mulher búfalo | a mulher-búfalo que tira a pele; Ogum/caçador esconde a pele; ela vira senhora dos ventos; mãe de nove (Iansã) e rio Níger |
| 18 | A Criação, Parte 10 | A rivalidade entre Ogum e Xangô | Oyá deixa Ogum por Xangô; os dois se enfrentam (sem sangue), raio contra ferro |
| 19 | Origens | Obá e a coroa de Xangô | Obá, guerreira; o itã da orelha com Oxum contado sem crueldade gráfica; vira rio Obá |
| 20 | A Criação, Parte 11 | O raio que caiu no palácio | Xangô testa o poder do raio e o fogo atinge o próprio palácio |
| 21 | Origens | Oxalufã na prisão de Xangô, Parte 1 | Oxalufã (Oxalá velho) viaja a Oyó; avisos no caminho; é confundido com ladrão e preso |
| 22 | A Criação, Parte 12 | Obá Kossô, o rei que não morreu | após o palácio, Xangô deixa o trono; "Obá Kossô" (o rei não se enforcou): vira orixá. Sem descrever enforcamento; foco na frase e no mistério |
| 23 | Origens | Oxalufã na prisão de Xangô, Parte 2 | sete anos de seca e doença em Oyó; Xangô descobre o velho preso; liberta e pede perdão; as águas do branco |
| 24 | A Criação, Parte 13 | Iemanjá, a mãe das águas | Iemanjá de cujo corpo nascem rios e águas (Ellis) - omitir qualquer conteúdo sexual/violento da versão de Ellis |
| 25 | Origens | Iemanjá e o rio que fugiu para o mar | Iemanjá foge com o pote que vira rio, corre até o mar (rio Ogum) |
| 26 | A Criação, Parte 14 | Oxum e o mel que trouxe Ogum de volta | Ogum se retira para a mata, o mundo para; só Oxum o convence com doçura e mel (sem dança ritual: ela canta/oferece/convida) |
| 27 | Origens | Oxum, a senhora do rio | Oxum e o rio Oxum; a fundação de Oxogbô (Larô) |
| 28 | A Criação, Parte 15 | Oxum e a reunião dos orixás | os orixás homens excluem as mulheres das decisões; o mundo seca; Olodumarê diz que sem Oxum nada floresce |
| 29 | Origens | Logunedé, o filho do rio e da mata | filho de Oxum e Oxóssi (Erinlé); metade do tempo no rio, metade na mata |
| 30 | A Criação, Parte 16 | Oxumaré, o arco-íris | Oxumaré leva a água da terra ao Orum e sustenta o mundo enrolado como serpente |
| 31 | Origens | Oxumaré, a serpente do céu | como se tornou o arco-íris/serpente; ligação com Nanã |
| 32 | A Criação, Parte 17 | Oxóssi e o pássaro gigante | pássaro gigante ameaça a festa do rei; caçadores com muitas flechas erram; Oxóssi acerta com uma só flecha (omitir Iyami/feiticeiras) |
| 33 | Origens | Oxóssi, o caçador de uma flecha só | Odé, irmão de Ogum, aprende a caçar; vira rei de Ketu |
| 34 | A Criação, Parte 18 | Ossaim e o segredo das folhas | Ossaim guardava todas as folhas e o poder delas; os orixás reclamam |
| 35 | Origens | Ossaim, o guardião da mata | Ossaim que não cortava as folhas pois conhecia o valor de cada uma; uma perna só/um olho (cuidado: não caricatura) |
| 36 | A Criação, Parte 19 | O vento que espalhou as folhas | Oyá faz o vento soprar e as folhas se espalham entre os orixás; cada um fica com algumas |
| 37 | Origens | Euá, a senhora da névoa | Euá/Ewá, a névoa, o horizonte, as transformações |
| 38 | A Criação, Parte 20 | Omolu e a palha na festa | Omolu não quer entrar na festa por vergonha das marcas; Ogum lhe dá a roupa de palha |
| 39 | Origens | Omolu, o filho que Iemanjá criou | nascimento: abandonado por Nanã na beira do mar, criado por Iemanjá |
| 40 | A Criação, Parte 21 | O vento que revelou Omolu | Oyá sopra, a palha se levanta e todos veem um brilho de sol: Omolu é luz/cura |
| 41 | Origens | Iroko, a árvore do tempo | Iroko, a primeira árvore, por onde os orixás desceram; o tempo |
| 42 | A Criação, Parte 22 | Os Ibejis e a Morte | Iku (a Morte) leva gente antes da hora; os gêmeos a enganam com o tambor que nunca para (Iku sem caveira/horror: sombra fria) |
| 43 | Origens | Ibeji, os gêmeos sagrados | nascimento dos gêmeos (filhos de Xangô e Oxum/Oyá conforme versão); proteção das crianças |
| 44 | A Criação, Parte 23 | Exu e o chapéu de duas cores | dois amigos inseparáveis; Exu passa entre eles com um chapéu de um lado vermelho e outro preto (ou branco); brigam; lição sobre os pontos de vista |
| 45 | Origens | Olokun, a senhora do fundo do mar | Olokun das profundezas, ligação com Iemanjá |
| 46 | A Criação, Parte 24 | O desafio de Olokun e o camaleão | Olokun desafia Olodumarê na beleza dos panos; o mensageiro camaleão copia cada pano; Olokun desiste |
| 47 | Origens | Oraniã, o príncipe fundador de Oyó | Oraniã filho de Oduduwa (Johnson), fundador de Oyó, pai de Xangô |
| 48 | A Criação, Parte 25 | Os filhos de Oduduwa e os reinos iorubás | Johnson: os netos/filhos de Oduduwa partem de Ifé e fundam os reinos (Oyó, Ketu, Benin...) |
| 49 | Origens | Ajalá, o oleiro das cabeças | Ajalá que molda os orí (cabeças) no Orum |
| 50 | A Criação, Parte 26 | A escolha das cabeças | itã de Orí: amigos escolhem a cabeça na casa de Ajalá; quem escolhe com calma tem bom destino (contar como fábula, sem Ifá em uso) |
| 51 | Origens | Aganju, o vulcão de Oyó | Aganju: rei de Oyó em Johnson (Ajaka/Aganju) e orixá do fogo da terra; ligação com Xangô |

## Nações do candomblé (Vinicius, 2026-11-06; checado em fontes no mesmo dia)
Cada roteiro e cada descrição trazem a linha "Nação": de onde vem o itã e em qual nação ele é contado no Brasil. O que foi confirmado:
- **Ketu (Queto, nagô-ketu):** de origem iorubá, é a maior nação, e os orixás têm nomes iorubás. Todos os 50 itãs da pauta são de origem iorubá, por isso a base de todos é o Ketu. [Wikipedia, Candomblé]
- **Jeje:** povos fon, ewe e adja (Benin, Togo, antigo Daomé). Cultua voduns. Confirmado: Dan (Bessém) corresponde a Oxumaré; Nanã é vodum no Jeje e no Tambor de Mina, e é Nanã Burukú no Ketu. Na tradição fon, Nana Buluku é a mãe de Mawu e Lisa, que criam o mundo: é outra história da criação. [Wikipedia, Candomblé Jejé; Wikipedia, Nana Buluku]
- **Angola (Congo-Angola):** povos banto. Cultua inquices. Confirmado: Kaiala é ligada a Iemanjá, Dandalunda é a das águas doces, e Tempo (das árvores) às vezes é associado a Loko/Iroko. [A Tarde, "A devoção a Iemanjá em diversas tradições do candomblé"; Wikipedia, Candomblé]
- **Ijexá:** nome da região de Ilexá (Ilesa, Nigéria). É chamada de "nação das águas". A ligação de Logunedé com o Ijexá ainda está a conferir. [Wikipedia, Ijexá; A Tarde]
- **Efon (Ekiti):** é uma nação listada, mas nenhum detalhe foi confirmado. Não usar até achar uma fonte.
- Cuidado: as fronteiras entre as nações se apagaram com o tempo, e cada casa tem o seu costume. A descrição diz "contado sobretudo no Ketu", nunca "só no Ketu".

**Ideia em aberto: versões por nação.** É a mesma história contada por nações diferentes, como série própria ou como Parte extra. Candidatas com base confirmada:
- a criação na tradição Jeje (Nana Buluku, Mawu e Lisa);
- Oxumaré e Dan (Jeje);
- Iemanjá e Kaiala (Angola);
- Iroko e Tempo (Angola).
Cada uma precisa de pesquisa própria antes de virar roteiro. Os nomes das nações entram na narração só se couberem no tempo e na Libras.

**Série Nações (Ep. 52 a 55, escrita em 2026-11-06):** a mesma história contada por outra nação, em Partes. Parte 1, "A criação contada pelo povo Jeje" (Nana Buluku, Mawu e Lisa, Aido Hwedo); Parte 2, "Dan, a serpente do arco-íris" (Jeje); Parte 3, "Kaiala, a senhora do mar" (Angola; é apresentação da inquice, porque não se achou itã com fonte); Parte 4, "Tempo, o senhor das árvores" (Angola; a lenda vem de uma fonte só, um blog, e precisa de conferência com gente da nação). As fontes são online e secundárias, e as URLs estão em cada roteiro.

**Olokun (decidido em 2026-11-06, após pesquisa):** mulher, "a senhora do fundo do mar". Em Ifé, cuja tradição o canal segue, Olokun é feminina, e o mito dos panos e do camaleão usa "ela". No reino de Benin (Edo), é homem. Mudou o texto do Ep. 45 (título, L04, L07, L08, L09 e L11) e a L01 do Ep. 46 ("tão rica e tão bela"). A L01 do Ep. 46 já tinha voz gravada e precisa ser regravada.

## Fontes
Regra: o mito é de todos, o texto de cada livro não (Lei 9.610/98, art. 8º: ideias não são protegidas). Recontar com palavras próprias e citar fonte e página na descrição de cada Short.

**Domínio público (base principal)**

| Obra | Link |
|---|---|
| Samuel Johnson, *The History of the Yorubas* (1921; autor iorubá, morto em 1901) | [archive.org (PDF)](https://ia600302.us.archive.org/34/items/historyofyorubas00john/historyofyorubas00john.pdf) |
| A. B. Ellis, *The Yoruba-Speaking Peoples of the Slave Coast* (1894) | [Wellcome Collection](https://wellcomecollection.org/works/y9jfdxdq) · [HathiTrust](https://catalog.hathitrust.org/Record/100328917) |
| Manuel Querino, *Costumes africanos no Brasil* (1938; morto em 1923) | [Senado (PDF)](https://www2.senado.leg.br/jspui/bitstream/id/774115/1/000085367_Costumes_africanos_Brasil_Querino_1938.pdf) |
| Arthur Ramos, *O negro brasileiro* (1934; morto em 1949, livre desde 2020) | [UFRJ](https://bdor.sibi.ufrj.br/handle/doc/272) |

**Protegidas, só como referência (recontar, nunca copiar):** Reginaldo Prandi, *Mitologia dos Orixás*; Pierre Verger, *Orixás* e *Lendas africanas dos orixás*.

**Cuidados**
- Ellis escreve com olhar colonial: usar a história, nunca o julgamento.
- Johnson era pastor anglicano e às vezes puxa para leitura cristã (ex.: origem no Egito).
- Versões divergem (ex.: Oduduwa é rei em Johnson e deusa em Ellis). Escolher uma, dizer que existem outras.

## Regras de conteúdo
- Abrir o mito com "na tradição de Ifé..." ou "numa das versões...".
- Olodumarê nunca tem corpo nem rosto: é luz.
- Exu sem chifre, tridente, rabo ou qualquer imagem de diabo.
- Nada de rito: ebó, iniciação, pintura de efun, rezas, jogo de búzios ou de Ifá em uso.
- Marcar o conteúdo como feito com IA nas plataformas.
- Moderar comentários (intolerância religiosa).

## STATUS: CONTINUAR DAQUI
- [x] Pasta do projeto, decisões e fichas dos personagens.
- [x] Imagem conceitual do Obatalá escolhida pelo Vinicius (cajado na mão direita, descalço). As linhas de Ifé no rosto não apareceram: entram como decal no Blender.
- [x] Corpo base do Obatalá (nu técnico, T-pose), com GPT Image 2.5.
- [x] Modelo 3D do Obatalá com rig (2026-11-05): `personagens/obatala/modelo/tripo_convert_ce88a23f-...fbx`. 45.290 quads, 65 ossos Mixamo, texturas 4K; teste de deformação no Blender ok. Gastou 20 créditos (rig); a geração saiu no teste grátis.
- [x] Itens separados do Obatalá no Tripo (2026-11-06): opaxorô, concha com terra e cabaça em `personagens/obatala/itens/<item>/` (FBX preset Blender, textura 4K, ~40 a 46 mil quads, sem rig). Imagens de origem feitas no GPT Image 2.5.png`, `concha_img.png`, `cabaca_img.png`. Gastou 210 créditos (3 × 70, H3.1 Máx. qualidade); saldo 15.310. Imagem GPT Image 2.5 saiu grátis (promoção, contador por volta de 359/1000).
- [x] `personagens/obatala/blend/obatala.blend` (2026-11-06), montado por `personagens/scripts/montar_obatala.py` (rodar de novo refaz tudo): Obatalá com 1,80 m, pose "em pé com o cajado" (braço direito dobrado, punho fechado, polegar para cima), opaxorô com 2,05 m preso em `mixamorig:RightHand` (Child Of, origem no ponto de pega, a 55% da altura, logo abaixo dos discos), concha e cabaça no chão. Shader do canal: toon pintado em Eevee (3 faixas de luz com borda macia, sombra lilás, recorte quente, brilho de metal nos itens, contorno por casca invertida).
- Nota: o opaxorô do Tripo veio com ornamento grande (40% de cima) e grosso; o script afina em 72% no XY. Se quiser mais fiel ao conceito (discos menores), gerar de novo pedindo "slender shaft, small discs".
- [x] Roupa do Obatalá (2026-11-06), feita no Blender como peças separadas do corpo (função `vestir` em `personagens/scripts/montar_obatala.py`): blusa com manga curta copiada do torso e presa ao rig; saia longa e manto com simulação de tecido (presos na cintura e nas costas, colidem com o corpo); fio de contas brancas (Child Of no Spine2).
  - O tecido assenta numa pré-rolagem de 60 quadros (`assar_tecido(sc, -59, N)`) e balança com vento por plano.
- [x] Linhas de Ifé do Obatalá (2026-11-06): `linhas_ife` em `personagens/scripts/canal.py`, 11 tiras finas coladas na pele por raycast, presas ao osso da cabeça; pulam onde a textura é clara (cabelo, barba, sobrancelha, branco do olho).
- [x] **Movimentos (2026-11-06):** 42 animações do Mixamo em `personagens/animacoes/<nome>.fbx` (X Bot, sem pele, 24 fps): parado (normal, feliz, velho, mulher), andar (normal, ginga, velho, mulher), correr, sentar/sentado/levantar, ajoelhar/ajoelhado, dormir, beber, apontar, acenar, estender a mão, olhar em volta/para cima, golpes de machado (golpe_cima) e espada (golpe_lateral), puxar e atirar flecha, jogar, pegar do chão, carregar, subir e descer, pular, cair, agachar, nadar, voar e reações (surpreso, assustado, bravo, derrotado, comemorar, vitória). Baixados pela API do site com a conta do Vinicius logada no Chrome.
  - `aplicar_animacao` (canal.py) copia qualquer um deles para qualquer rig Mixamo do Tripo (delta de rotação no mundo, quadril escalado pela altura). Testado no Obatalá: as 42 poses saem certas.
  - Item na mão: o cabo fica no eixo mindinho→indicador da palma. Nos movimentos genéricos a mão não fecha nem ergue o cajado; cena com item na mão precisa de pose própria (como a `pose_cajado`).
- [x] **Montagem genérica (2026-11-06):** `personagens/scripts/montar_personagem.py -- <nome> [--render]` gera `personagens/<nome>/blend/<nome>.blend` a partir de `modelo/*.fbx` e `itens/*/`: escala, shader do canal, linhas de Ifé (se a ficha pedir), itens nos ossos e as 42 ações (fake user; a cena escolhe pelo nome). A tabela `FICHAS` no script tem altura, Ifé e itens de cada personagem.
- [x] **Câmera fluida:** `camera_viva` (canal.py): trajeto com easing Bézier, mira que segue o quadril com atraso, leve tremor de mão (ruído) e foco na mira.
- [x] `obatala.blend` já tem as 42 ações (o repouso continua a pose do cajado). A montagem leva ~10 min porque o tecido recalcula a cada quadro importado.
- [x] **Elenco inteiro no Tripo (2026-11-06)**, autorizado pelo Vinicius (até 5.500 créditos; saldo foi de 15.310 para ~10.700):
  - 25 corpos com rig Mixamo em `personagens/<nome>/modelo/` (Oduduwa, Exu, Ogum, Nanã, Oxaguiã, Xangô, Oraniã, Oyá, Obá, Oxum, Iemanjá, Oxóssi, Logunedé, Oxumaré, Ossaim, Euá, Omolu, Ibeji, Iku, Olokun, Ajalá, Aganju, Larô, humano_homem, humano_mulher). Olokun refeita como mulher (pesquisa do Vinicius).
  - 34 itens em `personagens/<nome>/itens/<item>/` (a lança do povo fica em `humano_homem/itens/lanca`) e 7 animais/árvore sem rig em `personagens/<bicho>/modelo/` (galinha, camaleão, búfalo, serpente, pássaro, Iroko, cavalo).
  - Todos: imagem GPT Image 2.5 4K (grátis na promoção) → multivisão → H3.1, malha Ultra, Quad 50 mil, textura 4K PBR, sem luz → rig Mixamo (humanoides) → FBX preset Blender 4K.
  - Automação pela API do site com a sessão do Chrome: `image/gen_image_v2`, `image/gen_multiview`, `operation/multiview_to_model`, `operation/rigging_model` (`rig_type: biped`, `spec: mixamo`), `operation/export` e `operation/download_with_name` (o `file_name` vira o nome das texturas; `receber_tripo.py` usa isso para levar cada zip à pasta certa). Armadilhas: esperar `key` e `image_audit_result` preenchidos antes do passo seguinte; export repetido volta com `cache_hit` e `model_url` direto; vários downloads juntos o Chrome derruba (baixar um por vez, via blob).
  - `.blend` de cada personagem em `personagens/<nome>/blend/` com shader do canal, itens e as 42 ações (`montar_personagem.py`; tabela `FICHAS` com altura, Ifé e itens).
- Nota: gerar imagem no Tripo (modelo Nano Banana) está gratuito; o contador marcava 344/1000 em 2026-11-05.
- [x] **Ep. 1, "A criação do mundo" (2026-11-06)**: 1080×1920 nativo, 24 fps. Roteiro: `episodios/ep01/texto/roteiro.md`. Descrição com fontes: `episodios/ep01/texto/descricao.txt`.
  - Voz v2 (o Vinicius pediu voz animada, de conto de fadas): ElevenLabs "Thiago - Warm and inviting" (ELBrtmIkk40wCZ5YnlwM), eleven_v3, com tags [warmly], [cheerfully], [excited], [whispers] e [mysteriously].
  - `episodios/ep01/audio/fonte/` guarda só a matéria-prima que `scripts/refazer_audio.py` lê para gerar `audio/final/` (`mix.wav`, `legenda.ass` e `legenda_libras.ass`): a fala L03B, `voz.wav` (as outras falas já estão dentro dela), 12 efeitos sonoros em `sfx/`, a trilha (dùndún, shekere, marimba, kalimba), `tempos.json` e `palavras.json` (tempo de cada palavra).
  - Gastou cerca de 2.539 créditos do ElevenLabs (mais 1.622 na v1, voz "Nassif", já apagada).
  - O servidor "ElevenLabs_Player" dá 401 (chave inválida); o que funciona é o servidor creative (`creative_generate_speech`, efeitos e música).
  - Legenda: `scripts/legenda.py` gera um karaoke de até 3 palavras por bloco, em caixa alta, com a palavra falada em dourado e os nomes sagrados em dourado claro.
  - Visual v2: render 1080×1920 com 24 amostras e motion blur, céu de lua no P1, poeira dourada, dissolve entre os planos, clarão branco no P3, gradação de cor, vinheta e grão. O render dos 8 planos leva ~26 min.
  - Neblina volumétrica no Eevee apaga o céu inteiro; não usar.
- [x] **Ep. 1 v3 (2026-11-06), versão atual.** **O Vinicius escolheu postar a versão com Libras**: `videos/ep01_a_criacao_do_mundo.mp4` (70 MB). Capa: `capas/ep01_a_criacao_do_mundo.jpg` (quadro do P3 com título na moldura segura). A descrição já tem o crédito do VLibras e o aviso de IA.
  - A versão sem Libras e as cópias leves saíram da pasta do projeto e estão em `%TEMP%\canal_orixas\ep01\`.
  - Libras v3: L03B entrou com glosa enxuta, IORUBA soletrado e IFÉ de volta na L04. Olodumarê (L05), Obatalá e Orum (L08) e opaxorô continuam fora por falta de tempo. O atraso máximo é de 5,7 s (L07) e o último sinal termina em 81,8 s. Temporários do VLibras em `%TEMP%\wt\vlibras` (gravação atual em `retinto/`; `raw*` e `seq` antigos são do avatar claro).
  - **Intérprete retinto (Vinicius, 2026-11-06):** o avatar Ícaro do VLibras foi personalizado com pele retinta, cabelo preto e roupa branca, como no Candomblé, e sem logo na camisa (`ferramentas/libras/avatar_retinto.json`; `gravar.mjs --perso`). Nenhum dos três avatares prontos (Ícaro, Hosana, Guga) é retinto. O player só aceita personalização vinda de `vlibras.gov.br`; o gravador responde essa requisição localmente, e imagem ausente vira PNG transparente (senão a camisa ganha um placeholder de bolinhas coloridas). Na regravação, a L04 perdeu um ELE (clipes alguns quadros mais longos); `montar_libras.py` roda com `--fim-max 81.86`.
  - Duração: 1:26 (85,9 s), para passar de 1:10, o mínimo do Creator Rewards. Tem a fala nova L03B, sobre o povo iorubá, pausas maiores e 7 s de encerramento com a cartela "NA PARTE 2 / O VINHO DE PALMA / SIGA O CANAL"; a abertura e a capa dizem "PARTE 1".
  - Áudio: `scripts/refazer_audio.py` gera `audio/final/` a partir de `audio/fonte/`. A trilha é esticada (atempo 0,82) sem mudar o tom.
  - Armadilha: nunca montar a voz com `adelay` + `amix`, porque o atraso fica só no carimbo de tempo e a faixa gravada perde o começo. Foi isso que deixou a legenda 0,8 s atrasada na primeira prévia da v3. Agora a voz é uma emenda (concat) de silêncio real e fala.
  - A legenda entra 0,15 s antes da voz (`ADIANTA` em `scripts/legenda.py`).
  - Moldura segura TikTok + Reels (1080×1920): tudo dentro de x 60–930 e y 250–1500. A Libras fica à direita (360×480, x 570–930, y 1020–1500). A legenda fica em y=1150, ou y=880 na versão com Libras.
  - Fonte: concha, galinha, corrente e vinho de palma não estão em Johnson nem em Ellis; vêm da versão de Ifé da tradição oral. Johnson pp. 26-27 cobre Olorun e Orisalá (páginas indicadas pelo texto online, a conferir no PDF antes de publicar).
  - Cenas: `episodios/ep01/scripts/cenas_ep01.py` tem 8 planos: águas, Olodumarê, Obatalá, concha e corrente, beira do Orum, vista para baixo, cabaça e final. A duração de cada plano vem sozinha de `audio/final/tempos.json`.
    - `scripts/render_todos.sh` renderiza os planos em `planos/` (o log vai para `%TEMP%\ep01_logs`).
    - `scripts/montar_video.py` corta os planos no tempo da fala, põe áudio, legenda, título e cartela. Com `--libras` (a versão de postar), sobrepõe `libras/libras.mov` e grava em `videos/ep01_a_criacao_do_mundo.mp4`; sem `--libras`, é teste e vai para `%TEMP%\canal_orixas\ep01\`.
  - Libras: avatar oficial do VLibras (Governo Federal, LGPL-3.0), sem conta. O player Unity do widget roda num Chromium headless (Playwright); os arquivos baixados (cerca de 35 MB) estão em `%TEMP%\wt\vlibras`. Os scripts do gravador ficam em `ferramentas/libras/`.
    - A glosa vem do tradutor público e foi revisada à mão; os nomes próprios saem em datilologia.
    - A Libras leva cerca de 1,7 a 2 vezes o tempo da fala. Por isso vai a 1,5x ou 2x, e o intérprete pode atrasar um pouco em relação à narração.
    - Crédito na descrição: "Libras: VLibras (Governo Federal)".
    - Versão com Libras: `videos/ep01_a_criacao_do_mundo.mp4` (`python scripts/montar_video.py --libras`). A janela tem 360×480, à direita dentro da moldura, com fundo escuro a 38%; a legenda sobe para y=880.
    - Para caber no tempo, as glosas foram enxugadas: OPAXORÔ virou "cajado branco", "Olodumarê" vira ELE em L05 e "Orum" vira CÉU em L08. Detalhes em `libras/glosas.json`.
    - Para recolocar os nomes, dar mais pausa na narração. Os quadros brutos ocupam ~3,5 GB em `%TEMP%\wt\vlibras` (servem para remontar; apagar só com o OK do Vinicius).
  - A conferir de ouvido: a pronúncia de Olodumarê, Obatalá, Ifé e opaxorô, e se as tags de voz não foram faladas.
- [ ] Antes de postar (o Vinicius já aprovou o vídeo e escolheu a versão com Libras):
  - uma pessoa fluente em Libras, de preferência surda, revisar as glosas (`episodios/ep01/libras/glosas.json`);
  - conferir Johnson pp. 26-27 no PDF;
  - marcar "feito com IA" na plataforma.
- [x] **Roteiros dos Ep. 2 a 51 (2026-11-06)**: `episodios/epNN/texto/roteiro.md` e `descricao.txt`, escritos pelo roteirista-mitologia via ORQUESTRADOR. Pendências comuns: nenhuma página de Johnson/Ellis foi confirmada (archive.org bloqueado na sessão; todas marcadas "a conferir"), glosas de Libras a revisar, cores novas marcadas "proposta" em PERSONAGENS.md, pronúncias a testar na voz.
- [ ] Ep. 2, "O vinho de palma": reaproveitar `episodios/ep01/scripts/` e `ferramentas/libras/`. Falta o Oduduwa (corpo base e rig no Tripo) e a roupa dele.
  - [x] Áudio pronto (2026-11-06): `episodios/ep02/audio/final/` (mix.wav 89,8 s, voz.wav, tempos.json, palavras.json do Scribe, legenda.ass e legenda_libras.ass). Feito com `ferramentas/audio/montar_audio.py ep02` e `ferramentas/audio/legenda.py ep02`, a partir de `audio/fonte/` (falas/, sfx/, trilha.mp3, plano.json). Custou cerca de 2.316 créditos da ElevenLabs. Falta a Libras (o gravador precisa dos tempos finais, que já existem).

- [x] Coroa do Xangô e camaleão gerados e recebidos (2026-11-06, 17:42). O elenco está completo; resta montar os vídeos.

## Lote Ep. 2 a 10 (noite de 2026-11-06 para 07): CONTINUAR DAQUI
- **Gerador de cenas comum:** `ferramentas/cenas/cena.py` (mundo, nuvens, oceano, chão, mata, muro de folhas, aldeia, bruma, Olodumarê, feixe, corrente, faíscas, redemoinho, trilha, portal, rio de luz, câmera com easing e `ator()`, que traz qualquer personagem do seu .blend com um dos 42 movimentos, andando de verdade com `no_lugar=True`, mão fechada no item com `mao="Right"` e ossos presos à pose do arquivo com `manter=(...)`).
- Cada episódio tem `episodios/epNN/scripts/video.json` (planos ↔ falas, transições, abertura, cartela, nome do arquivo) e `scripts/cenas.py` (uma função por plano).
- Render: `bash ferramentas/cenas/render.sh epNN [--teste [--quadro 0.5]] [P1 ...]` (teste = 1 quadro em `%TEMP%\canal_orixas\epNN\`; log em `%TEMP%\canal_orixas\logs\epNN\`).
- Montagem: `python ferramentas/cenas/montar_video.py epNN [--libras]` → `videos/<arquivo>.mp4`. Capa: `python ferramentas/cenas/capa.py epNN` → `capas/<arquivo>.jpg`.
- **Roupa:** os corpos do Tripo vêm só de bermuda. `personagens/scripts/vestir_personagem.py -- <nome>` veste o .blend já montado (blusa justa, saia de tecido simulado até o tornozelo ou o joelho, faixa na cintura e fio de contas), nas cores da tabela `ROUPAS` (bíblia de cor). Vestidos: odudua, exu, ogum, nana, humano_homem, humano_mulher. Os demais da tabela vestir antes do lote 11-20.
- Libras dos Ep. 2 a 10 ainda não gravada (o Ep. 1 tem). Sem `libras/libras.mov`, a montagem sai sem janela de Libras e com a legenda na posição normal; a descrição desses episódios cita Libras e precisa ser ajustada se postar sem.

- [x] **Áudio dos Ep. 2 a 55 (2026-11-06/07)**: todos com `audio/final/` (mix.wav, voz.wav, tempos.json, palavras.json do Scribe, legenda.ass, legenda_libras.ass), feitos por `ferramentas/audio/montar_audio.py epNN` e `legenda.py epNN` a partir de `audio/fonte/` (falas/, sfx/, trilha.mp3, plano.json). Durações entre 78 e 90 s; o Ep. 46 tem 92,4 s (texto longo; encurtar e regravar se quiser abaixo de 90). Voz Thiago eleven_v3, trilha nova por episódio. Custou perto de 125 mil créditos da ElevenLabs. Passo a passo para refazer: `ferramentas/audio/BRIEF_LOTE.md`; `aparar.py` corta o silêncio que o v3 deixa no fim de algumas falas. Ninguém ouviu ainda: conferir pronúncia e tom. Libras: rascunho de glosas só nos Ep. 2, 7, 9, 13, 21, 23, 25, 26, 42, 43, 44 (`libras/glosas_revisao.json`); gravação pendente.
- [x] **Glosas de Libras dos Ep. 2 a 55 (rascunho, 2026-11-07)**: `episodios/epNN/libras/glosas_revisao.json` (cadeia do nível 0 enxuto ao completo, datilologia, passos) e `glosas_auto.txt` (tradutor VLibras: POST https://traducao2.vlibras.gov.br/translate). Todos os tokens existem no dicionário do VLibras. Nada gravado ainda. Folga estimada menor que 1 s nos Ep. 4, 10, 17, 18 e 19 (o 19 quase não cabe).
  - Sinais no lugar dos nomes (a revisar com pessoa surda fluente): Obatalá/Oxalá = ORIXÁ BRANCO; Oxalufã = VELHO BRANCO; Olodumarê = SUPREMO; Xangô = REI TROVÃO; Oxum = RIO SENHORA; Ogum = FERRO ORIXÁ; Iemanjá = MULHER MAR; Nanã = MULHER VELHO ÁGUA; Exu = ORIXÁ MENSAGEIRO; Oyá = MULHER VENTO; Iansã = MÃE 9; Oxóssi = CAÇADOR ORIXÁ; Obá = RAINHA GUERREIRO; Oxumaré = ORIXÁ ARCO_ÍRIS; Logunedé = FILHO RIO MATA; Ossaim = FOLHA ORIXÁ; Euá = NÉVOA SENHORA; Omolu = PALHA ORIXÁ; Iroko = ÁRVORE ANTIGO; Olokun = MAR PROFUNDO SENHORA; Oraniã = PRÍNCIPE; Ajalá = BARRO ORIXÁ; Aganju = VULCÃO ORIXÁ; Ibeji = GÊMEOS; Nana Buluku = MÃE PRIMEIRO; Mawu = MULHER CRIADOR; Lisa = HOMEM CRIADOR; Aido Hwedo = SERPENTE GRANDE; Dan = SERPENTE ARCO_ÍRIS; Kaiala = OCEANO SENHORA; Orum = CÉU; Aiyê = TERRA; cidades = CIDADE ou REINO.
  - Oduduwa = REI PRIMEIRO em toda a série.
- **Estado em 2026-11-07 09:10:** Ep. 2 e 3 prontos (`videos/`, `capas/`, sem Libras). Fila `bash ferramentas/cenas/lote.sh ep04 ... ep10` rodando (pula episódio que já tem MP4; se o PC cair, é só rodar de novo). Depois: refazer Ep. 2 P3 e P8 (câmera corrigida no cenas.py), apagar o MP4 do Ep. 2 e remontar; vestir os personagens do lote 11-20 (`vestir_personagem.py -- oxaguia xango orania oya oba oxum iemanja ...`), testar e renderizar Ep. 11 a 20 (cenas já escritas). Armadilha: `camera(seguir=(ator,"Head"))` erra com personagem sentado; usar câmera fixa.
- **Estado em 2026-11-07 16:10:** Ep. 2 a 10 prontos em `videos/` e `capas/` (sem Libras; Ep. 2 P3/P8 refeitos). Blender fechado para a frente de vozes gravar a Libras (regra: uma frente pesada por vez). Ao existir `episodios/epNN/libras/libras.mov`: `python ferramentas/cenas/montar_video.py epNN --libras`. Depois: lote 11-20 (vestir personagens novos com `vestir_personagem.py`, `render.sh epNN --teste`, revisar, `lote.sh ep11 ... ep20`). As "quedas" eram da conexão da conversa, não do PC: o render segue sozinho, e `render.sh` pula plano já completo.
- **Estado em 2026-11-07 20:30:** Ep. 1 a 10 com Libras em `videos/` (todos decodificam sem erro). Bug achado e corrigido em `ator()`: com `rot` diferente de 0, o personagem que anda (`no_lugar`) deslizava para o lado errado e saía do quadro. Fila `lote_c` refaz os planos afetados (ep03 P5, ep05 P4, ep06 P2/P8, ep08 P2/P4, ep09 P4/P5/P8, ep10 P6), remonta com Libras e segue sozinha com `lote.sh ep11 ... ep20` (personagens já vestidos, quadros de teste revisados). A Libras do lote 11-20 fica para depois do Blender. A montagem agora grava em `.parcial.mp4` e troca no fim (dois montadores ao mesmo tempo tinham corrompido 7 vídeos).
- **2026-11-07 22:30, erros de coerência apontados pelo Vinicius (corrigidos):** quem dorme fica de olhos fechados (`fechar_olhos()` em cena.py: capas cor de pele presas à cabeça, com `abrir=quadro` para acordar); terra que nasce no mar é um disco acima da crista das ondas (Ep. 2 `mar_e_terra`), sem água onde já é chão; Ifé sem oceano por baixo (Ep. 4 e 5). **Regra para o lote novo:** conferir cada plano contra o roteiro (dormindo = olhos fechados; terra firme = sem água aparecendo; animal sobre o chão). Fila `lote_d`: refaz ep02 P2/P3/P6/P7/P8, ep04 P1-P6, ep05 P1, remonta com Libras e segue `lote.sh ep12 ... ep20` (ep11 já pronto).
- **2026-11-08:** `videos/` e `capas/` agora têm subpastas por série: `A Criação` (saga contínua, Partes) e `Origens` (conto de cada orixá). `montar_video.py` e `capa.py` gravam na subpasta certa (série tirada da 1ª linha da abertura). Ep. 11 a 13 prontos (sem Libras). Fila `lote_e`: termina ep04 P3-P6 e ep05 P1, remonta com Libras, depois `lote.sh ep14 ... ep20`. Cuidado: TaskStop mata só o shell de fora; o `lote.sh` filho continua rodando (foi assim que ep12 e ep13 saíram em paralelo com outra fila).
- **2026-11-08 16:20 — FILA PARADA de propósito:** o Vinicius apontou falhas na roupa (some, corpo aparece por baixo, tecido atravessado ao andar) e personagens se atravessando. A correção está na thread "Corrigir roupas e colisões dos personagens". Prontos: Ep. 1-14 (1-10 com Libras). Ep. 15 P1-P6 feitos com a roupa antiga (refazer). Retomar depois da roupa nova: apagar `episodios/ep15/planos` e rodar `bash ferramentas/cenas/lote.sh ep15 ... ep20`.
- **2026-11-08, roupa e colisões (thread "Corrigir roupas e colisões"):** a saia de tecido simulado estourava (sumia), a perna furava e a pele aparecia. Agora `vestir()` usa `personagens/scripts/roupa.py`: saia presa ao rig (`pesar_saia`, segue as coxas pela metade, sem CLOTH) e a pele sob a roupa some por Mask (`esconder_sob_roupa`, grupo `coberto`). Só o manto do Obatalá continua tecido. Em `cena.py`: `corrigir_bracos` (automático no `ator()`; braço/mão fora do tronco e da saia), `separar_atores` (no `renderizar()`, mínimo 0,55 m entre quadris) e `trocar_acao(a, acao, quadro)` (ex.: anda e depois acena). Nanã já re-vestida; teste de 10 s em `personagens/nana/roupa_tripo/teste_roupa_nana_v2.mp4` (cena em `%TEMP%\canal_orixas\teste_roupa`). Fila 15–20 PARADA: falta re-vestir odudua orania xango oya humano_mulher ogum oba (`vestir_personagem.py -- ...`), apagar `episodios/ep15/planos` e rodar `bash ferramentas/cenas/lote.sh ep15 ... ep20`. Roupa feita no Tripo (Nanã) aguarda OK de créditos; foto de frente em `personagens/nana/roupa_tripo/nana_frente.png` (`foto_frente.py`).
- **2026-11-08, Nanã refeita no Tripo (receita para os outros):** `foto_frente.py -- <nome> <png>` (foto T-pose do corpo) → editor de imagem do Tripo (GPT Image 2.5, 4K) com prompt "Keep this exact same ... Dress her/him as ..." da ficha em `docs/REFERENCIAS_VISUAIS.md` → multivisão → Multi-View to 3D (H3.1, 60 créditos) → Export FBX Blender 4K (nome = file_name) → `vestir_tripo.py -- <nome> <fbx>` (alinha pelo contorno, recorta a roupa pela cor da textura, pesos do corpo, saia nas coxas, pele escondida). Itens: `trocar_item.py -- <nome> <item> <alt> <osso> <frac> [--veu]`. Nanã: `roupa_tripo/vestida/`, `itens/ade` (adê com véu, `--veu`, 0,29 m), `itens/ibiri` novo (o antigo em `itens/_ibiri_antigo`). Clipe: `roupa_tripo/teste_roupa_nana_v3_tripo.mp4`. Gasto: 180 créditos (saldo ~10.470). Download: interceptar `HTMLAnchorElement.prototype.click`, baixar via fetch→blob (vai para Downloads).
- **2026-11-08 noite, elenco refeito no Tripo (CONTINUAR DAQUI):** roupa nova (Tripo, pelas fichas de `docs/REFERENCIAS_VISUAIS.md`) em nana, xango, oya, ogum, oba, odudua, orania, humano_mulher, obatala, exu, oxaguia, humano_homem (`personagens/<nome>/roupa_tripo/`). Itens novos: adê com véu da Nanã e do Oduduwa (`trocar_item.py ... Head 0 --veu [acima]`; Oduduwa 0,62 m e 0,24), ibiri novo. Antigos guardados em `itens/_ade_antigo`, `itens/_ibiri_antigo`; .blend anteriores em `%TEMP%\<nome>_antes_tripo.blend`. Cores: Obá vermelho-tijolo/ocre, Nanã com azul-escuro. Receita: `bash personagens/scripts/vestir_tripo.sh <nome> <zip>`; recorte pela cor da pele do próprio corpo (`LIMIAR_COR`, padrão 0,13; Oduduwa precisou de `LIMIAR_COR=0.07`). Folha: `personagens/elenco_roupa_tripo.jpg`. Fila `ferramentas/cenas/lote_g.sh` (log `%TEMP%\canal_orixas\logs\lote_g.log`): Ep. 15–20 e depois refaz Ep. 2–14 (versões antigas em `videos/_versao_antiga`, `capas/_versao_antiga`; Libras remontada nos que têm `libras.mov`). Falta: Ep. 1 (cena própria, conferir), personagens dos Ep. 21+ (oxum, iemanja, oxossi, logunede, oxumare, ossaim, eua, omolu, ibeji, iku, olokun, ajala, aganju, laro) com a mesma receita; Libras dos Ep. 11–20. Gasto Tripo no dia: ~900 créditos.
- **Correção 2026-11-08 22:40:** a fila `lote_g.sh` agora refaz Ep. 2–14 primeiro e depois Ep. 15–20 (pedido do Vinicius). Versões antigas ficam em `_versao_antiga/videos` e `_versao_antiga/capas`, fora de `videos/`, porque o `lote.sh` procura MP4 em `videos/*/` e pulava o episódio. Ep. 15 já tem os 8 planos novos renderizados (falta só montar).
- **2026-11-09 00:30, segunda mão corrigida:** o recorte do `vestir_tripo.py` trazia a mão do modelo vestido (aparecia uma segunda mão no Obatalá, Ep. 2 aos 16 s). Agora toda face perto de osso Hand é cortada; ilhas soltas abaixo de 3% saem; saia segue a coxa em 0,8 (sentado forma colo). Limiar do Oduduwa fica na tabela do script. Os 12 re-vestidos e conferidos sentados e parados (`%TEMP%\canal_orixas\teste_roupa\folha_*.jpg`). Ep. 2, 3 e 15 com o defeito foram apagados e entram de novo na fila `lote_g.sh`.
- **2026-11-09 02:32, TUDO PARADO a pedido do Vinicius (não retomar sem pedido):** fila `lote_g.sh` parada e Blender fechado. Prontos com a roupa nova (sem a segunda mão): Ep. 2 e 3. Ep. 4: planos P1–P6 renderizados (render.sh pula os completos). Para retomar: `nohup bash ferramentas/cenas/lote_g.sh` (segue Ep. 4 a 14, Ep. 1, Ep. 15 a 20). Personagens dos Ep. 21+ ainda com roupa antiga.
- **2026-11-08 23:35:** o Vinicius pediu para parar todas as atividades. Nada rodando (sem Blender nem ffmpeg). Não retomar sem novo pedido dele.
- **2026-11-11, Ep. 4 refeito pela decupagem nova (CONTINUAR DAQUI): só o Ep. 4 voltou; a pausa de 09/11 continua valendo para os outros.** Saída: `videos/A Criação/ep04_a_disputa_entre_obatala_e_odudua.mp4` (com Libras, 88,9 s) e `capas/A Criação/` com o mesmo nome. São 13 planos (P01 a P13, um por fala) em `episodios/ep04/planos/`; os antigos P1 a P7 foram apagados. O que mudou da decupagem e por quê está no fim de `episodios/ep04/texto/decupagem.md` ("Como ficou na produção").
  - Mixamo: `virar_180`, `olhar_por_cima_ombro` e `conversar` foram baixados pela API do site, com o Chrome "CONTA VSTACK-SOLUTIONS". `personagens/scripts/adicionar_acoes.py -- <nomes> -- <movimentos>` acrescenta movimentos a um .blend pronto sem refazer a roupa (feito em obatala e odudua). Não existe "apontar para cima" no Mixamo.
  - `cena.py` ganhou: `girar`, `congelar`, `mirar` (aponta o osso e gira a palma), `chave_pose`, `abrir_maos`, `camera(focos=, roll=, fstops=)`, `fuga_galinha`, `ife()` (ilha com oceano em volta, poças, árvores jovens), `juncos`, `acao_antes` (movimento antes do resto, ex.: levantar do banco), `trocar_acao(manter=)`, `renderizar(vento_chaves=)`, `cobrir_pele` e `forrar`. Conferência: `CAM_GERAL=1` (plano geral), `CAM_ATOR=nome:ângulo` (corpo inteiro do ator no quadro testado) e `SEM_CORPO=nome` (só a roupa).
  - `montar_video.py`: a transição de cada plano pode ter duração (`"transicao": {"P09": ["fadewhite", 0.25]}`) e há `"transicao_padrao"`; o Ep. 4 usa corte de 1 quadro. `montar_audio.py`: `"trilha_volume": [[ini, fim, vol]]` abaixa a trilha num trecho.
  - Som: 6 efeitos novos no ElevenLabs (servidor creative, 124 créditos): passos_sinos, galinha_assustada, vento_rugindo, coral_dourado, braceletes_bronze e barro_gota. Mais 10 reaproveitados. A voz e os tempos não mudaram, então a Libras gravada serviu.
  - **Roupa (causa achada):** o `vestir_tripo.py` cortava a roupa pela cor da pele, e a sombra do manto e da manga parecia pele. Isso abria buracos, e a pele aparecia nas costas, nos ombros e no alto dos braços. Recorte novo: o tronco nunca é cortado pela cor; a manga tem barra reta onde o modelo vestido muda de pano para pele (manga muito curta vira braço nu); buracos pequenos são fechados; a pele sob a manga e o ombro coberto some; e há um objeto `Forro` (cor do pano) dentro do .blend. **Revestidos com o recorte novo: obatala e odudua** (os .blend anteriores estão em `%TEMP%\canal_orixas\ep04\`). **Os outros personagens ainda usam o recorte antigo e precisam ser revestidos** (`bash personagens/scripts/vestir_tripo.sh <nome> <zip>` ou o `vestir_tripo.py` direto com o FBX de `roupa_tripo/vestido/`; `COR_FORRO` ajusta a cor do forro), conferindo cada um com `CAM_ATOR` antes de renderizar.
  - Resta no Oduduwa um retalho pequeno da alça do pano no ombro nu, que já existia no modelo de 08/11. Para sumir de vez, é preciso refazer a roupa dele no Tripo com o ombro coberto ou sem alça.

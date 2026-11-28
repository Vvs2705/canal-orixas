# Decupagem anime80: o roteiro técnico de cada episódio no estilo anime anos 80

Vale desde 25/11/2026, quando o estilo anime anos 80 foi aprovado (ver `docs/lemo-opuscar/` e o piloto `episodios/ep01/anime80/`).
Substitui as partes de Blender de `docs/DECUPAGEM.md` (coordenadas em metros, lente em mm, Mixamo, cena.py). O resto do método continua: equipe de filme, um plano por grupo de falas, intenção, atuação, som, continuidade e regras de conteúdo.

## 1. Como o vídeo é feito agora
- Cada plano é **uma imagem de cenário** 9:16 (1080x1920 ou maior, gerada no Tripo Canvas com GPT Image 2) ou um cenário + **cels** (personagem recortado de fundo cinza liso, colado por cima).
- A animação é em código (`pipeline_anime80/animelib.py`): `cam(img, cx, cy, zoom)` move a câmera sobre a imagem (pan, tilt, empurra, afasta, com easing); `cel(...)` cola e mexe um personagem (sobe, desce, balança a 12 fps); `glow_at`, `particles`, `rays_layer`, faixa de luz (`sweep`), flash branco no corte, tremida; cartelas com `text`.
- Não há boneco animado nem vídeo de IA. O movimento vem da câmera, da luz, das partículas e de cels simples. Então **a imagem tem que contar a ação sozinha**: a pose já é o momento-chave.
- Narração, tempos e Libras não mudam. Os cortes caem no meio das pausas do `tempos.json` (`cuts_from(TEMPOS, GROUPS)`).

## 2. Regras de quadro (TikTok e Shorts, tudo bem visível)
- Tela 1080x1920. Tudo que importa dentro de x 60 a 1020 e y 250 a 1500.
- **Janela de Libras:** 252x336 em (678,1164), ou seja x 678 a 930, y 1164 a 1500. Nenhum rosto, mão ou objeto-chave ali.
- Rostos no terço de cima (y 400 a 800). Sem legenda.
- Ao gerar a imagem, pedir o sujeito no centro-esquerda/centro e o canto de baixo à direita "calmo" (chão, água, céu).
- O zoom máximo útil é ~1,6 numa imagem 2K; planos que precisam de close pedem imagem própria, não zoom.

## 3. Personagens: sempre iguais
- Todo personagem tem uma **folha de modelo** em `docs/PERSONAGENS_ANIME80.md` (descrição fixa + prompt base + arte de referência).
- Toda imagem com personagem é gerada **com a arte de referência dele ligada** no Canvas, e conferida antes de usar (rosto/véu, cor, adê, contas, ferramenta, mão que segura).
- Referências fixas hoje: Obatalá `episodios/ep01/anime80/arte/cenarios/C1_recebendo.png`; Oduduwa `episodios/ep02/anime80/arte/cenarios/C_oduduwa.png`.
- Personagem novo: primeiro a folha de modelo (uma imagem de corpo inteiro, fundo cinza liso, de frente), aprovada, e só depois as cenas.
- Reaproveitar cenários de episódios anteriores quando o lugar for o mesmo (ex.: `ep01/.../B1_orum_mar.png`).

## 4. Ficha de plano (copiar para cada plano)

```
### P01, <nome curto>   [falas L01, L02] · ~0,0 a 9,5 s
Intenção: o que o público sente e entende, em uma frase.
Narração: as falas do grupo, copiadas do roteiro.
Imagem: NOVA <arquivo B?_nome.png> | REUSO <caminho> | CEL <C_nome.png>
Prompt da imagem (se nova): descrição completa em português para o GPT Image 2: lugar, hora e luz, personagem(ns) com pose e
  expressão corporal, objetos, composição 9:16 (onde fica o sujeito, canto inferior direito livre), "estilo anime de TV dos anos 80,
  cel shading, traço limpo, cores quentes e luminosas". Referências ligadas: <personagem → arte de referência>.
Câmera (código): ponto de partida → ponto final em fração da imagem (cx, cy) e zoom; easing; tremida sim/não.
Cel: qual cel entra, onde (x, y do pé), altura em px, movimento (sobe, balança, entra pela esquerda...).
Luz e efeitos: glow (onde, cor), partículas (tipo, direção), raios, faixa de luz, flash no corte.
Som: ambiente e efeitos que a mixagem já tem ou precisa (anotar se faltar).
Continuidade: o que vem do plano anterior e o que passa para o próximo.
Corte: seco, flash branco, fusão.
Regras: sem rito / Olodumarê só luz / Exu sem diabo / sem violência / visual luminoso, nunca sombrio.
```

Antes das fichas, cada `episodios/epNN/texto/decupagem_anime80.md` traz:
1. **Ficha do episódio:** série, título, duração estimada, número de planos, GROUPS (lista pronta para o `epNN.py`).
2. **Elenco:** personagens e se já têm folha de modelo/arte de referência (se não, marcar "CRIAR FOLHA").
3. **Lista de imagens:** novas (com nome do arquivo) e reaproveitadas. Meta: 6 a 9 imagens novas por episódio.
4. **Cartelas:** título de abertura e cartela final (do roteiro).

## 5. Regras de conteúdo (iguais às de sempre)
Sem rito, oferenda, iniciação, reza, búzios ou Ifá em uso. Olodumarê nunca tem corpo, rosto, mãos ou voz: só luz. Exu sem chifre, tridente, rabo, fogo ou imagem de diabo. Sem violência nem sangue (o facão de Ogum só corta mato). Visual sempre luminoso e digno: "dark" no nome do canal só quer dizer que nenhuma pessoa real aparece.

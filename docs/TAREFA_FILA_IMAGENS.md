# Fila de imagens do anime80 no Tripo (25/11/2026)

Arquivos (no PC, pasta `Canal dark Orixas`):
- `docs/fila_imagens.json`: a fila, em ordem (folhas de modelo primeiro, depois cel e cenas por episódio). Cada item: `id`, `tipo`, `arquivo` (caminho relativo a `Canal dark Orixas/`, pode ser lista), `prompt` (ou `obs` mandando montar pela ficha), `referencias` (imagens para ligar ao nó de imagem), `status`.
- `docs/PERSONAGENS_ANIME80.md`: fichas dos personagens (cores, adê, ferramentas, o que nunca muda). Seção 1 = bloco de estilo base e complemento de folha de modelo.
- `docs/decupagens/epNN_decupagem_anime80.md`: roteiro técnico de cada episódio (contexto do prompt de cada cena).

## Como gerar
- Tripo Studio (studio.tripo3d.ai) → Canvas, nó de imagem **GPT Image 2**, retrato 9:16 (o mais alto disponível, ex. 1024x1792), **1 imagem por geração**. Use um único canvas por lote de episódio para não acumular projetos.
- Ligue as imagens de `referencias` (nós de Upload). Folhas de modelo de personagem são a âncora: toda cena com personagem tem que ter a folha dele ligada.
- Antes de gerar, confira o saldo. Se a geração do GPT Image 2 deixar de ser grátis (hoje está 0 crédito pela promoção), continue só se o custo for até 20 créditos por imagem e anote o gasto.
- Baixe o original, converta para PNG sem redimensionar e salve exatamente em `arquivo`. Crie as pastas que faltarem.

## Conferência de cada imagem (refazer se falhar, no máximo 3 tentativas; depois marcar `revisar`)
- Personagem idêntico à folha: mesmas cores, adê/chorão, contas, metal, ferramenta e mão que segura. Nada de cor ou objeto inventado.
- Mãos com 5 dedos, rosto sem deformação, sem texto/letras/marca d'água.
- Visual luminoso, nunca sombrio. Sem rito, oferenda, sangue, violência, diabo, santo católico, auréola.
- Olodumarê só como luz (nunca corpo ou rosto).
- Cenas: respeitar a composição pedida e deixar o canto inferior direito calmo (ali entra a janela de Libras).
- Folhas: corpo inteiro, cabeça e pés no quadro, fundo cinza liso #808080.

## Registro
Depois de cada item, atualize `status` no `docs/fila_imagens.json` para `feito` (ou `revisar`, com `nota` dizendo o problema) e acrescente `tentativas`. Se faltar uma referência (arquivo que ainda não existe), gere antes o item que a produz (procure na fila ou na ficha). A fila pode ser retomada de onde parou a qualquer momento.

Não mexa no processo de gravação de Libras que está rodando no PC e não rode nada pesado além do navegador.

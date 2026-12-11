# SEO — Portal Tradições Ocultas (GitHub Pages)

Data: 2026-12-11. Estado: **preparado localmente, nada publicado**.
O portal do Muse continua oficial até a conferência aba por aba e a troca
do link nas redes. Nenhum volume de busca foi inventado — as palavras-chave
abaixo são realistas para o tema, não números de ferramenta.

## O que foi aplicado no `index.html` local

- **`<title>` (53 caracteres):** `Tradições Ocultas — Mitologia, Grimórios e Esoterismo`
- **Meta description (156 caracteres):** mitologia grega, mitologia nórdica
  e mitos sumérios, grimórios e esoterismo em português; vídeos, biblioteca
  de domínio público e filmes.
- **`<h1>` único:** `Tradições Ocultas` (antes não havia `<h1>`; o primeiro
  título era `<h2>`). Estilo visual preservado.
- **OG / Twitter:** título completo com as três mitologias + Grimórios e
  Magia; `summary_large_image`; `twitter:site` = `@tradicoes.ocultas`.
- **JSON-LD (`WebSite`):** nome, idioma `pt-BR`, descrição e os quatro
  temas em `about` (Mitologia Grega, Mitologia Nórdica, Mitologia
  Sumeriana, Grimórios e Magia).
- **Headings por seção (palavras-chave no texto, sem keyword stuffing):**

  | Seção | Heading |
  |---|---|
  | Início | H1 Tradições Ocultas |
  | Grimórios & Magia | Grimórios & Magia — grimórios clássicos e magia antiga |
  | Filmes | Filmes de mitologia e ocultismo |
  | Mitologias | Mitologias — grega, nórdica e sumeriana |
  | Biblioteca | Biblioteca — acervo de mitologia e grimórios em domínio público |
  | Vídeos | Vídeos do canal — mitologia e magia antiga no YouTube |
  | Redes | Redes do projeto — Tradições Ocultas no YouTube, Instagram, Pinterest e Spotify |
  | Quem somos / Equipe | Quem somos — o portal Tradições Ocultas / Equipe — redação do portal Tradições Ocultas |

- **Links internos:** botões "Explore" no Início levam às abas Grimórios &
  Magia, Mitologias, Vídeos, Biblioteca e Filmes (padrão `data-goto` já
  usado no portal). Limite conhecido: o portal é uma página única com abas
  em JavaScript — não há URLs próprias por seção. O ganho pleno de links
  internos vem quando cada seção virar página própria (ver "Depois").
- **Imagens:** os dois `alt` já eram descritivos e foram mantidos (banner
  do portal; capa do livro ÁTAPHOS). A capa do livro ganhou
  `loading="lazy" decoding="async"`. As imagens são `data:` embutidas
  (base64) — pesam no HTML (887 KB). Ao crescer o acervo, mover imagens
  para `assets/` como arquivos otimizados.
- **Instagram corrigido:** todos os links/textos `ataphos.oficial` viraram
  `tradicoes.ocultas` (renomeação verificada em 2026-12-10).
- **Validação:** workflow `.github/workflows/validar.yml` agora confere
  também `<h1>` e meta description, além de título e OG.

## Palavras-chave pt-BR (realistas, sem volume inventado)

Prioridade por intenção, não por volume:

1. **mitologia grega** — informacional; seção Mitologias + vídeos.
2. **grimórios** — informacional; seção Grimórios & Magia (Clavícula de
   Salomão, Lemegeton, Picatrix, PGM).
3. **mitos sumérios** — informacional; Panteão Sumério, Gilgamés, Inanna.
4. **mitologia nórdica** — informacional; Panteão Nórdico, Ragnarök.
5. **esoterismo** — informacional/navegacional; marca do portal.
6. Cauda longa: "grimórios em domínio público", "papiros mágicos gregos",
   "defixiones", "tábua de esmeralda", "linguagem enoquiana",
   "mitologia grega deuses ctônicos".

Regra: uma palavra-chave principal por matéria/página; título, H1 e
primeiro parágrafo alinhados; nada de repetir a palavra-chave à força.

## Sitemap / robots (já existiam, sem alteração de conteúdo)

- `sitemap.xml` — só a home, com `SEU-ENDERECO-FINAL` a trocar pelo
  endereço do GitHub Pages ao publicar.
- `robots.txt` — `Allow: /`, com a linha do sitemap comentada até a
  publicação.
- Ao publicar, adicionar no `<head>`: `canonical`, `og:url` e `og:image`
  com o endereço final (o comentário já está no arquivo).

## Checklist — quando o Pages ativar

### Google Search Console (grátis, dados reais do Google)
1. Abrir https://search.google.com/search-console — criar a propriedade
   com o endereço final do GitHub Pages.
2. Verificar a propriedade por **ficheiro HTML** (enviar o ficheiro de
   verificação para a raiz do repo) ou por **meta tag** no `<head>` —
   a verificação por DNS não se aplica a `github.io` (o domínio não é
   nosso).
3. Enviar o `sitemap.xml` em Sitemaps.
4. Pedir indexação da home em "Inspecionar URL".
5. Acompanhar em Desempenho: consultas reais (impressões/cliques) por
   palavra-chave — é aqui que o volume real aparece; antes disso, qualquer
   número é chute.

### Ahrefs Webmaster Tools (grátis, só para sites verificados)
1. Criar conta e adicionar o projeto com o endereço final.
2. Verificar a propriedade (ficheiro HTML ou meta tag, como acima).
3. Rodar a Site Audit (créditos gratuitos por projeto/mês) e corrigir os
   erros apontados.
4. Acompanhar backlinks e palavras-chave visíveis no painel gratuito.
5. Não usar para espionar concorrentes no plano grátis — ele só cobre
   sites que você verifica.

## 5 pautas de matéria (título SEO + palavra-chave + intenção)

Aprovação de Fábio antes de escrever qualquer uma. Nenhuma publica sem
revisão dele, com o selo do portal no rodapé.

1. **"Mitologia grega: deuses ctônicos, Hades, Perséfone e Hécate"**
   — palavra-chave: mitologia grega — intenção: informacional.
2. **"Grimórios: o que são, Clavícula de Salomão, Lemegeton e Picatrix"**
   — palavra-chave: grimórios — intenção: informacional.
3. **"Mitos sumérios: Gilgamés, Inanna e a descida ao mundo dos mortos"**
   — palavra-chave: mitos sumérios — intenção: informacional.
4. **"Mitologia nórdica: Ragnarök, Odin, Thor e os Nove Mundos"**
   — palavra-chave: mitologia nórdica — intenção: informacional.
5. **"Papiros mágicos gregos: o que são as defixiones e os PGM"**
   — palavra-chave: papiros mágicos gregos — intenção: informacional.

## Depois (um de cada vez, com aprovação)

1. Uma página por seção/mitologia, com URL própria, título e H1 próprios
   — é o que destrava o SEO de verdade (hoje é uma página única).
2. `og:image` real (imagem do portal hospedada em `assets/`), não `data:`.
3. Imagens do acervo como arquivos otimizados em `assets/`, com `alt`
   descritivo e nomes de ficheiro em português.
4. Pagefind (busca estática) quando houver acervo de matérias.
5. Revisitar as palavras-chave com os dados reais do Search Console
   (30–60 dias após a indexação) e ajustar títulos conforme as consultas
   que de fato trazem impressões.

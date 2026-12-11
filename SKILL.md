# SKILL.md — Auditoria do Portal Tradições Ocultas (GitHub)

Data: 2026-12-11. Uso: Arena Agent, LiberClaw (teste), OpenHands (cobertura) e Action de validação. Nada publica sem revisão/aprovação de Fábio, editor-chefe.

## Escopo
- Repo público Tradições Ocultas, só material público. Lore do Livro Mágico / Átaphos / Nekydaímones nunca entra aqui, exceto capa e "em breve" já decididos.
- Auditar PRs, commits e arquivos de texto/HTML/Markdown/JSON do portal.

## Regras duras (bloqueiam)
1. Sem segredo em arquivo: chave, token, senha, `fc-`, `gsk_`, `sk-`, Bearer.
2. Sem lore privado: nomes, cenas, prompts e fichas do Livro fora da capa.
3. Sem marca d'água em material de terceiros; selo do portal só no rodapé/material exclusivo.
4. Sem cargo inventado (Escriba, IA chefe). Equipe só com nomes e cargos reais.
5. Sem link quebrado, sem fonte sem crédito, sem livro com direitos autorais como domínio público.
6. Sem texto de bastidor no portal (regras, cotas, nomes de IA, fluxo interno).

## Checagem de conteúdo
- Título, H1 único, meta description 120–160 caracteres, OG/Twitter, JSON-LD.
- Links internos e externos respondem; YouTube/Spotify são embeds, não arquivos.
- Imagens com alt descritivo, otimizadas, nunca base64 pesado em novo acervo.
- Classificação de cada item: Histórico / Do Livro / Misto. Sem classificação, volta.
- Português pt-BR, grego transliterado conferido; sem anacronismo fora do marcado como Do Livro.

## Checagem de código
- HTML parseia, sem IDs duplicados, sem `<h1>` duplicado, sitemap válido.
- JSON leve válido, sem campo inventado, sem caminho que não existe.
- `.github/workflows/validar.yml` roda em todo push/PR.

## Veredito
- APROVADO: pode seguir para Fábio.
- AJUSTAR: lista exata do que mudar, arquivo e linha.
- BLOQUEADO: segredo, lore privado ou direito autoral. Não comenta o conteúdo, só o bloqueio.

## Saída
Comentar no PR com veredito, lista de achados por arquivo/linha e nada mais.

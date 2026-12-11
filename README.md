# Tradições Ocultas — portal (GitHub Pages)

Site estático do portal Tradições Ocultas, espelho do portal atual, pronto para
publicação no repositório público. Sem lore privado, sem segredos: só material
público. O lore do Livro Mágico fica no Notion / repositório privado, nunca aqui.

## Arquivos
- `index.html` — portal completo (abas, players YouTube/Spotify, selo no rodapé)
- `robots.txt`, `sitemap.xml` — SEO (trocar `SEU-ENDERECO-FINAL` ao publicar)
- `.nojekyll` — publica os arquivos como estão, sem processamento Jekyll
- `.github/workflows/validar.yml` — esteira de validação a cada push/PR

## Publicar (quando Fábio aprovar a rota)
1. Subir estes arquivos para a raiz (`main`) do repositório público Tradições Ocultas.
2. No GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main / (root) → Save**.
3. Aguardar o deploy e abrir o endereço gerado (`https://<usuario>.github.io/<repo>/`).
4. Trocar `SEU-ENDERECO-FINAL` em `sitemap.xml`/`robots.txt` e adicionar
   `og:url`, `canonical` e `og:image` no `index.html` com o endereço final.
5. Conferir aba por aba, players e rodapé. Só então trocar o link nas redes sociais.
   O portal no Muse continua oficial até essa conferência.

## Esteira / profissionalização
- Validação automática (estrutura, título/OG, varredura de segredos) no workflow acima.
- Próximos passos, um de cada vez e com aprovação: JSON leve de matérias validado
  por Action, busca Pagefind quando houver acervo, domínio próprio.
- Chaves de IA (Groq, OpenRouter, Gemini) só em **Settings → Secrets and variables
  → Actions**, nunca em arquivo do repositório, nem privado.
- Nada publica sem revisão/aprovação de Fábio, editor-chefe. Material publicado
  leva o selo do portal no rodapé; marca d'água só em material exclusivo do portal.

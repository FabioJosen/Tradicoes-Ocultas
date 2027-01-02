# E-book Tessália — banco de refinamento

Estrutura profissional de produção do e-book **Tessália** (Editora e
Produtora Tradições Ocultas), sem exposição do manuscrito.

> **Regra de ouro:** este repositório é público. O manuscrito integral,
> capítulos reais, lore privado e imagens não aprovadas **nunca** entram
> aqui. Só entram estrutura, modelo de capítulo, metadados, scripts,
> estilos e documentação de fluxo. O texto real vive fora do GitHub
> público (Notion Laboratório / Drive da editora) e só é montado
> localmente ou em artefato temporário de veredito, após aprovação.

Nota de acervo: `livros/README.md` reserva `livros/` a obras de domínio
público ou licença aberta de terceiros. Esta pasta é a exceção de obra
própria da editora, apenas como banco de produção; nenhum texto da obra
é publicado aqui. A redação final dessa exceção depende de veredito de
Fábio no PR que introduz esta estrutura.


Portal da editora: [Tradições Ocultas](https://fabiojosen.github.io/Tradicoes-Ocultas/)

## Estrutura

```text
livros/tessalia/
├── metadata.yaml          # metadados Pandoc/EPUB (título, autor, língua)
├── manuscript/
│   ├── capitulos/         # só o modelo; capítulos reais ficam fora
│   └── privado/           # ignorado pelo Git (ver .gitignore)
├── styles/epub.css        # folha de estilo EPUB/PDF
├── scripts/
│   ├── build.sh           # Pandoc: EPUB3 + PDF (rascunho de veredito)
│   ├── audit_local.py     # auditoria estrutural e anti-vício de IA
│   ├── languagetool_check.py
│   └── auditoria_gemini.py  # agente externo, só rascunho público
├── docs/                  # fluxo de veredito, portal, agentes, checklist
├── .vale.ini + .vale/styles/Tessalia/   # Vale anti-vício de IA
└── .gitignore             # bloqueia privado/, dist/, *.epub, *.pdf
```

## Como gerar o rascunho de veredito

Local (com Pandoc instalado):

```bash
bash livros/tessalia/scripts/build.sh
```

No GitHub: workflow **E-book Tessália — build e auditoria**
(`.github/workflows/ebook-tessalia.yml`) roda em PR/push que toque esta
pasta e entrega EPUB3, PDF e relatórios como **artefato temporário**
(14 dias), nunca como Release nem página pública.

## Estado

- [x] Estrutura, metadados, modelo de capítulo
- [x] Build Pandoc EPUB3/PDF + EPUBCheck em Actions
- [x] Vale, markdownlint, lychee, LanguageTool em Actions
- [ ] Capítulos reais (fora deste repo, até veredito)
- [ ] Capa aprovada em zoom e ISBN/identificador definitivo
- [ ] Publicação (só com aprovação explícita de Fábio)

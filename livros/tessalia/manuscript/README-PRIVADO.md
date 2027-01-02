# Manuscrito — onde o texto real vive

O texto integral da Tessália **não** fica neste repositório público.

- Fonte de trabalho: Notion (Laboratório) e Drive da editora.
- Montagem local: copiar os capítulos aprovados para
  `manuscript/privado/` (ignorado pelo Git) só na máquina de produção,
  gerar o artefato de veredito e apagar a cópia local ao terminar.
- Em Actions, o build usa apenas o modelo de capítulo público; nenhum
  segredo carrega o manuscrito para o GitHub.
- Agentes externos (Gemini/Google AI Studio) recebem somente arquivos
  públicos desta pasta, nunca capítulos reais. Ver
  `docs/AGENTES-EXTERNOS.md`.

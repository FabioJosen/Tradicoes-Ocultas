# Agentes externos auditando — só rascunho

| Agente | Rota | Entrada permitida | Saída |
| --- | --- | --- | --- |
| Gemini (Google AI Studio) | workflow `ebook-tessalia-auditoria-externa.yml`, secret `GEMINI_API_KEY` já usado por `auditoria-tessalia.yml` | allowlist pública (`scripts/auditoria_gemini.py`) | artefato `veredito-externo.md` |
| Groq (reserva) | workflow existente `auditoria-tessalia.yml` | recorte público | artefato de veredito |
| LanguageTool | local em Actions (Java + pacote), sem API externa | arquivos públicos | relatório em artefato |
| Vale / markdownlint / lychee / EPUBCheck | Actions, ferramentas locais | repo público | log + artefato |

Regras: nenhum agente externo recebe manuscrito, lore privado ou
imagem não aprovada; nenhuma saída externa commita, comenta em PR,
publica ou canoniza; toda sugestão entra EM ANÁLISE até veredito.
Crédito pago não é autorizado: só cota gratuita já configurada.

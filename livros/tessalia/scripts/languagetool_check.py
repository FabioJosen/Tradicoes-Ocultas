#!/usr/bin/env python3
"""LanguageTool local (sem enviar texto a serviço externo).

Requer: pip install language-tool-python + Java. Checa só arquivos
públicos (modelo + docs). Relatório em dist/languagetool.md.
Uso em Actions como job de relatório (não bloqueia o build).
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
try:
    import language_tool_python
except ImportError:
    print("language-tool-python ausente; relatório pulado."); sys.exit(0)
tool = language_tool_python.LanguageTool("pt-BR")
linhas = ["# LanguageTool (pt-BR) — relatório de rascunho", ""]
for md in sorted(ROOT.rglob("*.md")):
    if "privado" in md.parts: continue
    matches = tool.check(md.read_text(encoding="utf-8"))
    linhas.append(f"## {md.relative_to(ROOT)} — {len(matches)} apontamento(s)")
    for m in matches[:20]:
        linhas.append(f"- [{m.ruleId}] {m.message} :: {m.context[:90]}")
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist/languagetool.md").write_text("\n".join(linhas), encoding="utf-8")
print("\n".join(linhas[:40]))

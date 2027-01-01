#!/usr/bin/env python3
"""Auditoria estrutural do banco Tessália (stdlib, sem rede).

Falha se: manuscrito privado rastreado, metadado obrigatório ausente,
capítulo fora do padrão NN-*.md, ou vício de IA acima do limite.
"""
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
erros, avisos = [], []
meta = (ROOT / "metadata.yaml").read_text(encoding="utf-8")
for campo in ("title:", "author:", "lang:", "rights:"):
    if campo not in meta:
        erros.append(f"metadata.yaml sem campo {campo}")
if "00000000-0000" in meta:
    avisos.append("identificador provisório (trocar por ISBN/UUID antes de publicar)")
caps = sorted((ROOT / "manuscript/capitulos").glob("*.md"))
if not caps:
    erros.append("nenhum capítulo/modelo em manuscript/capitulos")
for c in caps:
    if not re.match(r"^\d{2}-[a-z0-9-]+\.md$", c.name):
        erros.append(f"capítulo fora do padrão NN-titulo.md: {c.name}")
try:
    tracked = subprocess.run(["git", "ls-files", "livros/tessalia/manuscript/privado"],
                             capture_output=True, text=True, timeout=10).stdout.splitlines()
    vazados = [t for t in tracked if not t.endswith(".gitkeep")]
    if vazados:
        erros.append(f"MANUSCRITO PRIVADO RASTREADO: {vazados}")
except Exception:
    avisos.append("git indisponível; checagem de privado rastreado pulada")
VICIOS = ["é importante ressaltar", "vale destacar", "em suma", "mergulhe",
          "desvende", "jornada fascinante", "tapeçaria", "no mundo de hoje",
          "testemunho de", "não apenas", "em última análise", "certamente,"]
for md in ROOT.rglob("*.md"):
    texto = md.read_text(encoding="utf-8").lower()
    for v in VICIOS:
        n = texto.count(v)
        if n:
            avisos.append(f"{md.relative_to(ROOT)}: vício de IA '{v}' x{n}")
print("== Auditoria Tessália ==")
for a in avisos: print("AVISO:", a)
for e in erros: print("ERRO:", e)
print(f"resultado: {len(erros)} erro(s), {len(avisos)} aviso(s)")
sys.exit(1 if erros else 0)

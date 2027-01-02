#!/usr/bin/env python3
"""Auditoria externa Gemini (Google AI Studio) — SÓ rascunho público.

Allowlist fixa de arquivos públicos; manuscrito privado é recusado por
construção. Saída: dist/veredito-externo.md (artefato, sem commit,
sem comentário, sem publicação). Requer GEMINI_API_KEY (secret).
"""
import json, os, pathlib, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
ALLOW = ["README.md", "metadata.yaml",
         "manuscript/capitulos/00-modelo-capitulo.md",
         "docs/FLUXO-VEREDITO.md", "docs/CHECKLIST-PUBLICACAO.md"]
key = os.environ.get("GEMINI_API_KEY", "")
if not key:
    print("GEMINI_API_KEY ausente; auditoria externa pulada."); sys.exit(0)
trechos = []
for rel in ALLOW:
    p = ROOT / rel
    assert "privado" not in p.parts
    trechos.append(f"### {rel}\n{p.read_text(encoding='utf-8')[:6000]}")
prompt = ("Você é auditor editorial externo em modo rascunho. Aponte "
          "inconsistências estruturais, vícios de linguagem de IA e riscos "
          "de publicação nos arquivos públicos abaixo. Não invente texto "
          "da obra; o manuscrito não foi enviado. Responda em português, "
          "em lista curta de achados com severidade.\n\n" + "\n\n".join(trechos))
body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
req = urllib.request.Request(
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-2.0-flash:generateContent",
    data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
with urllib.request.urlopen(req, timeout=120) as r:
    data = json.load(r)
texto = data["candidates"][0]["content"]["parts"][0]["text"]
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist/veredito-externo.md").write_text(
    "# Veredito externo (Gemini) — rascunho, sem cânone\n\n" + texto, encoding="utf-8")
print(texto[:3000])

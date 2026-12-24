#!/usr/bin/env python3
"""Testes em seco: sem rede, sem chave, sem cota."""
import hashlib, hmac, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
os.environ.pop("GEMINI_API_KEY", None)
os.environ.pop("CTONIA_SEND", None)
import app

falhas = []
def check(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

# Sem fonte, assinatura exata, zero modelo
r = app.gerar_resposta("qual o segredo do universo?")
check("sem fonte", "Não encontrei fonte confiável para responder." in r and r.endswith(app.ASSINATURA))

# Com fonte e sem chave: devolve a passagem do acervo, sem inventar
r = app.gerar_resposta("Quem fez as imagens de Hécate Epipyrgidia?")
check("acervo Pausanias", "Pausânias 2.30.2" in r and r.endswith(app.ASSINATURA))

# Evento normal vira rascunho, não enviado
ev = {"sender": {"id": "123"}, "message": {"mid": "m1", "text": "fala da Hécate Enodia"}}
d = app.processar_evento(ev)
check("rascunho criado", bool(d) and d["enviado"] is False)

# Dedup, echo e anti-loop
check("dedup", app.processar_evento(ev) is None)
check("echo ignorado", app.processar_evento(
    {"sender": {"id": "1"}, "message": {"mid": "m2", "text": "oi", "is_echo": True}}) is None)
check("anti-loop", app.processar_evento(
    {"sender": {"id": "1"}, "message": {"mid": "m3", "text": app.ASSINATURA}}) is None)

# Assinatura do webhook
os.environ["META_APP_SECRET"] = "segredo-de-teste"
corpo = b'{"entry":[]}'
boa = "sha256=" + hmac.new(b"segredo-de-teste", corpo, hashlib.sha256).hexdigest()
check("assinatura valida", app.assinatura_valida(corpo, boa))
check("assinatura falsa recusada", not app.assinatura_valida(corpo, "sha256=00"))
del os.environ["META_APP_SECRET"]

print("RESULTADO:", "todos passaram" if not falhas else f"falhas={falhas}")
sys.exit(1 if falhas else 0)

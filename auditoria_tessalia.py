#!/usr/bin/env python3
"""Auditoria cruzada Tessalia bloco 1 — Action, sem publicar.

Quem escreveu nao audita. Auditor principal: Gemini Flash-Lite.
Reserva: Groq (pos-403, prioridade baixa). Recorte publico apenas:
pacote de afirmacoes + fontes publicas; o rascunho integral NAO entra
neste repositorio publico antes da aprovacao de Fabio.
Veredito vai para log e artefato da Action; nada e postado/commitado.
aprovado_editor continua sendo decisao exclusiva de Fabio; sem PDF.
Chaves so em Secrets/variaveis de ambiente, nunca no codigo/log.
"""
import json, os, re, sys, urllib.error, urllib.request
from pathlib import Path

ASSINATURA = "🜃 Ctônia — Todos os direitos reservados 2026"
SAIDA = Path("veredito-auditoria-tessalia-bloco1.md")

PACOTE = """
BLOCO AUDITADO: Tessalia, Bloco 1 — O Nome Antes do Marmore (rascunho corrigido,
aprovado_editor=0). Auditoria das afirmacoes factuais e das 5 correcoes da
auditoria anterior. Nao invente fonte fora deste pacote.

FONTES PUBLICAS DO PACOTE:
F1 Historico: Pausanias, Descricao da Grecia 2.30.2 — Alcamenes fez as
primeiras imagens de Hecate ligadas umas as outras, chamadas pelos atenienses
de Epipyrgidia, junto ao templo de Nike Aptera em Atenas.
F2 Historico com limite: moedas de Feras (BMC 22; HGC 565), exemplar British
Museum 1920,0805.144, 404-369 a.C. — figura feminina sentada de lado sobre
cavalo em trote a esquerda, uma tocha em cada mao, SEM nome/legenda gravado.
Identificacao com Enodia apoia-se em culto local de Feras e iconografia da
portadora de tochas, nao em assinatura.
F3 Misto (sintese academica registrada): Enodia como potencia tessalia das
vias/portas/cruzamentos, ligada a Feras; identificacoes posteriores com
Hecate, Artemis ou Persefone conforme regiao/autor, sem retroprojecao.
F4 Do Livro: nenhuma afirmacao de lore no bloco; tom segue diapasao de estilo.

AFIRMACOES DO BLOCO CORRIGIDO A CONFERIR:
A1 Abertura: marmore de Atenas, tres corpos junto a acropole; nas moedas de
Feras ela aparece a cavalo com tocha erguida, sem nome gravado; e o culto
local que a chama Enodia.
A2 Pausanias 2.30.2 citado como F1, grafia Epipyrgidia.
A3 'Senhora das vias, portas e cruzamentos' marcada explicitamente como
leitura Mista, nao frase de Pausanias.
A4 Moeda descrita em trote (nao galope), sentada de lado, tocha em cada mao;
limite da identificacao declarado.
A5 Nao ha afirmacao de que a moeda de Feras antecede Alcamenes; Atenas e
Feras sao duas respostas gregas, sem linha reta de invencao/copia.
A6 Enodia nao e apelido de Hecate; nome tessalio depois identificado com
Hecate/Artemis/Persefone; fusao tratada em bloco posterior, sem ler para tras.
A7 Notas finais classificam Historico / Misto / Do Livro e assinatura exata.

CORRECOES ANTERIORES QUE DEVEM ESTAR APLICADAS:
C1 abertura nao implica nome na moeda; C2 Epipyrgidia; C3 sem anterioridade
a Alcamenes; C4 trote; C5 senhora das vias com fonte/classe Mista.
"""

SYSTEM = """Voce e auditor independente de fontes de um e-book de mitologia grega.
Quem escreveu nao audita; voce nao reescreve o bloco, so audita.
Use SOMENTE o pacote fornecido; fora dele, declare lacuna, nunca complete
citacao por memoria. Classifique cada problema como Historico, Misto ou
Do Livro. Seja seco e pontual.
Responda em portugues, neste formato exato:
VEREDITO: APROVADO_AUDITORIA ou REPROVADO_AUDITORIA
CORRECOES_C1_C5: uma linha por item, OK ou FALHA com motivo curto
DESVIOS: lista numerada de afirmacoes sem suporte no pacote, ou 'nenhum'
LACUNAS_DE_FONTE: lista, ou 'nenhuma'
OBSERVACAO: uma frase; aprovado_editor e PDF dependem de Fabio, nao de voce.
Nao aprove publicacao. Nao inclua assinatura."""

def limpar(v):
    return (v or "").strip().strip('"').strip("'").strip()

def post_json(url, payload, headers, timeout=60):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def resumo_erro(provedor, e):
    if isinstance(e, urllib.error.HTTPError):
        codigo = ""
        try:
            corpo = json.loads(e.read().decode("utf-8", "ignore"))
            erro = corpo.get("error", {}) if isinstance(corpo, dict) else {}
            codigo = str(erro.get("code") or erro.get("status") or "")[:60]
        except Exception:
            pass
        classe = {400: "pedido/modelo", 401: "chave recusada",
                  403: "chave/permissao", 404: "modelo/endereco",
                  429: "cota/limite"}.get(e.code, "http")
        msg = f"[AUDITOR] {provedor} falhou: HTTP {e.code} ({classe})"
        if codigo:
            msg += f" codigo={codigo}"
        print(msg)
        return msg
    msg = f"[AUDITOR] {provedor} falhou: {type(e).__name__}"
    print(msg)
    return msg

def chamar_gemini(key):
    d = post_json(
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemini-3.5-flash-lite:generateContent",
        {"systemInstruction": {"parts": [{"text": SYSTEM}]},
         "contents": [{"role": "user", "parts": [{"text": PACOTE}]}],
         "generationConfig": {"temperature": 0.1, "maxOutputTokens": 1600}},
        {"x-goog-api-key": key}, timeout=60)
    return d["candidates"][0]["content"]["parts"][0]["text"].strip()

def chamar_groq(key):
    d = post_json("https://api.groq.com/openai/v1/chat/completions",
        {"model": "openai/gpt-oss-20b",
         "messages": [{"role": "system", "content": SYSTEM},
                      {"role": "user", "content": PACOTE}],
         "temperature": 0.1, "max_tokens": 1600},
        {"Authorization": f"Bearer {key}"}, timeout=60)
    return d["choices"][0]["message"]["content"].strip()

def main():
    gemini_key = limpar(os.getenv("GEMINI_API_KEY", ""))
    groq_key = limpar(os.getenv("GROQ_API_KEY", ""))
    erros, auditor, veredito = [], "", ""
    # Principal: Gemini Flash-Lite (provado na Ctonia). Reserva: Groq pos-403.
    if gemini_key:
        try:
            veredito, auditor = chamar_gemini(gemini_key), "Gemini Flash-Lite (principal)"
        except Exception as e:
            erros.append(resumo_erro("Gemini", e))
    else:
        erros.append("[AUDITOR] Gemini sem chave no ambiente")
    if not veredito and groq_key:
        print("[AUDITOR] fallback Groq (reserva pos-403)")
        try:
            veredito, auditor = chamar_groq(groq_key), "Groq gpt-oss-20b (reserva)"
        except Exception as e:
            erros.append(resumo_erro("Groq", e))
    if not veredito:
        texto = ("VEREDITO: SEM_AUDITOR_DISPONIVEL\n"
                 "Bloco permanece rascunho, aprovado_editor=0, sem PDF.\n"
                 + "\n".join(erros))
        SAIDA.write_text(texto + "\n\n" + ASSINATURA + "\n", encoding="utf-8")
        print(texto)
        return 1
    # Trava: veredito precisa trazer o marcador; senao nao vale como auditoria.
    if not re.search(r"VEREDITO:\s*(APROVADO_AUDITORIA|REPROVADO_AUDITORIA)", veredito):
        veredito = "VEREDITO: REPROVADO_AUDITORIA\n(marcador ausente na saida do auditor)\n" + veredito
    texto = f"Auditor: {auditor}\nErros previos: {erros or 'nenhum'}\n\n{veredito}"
    SAIDA.write_text(texto + "\n\n" + ASSINATURA + "\n", encoding="utf-8")
    print("=== VEREDITO AUDITORIA TESSALIA BLOCO 1 (nao publicado) ===")
    print(texto)
    print("=== FIM DO VEREDITO ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())

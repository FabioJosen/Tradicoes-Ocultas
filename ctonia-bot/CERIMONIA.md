# Cerimônia Ctônia Instagram + Render — cliques de Fábio (autorizada 2026-12-14)

Regras: sem cartão no Render; chaves só nos painéis, nunca no chat/código;
envio desligado (CTONIA_SEND=0) até teste com testador e aprovação de Fábio.

## Ordem exata

### 1. Render (casa do bot)
- Abrir https://dashboard.render.com/login-next e entrar (GitHub ou Google).
- New + → Web Service → conectar GitHub → repo FabioJosen/Tradicoes-Ocultas.
- Root Directory: ctonia-bot · Runtime: Python · Plan: Free.
- Build Command: true · Start Command: python3 app.py
- NÃO cadastrar cartão. Se pedir pagamento, parar e avisar Eirene.
- Em Environment, adicionar (valores só aqui):
  GEMINI_API_KEY (chave nova do Google AI Studio),
  IG_VERIFY_TOKEN (frase inventada por Fábio, guardar),
  META_APP_SECRET (vem do passo 2; pode voltar e colar depois),
  INTAKE_TOKEN (frase inventada, guardar),
  CTONIA_SEND=0, GEMINI_MODEL=gemini-3.5-flash-lite.
  IG_ACCESS_TOKEN ainda NÃO.
- Deploy. Abrir https://<servico>.onrender.com/health → deve responder ok.
  (Free dorme ~15 min; primeira abertura pode levar ~1 min.)

### 2. Meta (app de mensagens)
- Abrir https://developers.facebook.com/apps/ logado como dono.
- Create App → caso de uso de mensagens/Instagram → nome: Ctonia Tradicoes Ocultas.
- Adicionar produto Instagram → configurar mensagens da conta @tradicoes.ocultas
  (conta profissional; em Instagram: Configurações → Mensagens → permitir acesso).
- Webhook: Callback URL https://<servico>.onrender.com/webhook/instagram
  Verify Token = mesmo IG_VERIFY_TOKEN do Render. Assinar campo messages.
- Copiar App Secret → colar no Render como META_APP_SECRET → redeploy.
- Permissão instagram_business_manage_messages: pedir no App Review com
  vídeo demonstrando DM de teste. Sem aprovação, só testadores do app.

### 3. Teste fechado
- Adicionar Fábio como testador no app Meta.
- DM de teste para @tradicoes.ocultas: "Quem fez as imagens Epipyrgidia?"
- Conferir log no Render: rascunho criado, nada enviado (CTONIA_SEND=0).
- Só depois, com Fábio aprovando: gerar IG_ACCESS_TOKEN no painel Meta,
  colar no Render, CTONIA_SEND=1, redeploy, repetir teste.

### 4. Melinoë (@fabio.josen)
- Abrir conversa, tocar no perfil, procurar Editar. Sem botão = rota fechada
  pela Meta; não insistir. Foto candidata da Ctônia aguarda aprovação.

## Links diretos
- Render login: https://dashboard.render.com/login-next
- Meta apps: https://developers.facebook.com/apps/
- Google AI Studio chaves: https://aistudio.google.com/apikey
- Repo: https://github.com/FabioJosen/Tradicoes-Ocultas

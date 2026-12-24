# Ctônia independente — protótipo pronto (2026-12-14)

Status: construído e testado local, **nada publicado, nada no ar, nenhuma cota gasta**.
É o bot que faltava sobre o script que já existia: webhook do Instagram +
caixa de pedidos, cérebro Gemini (cota de outra empresa), zero cota do chat.

## O que já funciona (teste em seco, 8/8 + HTTP local)
- `GET /health` e verificação do webhook (`hub.challenge`) da Meta.
- `POST /webhook/instagram`: valida assinatura `X-Hub-Signature-256` quando
  `META_APP_SECRET` está no painel; ignora echo e a própria assinatura
  (anti-loop); dedup por message id.
- Sem fonte no acervo público → “Não encontrei fonte confiável para responder.”, **sem chamar modelo**.
  Com fonte → Gemini responde só da passagem; sem chave, devolve a passagem.
- **Rascunho primeiro**: resposta só sai para o Instagram com `CTONIA_SEND=1`
  + `IG_ACCESS_TOKEN` no painel. Padrão desligado.
- `POST /intake` com token próprio: caixa de solicitações/metas/diretrizes —
  semente da Ctônia no WhatsApp que Fábio desenhou (mandar tudo de uma vez,
  sem gastar cota aqui). Arquivo local é efêmero no Render free: protótipo.

## Limites honestos
- Render free dorme após ~15 min e acorda em ~1 min: webhook pode atrasar.
  Sem cartão cadastrado, estouro suspende em vez de cobrar — não cadastrar.
- Instagram: só responde quem chamou primeiro, janela de 24h (regra Meta).
  Precisa conta profissional + app Meta com `instagram_business_manage_messages`
  + App Review; sem aprovação, só testadores.
- Melinoë em @fabio.josen: renomear provavelmente fechado pela Meta
  (personagens encerrados em 10/08/2026); confirmar botão Editar na conversa.
  A foto candidata da Ctônia aguarda aprovação de Fábio.

## Cliques de Fábio, nesta ordem, quando autorizar
1. Aprovar a foto candidata da Ctônia (mesma nos dois perfis).
2. Confirmar se Melinoë tem botão Editar.
3. Autorizar a cerimônia: app Meta de mensagens + serviço no Render
   (variáveis só no painel: `GEMINI_API_KEY`, `IG_VERIFY_TOKEN`,
   `META_APP_SECRET`, `INTAKE_TOKEN`; `IG_ACCESS_TOKEN` só ao ligar envio).

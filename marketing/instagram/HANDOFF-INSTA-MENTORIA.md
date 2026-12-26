# Instagram da Mentoria — handoff completo (atualizado 02/12/2026)

Documento de passagem para o chat responsável SÓ pelo Instagram da mentoria (@fabriciomoura.mentoria).
Leia inteiro antes de agir. Atualize este arquivo a cada marco (post publicado, decisão do Fabricio, mudança de estilo).

## 1. Conta, público e objetivo

- Conta: **@fabriciomoura.mentoria** — nome "Fabricio Moura | Mentoria Fitness", ~14,4k seguidores.
- A conta principal **@fabriciomourateam** (consultoria) é OUTRA: posta pelo mLabs, separada. **Não mexer nela.**
- Público: treinador e nutricionista que **já atende** e quer escalar a consultoria online.
- Objetivo do conteúdo: educação e audiência (estrutura de uma boa consultoria online, mentalidade de empresário).
  Os carrosséis educativos NÃO vendem a mentoria no corpo; o CTA padrão vai no final/legenda.
- Produto: Mentoria 12 meses, **Método C.E.O.** (Clareza, Estrutura, Operação). Venda por call com closer (Guilherme).
  Preço normal R$ 12.000 (12x 1.200); oferta na call R$ 8.000 Pix ou 12x R$ 800; garantia incondicional de 7 dias.

## 2. Regras de conteúdo (obrigatórias)

- Tratar por **"você"** (nunca "tu"/"teu"). **Sem travessão** (—). **Sem a estrutura "não é X, é Y"**.
- Falar **"aluno"**, não "paciente".
- Sem promessa de faturamento pro seguidor ("você vai faturar X"). O Fabricio se preocupa com os alunos da consultoria
  vendo faturamento: evitar números de renda; prova de autoridade OK com moderação (+2 mil transformações, +200 alunos ativos).
- Nome sempre **"Fabricio"** (sem acento). Nunca citar mentorias de terceiros mapeadas (NSF, Córtex etc.).
- CTA padrão: "Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio."
  Hashtags: #consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital
- **Antes de publicar, SEMPRE mostrar slides + legenda pro Fabricio aprovar.** Nada vai pro ar sem ok dele.
- Fatos da história dele que você não sabe: perguntar, não inventar.

## 3. Estilo visual aprovado ("glassflow")

- Gerador: `marketing/instagram/business/gen.py` + conteúdo em `posts.py` (dict POSTS: caption + 8 slides).
  Markup: `**negrito**`, `[[laranja]]`. Tipos de slide: cover, stmt, red (bloco laranja), dark (bloco creme), final.
  Campos opcionais: photo, phstyle (CSS extra da foto da capa), nw, hs/bs/bigs (tamanhos).
- Gerar: `cd marketing/instagram/business && python3 gen.py glassflow <slug>` → `<slug>-glassflow/index.html`
  (panorama 8640×1350 = 8 slides 1080×1350). Render: script Playwright que espera `document.body.dataset.ready==='1'`
  e recorta `slide-0N.png` + `pano.png` (ver commits anteriores; é ~10 linhas de node com `chromium.launch()`).
- Visual: fundo escuro âmbar, vidro (glass), títulos **Anton em CAIXA ALTA**, destaque em gradiente laranja,
  slides **emendados** (painel contínuo ao arrastar), linha/gráfico contínuo atravessando os 8 slides com legendas
  por tema (`FLOWTXT` no gen.py: título, antes, depois, fim, 4 marcos), slide 4 em **bloco laranja** e slide 6 em
  **bloco creme**, com **cortes retos** na borda da página e um fio de luz suave na divisão.
- Capa: foto do Fabricio com escurecimento **em tom PRETO** (não alaranjado), um pouco clara (decisão 25/11).
- Fotos em `business/fotos/` (palco-tijolo, retrato, palco-microfone, trofeus-edit = placas com valores BORRADOS e
  pele suavizada; `retouch-trofeus.py` refaz o tratamento). As originais em alta ele mandou no chat; peça mais se precisar.
  Não usar foto com logo de terceiros (ex.: painel "Mansão Chronos").

## 3b. Estilo novo em teste (03/12)
- Glassflow/hybrid escuro: Fabricio achou carregado. Caminho atual: **estilo LEVE + recursos disruptivos** (ver DESIGN.md,
  seção final). Protótipo do "Sua hora" em `business/c04-hora-real-proto` (gerado por `proto_hora.py`), aguardando ok.
- Pedido dele: manter ideias assim (texto atravessando slide, objetos reais, anotações à mão, slide-pergunta, Notas, linha
  que muda de forma) nos próximos posts. Ideia 4 (foto recortada atrás do título) foi descartada.
- Destaques: só SOBRE, MÉTODO e COMO FUNCIONA (`business/destaques.py`). SOBRE e MÉTODO entregues pra postar;
  COMO FUNCIONA aguarda confirmação das ferramentas e do MyShape. Pendente confirmar "entre um plantão e outro" (SOBRE 02).
- Reels: ele quer 2+ posts/dia (carrossel 19h + reels). Usa avatar HeyGen "Eu" (look digital_twin 3511a199...). Teste
  formato comparação (açaí) feito e montado com ffmpeg; voz mais animada = pontuação com !, speed 1.1, expressiveness alta.

## 3c. Fila encontrada no ViralOS em 03/12 (não criada por este chat)
- 3 carrosséis agendados em 02/12 17h UTC por outro processo/chat (estilo escuro com foto + bloco laranja):
  02/12 "Plano mensal é um convite pra desistir" = **failed** (Meta 190: token inválido, sessão invalidada por troca de senha/segurança);
  03/12 19h "Responder na hora não é atendimento premium. É falta de processo." (pending; quebra a regra "não é X, é Y");
  04/12 19h "Feedback diferente pra cada aluno não escala." (pending).
- Enquanto o token não for renovado no ViralOS, tudo que vencer vai falhar. Pedir pro Fabricio reconectar a conta.

## 3d. Decisões de 03/12
- Ritmo: **2 posts/dia** (carrossel 19h + reels 12h); quando houver reels HeyGen, até 3/dia.
- **Regra do Fabricio: o reels animado de um carrossel só vai ao ar 1 semana (7+ dias) depois do carrossel**, pra não repetir em cima.
  Slot das 12h: reels de carrosséis publicados há 7+ dias (ex.: "Sua hora" saiu 23/11; c09 → a partir de 10/12; c10 → a partir de 11/12).
- Capas: alternar 3 modelos: A tipográfica (atual), B com foto ao lado do título (aguardando fotos novas do Fabricio), C objeto na capa.
- c10 "Check-in padrão" = #3 (`proto_check.py` → `c10-checkin/`), substitui o antigo de 04/12 após aprovação.
- Os 3 posts da fila (estilo escuro) serão refeitos no estilo leve. Feito: **c09 "Responder na hora" = A conta que ninguém faz #2**
  (`proto_whats.py` → `c09-whatsapp/`, legenda em `legenda.txt`, reels em `reel.mp4`; legenda sem "não é X, é Y").
  Gerador de reels genérico: `REEL_MOD=<modulo> python3 reel_hora.py && node render-reel.cjs <pasta>`.
- Vigia da fila: tarefa agendada `trig_01FbgaASdKx3eUws2VDvRX7e` (9h03, 12h03, 19h03 BRT, sessão nova, push):
  roda run-due, confere done+mediaId, avisa token caído e fila vazia. Não cria nem apaga agendamento.
- 03/12: c09 aprovado e agendado (2e77a91c, 03/12 19h); antigo f3010785 cancelado. Reconexão da conta: link
  `GET https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/connect?key=mentoria` devolve o link de login (vale 15 min; conferir se connectedAt mudou em `GET https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta`).
- 06/12: c10 (b6620ae3) e c11 (105195b6) falharam 04-05/12 com Meta 190 (token invalidado mesmo após reconexão de 03/12).
  Reagendados com as mesmas imagens/legenda: c10 = e29c0687 (06/12 19h), c11 = a99df248 (07/12 19h). Fabricio precisa reconectar.
- ViralOS: agendamento de **reels (vídeo)** ainda não confirmado no /api/ig-accounts (só carrossel de imagens conhecido).

## 3e. Calendário (pauta visível pro Fabricio)
- Página: https://claude.ai/artifact/UgiE43BwULCuXFZLqML3fv (fonte: `marketing/instagram/calendario-insta.html`,
  array `P` = [data, hora, formato, título, detalhe, status]). **Atualizar e republicar a cada mudança de pauta.**
- 03/12: 04/12 trocado (c10 = b6620ae3 agendado; a01d8754 cancelado).

## 3f. Fila e chats paralelos (03/12)
- Agendados no ViralOS: 03/12 #2 (2e77a91c), 04/12 #3 (b6620ae3), 05/12 #4 "Mês 2" (105195b6). Reels 12h vão manuais.
- Prontos: `c03-agenda-cheia-leve/` (reels 05/12 12h), reels do #4 (a partir de 12/12).
- Chats abertos a partir deste: "Guilherme: sócio da mentoria e horários de closer" (session_01YKKZ34MXsnTQ9PVEdHYfXx) e
  "Reels HeyGen da mentoria: roteiros 30-45s + montagem com slides" (session_01YKKZ33CRfQ5CLUZ9Pzo1Qm).

## 3g. 06/12
- 04/12 e 05/12 falharam (Meta 190 de novo). Fabricio reconectou 06/12 15h47 UTC. #3 e #4 reagendados (por outro chat) p/ 06 e 07/12 19h.
- ViralOS agora agenda reels (POST /schedule com `video` base64 + `cover`). Reels "Sua hora" publicado 06/12 (a73cd8f4, mediaId 18121581053048053);
  "Agenda cheia" agendado 07/12 12h (043dcdbf). Reels vão sem música (API não escolhe trilha).
- Calendário é editado também pelo chat de reels HeyGen (slot 9h, reels avatar): sempre ler a versão publicada antes de republicar.

## 3h. Reels em modo teste (decisão de 10/12)
- **Todo reels sai 2 vezes**: no horário cheio em **modo teste** (trial, só não seguidores, graduação MANUAL = nunca vai
  pro perfil sozinho) com **gancho diferente**, e **15 min depois** o post normal no perfil. Nada novo no HeyGen (custo):
  a variante troca só a capa/abertura. Animados: `VARIANT=variantes/<pasta>.json REEL_MOD=<mod> python3 reel_hora.py` e
  `REEL_NAME=reel-teste node render-reel.cjs <pasta>`. Avatar: overlay de gancho nos 3 primeiros s (ffmpeg) no MP4 do HeyGen.
- ViralOS (repo fabriciomourateam/vira-los, commit 88d911b, autorizado pelo Fabricio): POST /schedule aceita
  `trial:true` + `trialGraduation` (MANUAL|SS_PERFORMANCE) → manda `trial_params` pra Meta. Ainda não testado em produção
  (primeiro uso: 11/12 9h).
- Vigias: `trig_01FbgaASdKx3eUws2VDvRX7e` (9h03/12h03/19h03) e `trig_01EFmPBpbDhL9NJZxzUce4Bm` (9h18/12h18/19h18).
- Todo reels tem trilha de áudio (muda nos animados), senão a Meta pode travar o processamento.
- Ações externas (agendar/cancelar no ViralOS, criar tarefa) precisam de autorização escrita do Fabricio na conversa.

## 4. Publicação (ViralOS — NÃO usar mLabs/Metricool para esta conta)

- **Desde 25/12 a fila é pela porta do Supabase:** `https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta`. Mesmas rotas de antes; onde este
  documento diz `/api/ig-accounts/...`, use essa base. O acesso é automático nos chats do Fabricio (sem chave no pedido).
  O endereço antigo do ViralOS não aceita mais chamada direta.
- Agendar: `POST https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/mentoria/schedule`
  JSON `{ images: [base64 JPEG ×8], caption, scheduledFor: "2026-12-05T19:00:00-03:00" }`. Converter PNG→JPEG antes.
  Deu erro ou demorou? Confira a fila antes de repetir, pra não duplicar.
- Listar: `GET https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/schedules`. Cancelar: `DELETE https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/schedules/<id>`.
- Publicar o que venceu: ninguém chama; o robô `mentoria-fila` publica as duas contas a cada 15 min (9h03 às 23h48 BRT).
- **NUNCA usar `/api/instagram/*` nem `/api/platforms`** (são da conta principal).
- Rotina: horário padrão **19h BRT**. Falha na publicação vira aviso sozinha no mural do Gerente.
  Para trocar um post na fila: agenda o novo e depois DELETE no antigo (só se pending).

## 5. O que já foi publicado (série "estrutura de uma boa consultoria online")

| Dia | Post | Status |
|---|---|---|
| 19/11 | post de apresentação da mentoria | publicado |
| 20–23/11 | c01 estrutura, c02 hora, c03 agenda cheia, c04 hora real | publicados (c01–c04 ainda no estilo antigo claro/escuro) |
| 24/11 | c05 semana 1 (glassflow) | publicado |
| 25/11 | c06 renovação | publicado (2ª tentativa, 19h06 — 1ª falhou com erro 9007; pedir pro Fabricio checar duplicado) |
| 26/11 | c07 os 4 números | publicado |
| 27/11 | c08 bastidor das placas (autoridade + chama pra mentoria) | publicado |

Fila vazia desde 27/11. Próximos temas a propor (ainda não feitos): preço/ticket, retenção/jornada, conversão no
WhatsApp/call, captação por indicação, finanças (pró-labore, preço mínimo), rotina do dono; alternar educativo e
bastidor/prova. Sugerir ritmo e calendário pro Fabricio aprovar.

## 6. Outros materiais da mentoria (contexto, não são deste chat)

- Deck do closer no Canva "MENTORIA - APRESENTAÇÃO DE VENDA (CLOSER)" (design DAHbXnHymS8), 21 slides, Método C.E.O.
- `marketing/apresentacao-comercial/` (deck 15 slides + `resumo-guilherme.md`).
- Bio sugerida sem promessa de renda (ex.: "+200 alunos ativos no meu time"); handle @fabriciomoura.mentoria.
- Prospecção ativa por DM: a API da Meta não manda DM fria (só resposta em 24h ou 1 resposta privada a comentário).

## 7. Reels com avatar HeyGen (03/12, chat dos reels)
- Pasta `marketing/instagram/reels/`: temas em `TEMAS-AVATAR.md`, roteiros r02 a r05 aprovados (vídeo + legenda), cada um com
  `rXX-*/reel.mp4` (1080×1920, alta qualidade) e `rXX-*/montagem.html` (telas embutidas). Motor: `reels/render-montagem.cjs`.
- Look certo: "Eu" (camisa preta) `b79fd0826aa14c748ccca1b6a5b2ac57`; voz Professional FMTEAM. Geração pela API: ~26 créditos por ~40s.
- Calendário proposto: **9h reels avatar** (a cada 2 dias), 12h reels animado de carrossel (7+ dias depois), 19h carrossel.
  r02 05/12, r03 07/12, r05 09/12, r04 13/12: **agendados pelo Fabricio no app** (03/12). r06 11/12 (falta a história), r07 15/12 (roteiro aguarda ok).
- **ViralOS agora agenda reels** (04/12, commit 626f7c9 no vira-los, autorizado pelo Fabricio): `POST /api/ig-accounts/mentoria/schedule`
  com `{ video: base64 mp4, cover?: base64 jpg, thumbOffset?: ms, caption, scheduledFor }` → publica como REELS (share_to_feed).
  Música em alta só pelo app; pela API vai trilha instrumental mixada no arquivo. Agendados: r06 em 11/12 9h e r07 em 15/12 9h (ambos com trilha e capa).
- **Rótulo de IA** (11/12, vira-los e49df86): `aiGenerated: true` no /schedule de reels manda `is_ai_generated` (v26.0) → rótulo
  "Info de IA". Num pendente: `PATCH /api/ig-accounts/schedules/:id {"aiGenerated": true}`. Se a Meta recusar, publica sem e
  grava `aiLabel` no agendamento. Ainda não testado em produção. Reels com avatar devem ir marcados; animados não.

## 8. Perfil novo @fabriciomoura.mentor (key `mentoria2` no ViralOS, conectado em 11/12)
- Pedido do Fabricio (11/12): postar no perfil novo tudo o que já saiu na mentoria, **menos os 4 carrosséis com foto dele na capa**
  (c05 semana 1, c06 renovação, c07 4 números, c08 placas; os reels com avatar HeyGen PODEM), **3 por dia (10h30, 15h, 19h)**, reels sempre em **teste + normal 15 min depois**
  e **rótulo de IA** nos reels com avatar. Depois do backlog, **tudo o que for agendado na mentoria vai pros dois**.
- Backlog agendado de 12/12 a 17/12 (10h30, 15h, 19h BRT) + r02/r03/r05/r04 (avatar, teste + normal, rótulo de IA, capa nova
  com texto em `rXX/capa.jpg` e trilha em `rXX/reel-trilha.mp4`) em 18, 20, 22 e 24/12 às 10h30/10h45 com `POST /api/ig-accounts/mentoria2/schedule-copy` (reaproveita os
  arquivos do agendamento original). Carrossel não tem modo teste na API: vai só normal.
- **26/12 (ok do Fabricio): reel de TESTE não é mais copiado pra .mentor** (a Meta não libera teste nessa conta). Só os posts normais espelham.
  Não agende teste na `mentoria2`.
- **Espelho automático ligado** (vira-los ebcf131): `GET/PUT /api/ig-accounts/mirror` = `{from:'mentoria', to:'mentoria2', delayMin:90,
  startAt:'2026-12-18', hourMap:{9:'10:30',12:'15:00',19:'19:00'}}`. Todo agendamento NOVO na mentoria a partir de 18/12 ganha cópia
  em mentoria2 no horário mapeado (9h→10h30, 12h→15h, 19h→19h, mantendo os +15 min do normal; outros horários: +90 min),
  com o mesmo teste e rótulo de IA. Cancelar o original cancela a cópia; PATCH aiGenerated propaga.
  **Outro chat: não precisa agendar nada em mentoria2; só agende na mentoria normalmente.**
- Pendência: o que a mentoria publicar entre 12 e 17/12 (agendado depois de 11/12) não entra no espelho; entra depois na fila do perfil novo.


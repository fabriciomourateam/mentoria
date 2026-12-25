# Pipeline: reels com avatar HeyGen + telas animadas embutidas

Passo a passo completo do que é usado nos reels da @fabriciomoura.mentoria (r02 a r07), pra repetir em outro perfil
(ex.: a consultoria @fabriciomourateam). Tudo roda num chat do Claude Code com: integração do HeyGen, Node + Playwright
(Chromium), ffmpeg e Python 3. Os arquivos de referência estão neste repositório público
(`github.com/fabriciomourateam/mentoria`, pasta `marketing/instagram/reels/`).

> Para outro perfil, troque: look do avatar, CTA, regras de texto, paleta/estilo das telas, legenda, hashtags e a forma de publicar.

---

## 0. O que existe hoje (mentoria)

| Item | Valor |
|---|---|
| Look do avatar (camisa preta, estúdio com o logo) | `b79fd0826aa14c748ccca1b6a5b2ac57` ("Eu") |
| Look que NÃO usar | `3511a19990f6474181132eff953d64ca` ("Eu -- 1", regata com tatuagem) |
| Outro look da conta (consultoria?) | `79c905c8c12b465ab569481dedd067f0` ("FMTeam") · confira a prévia antes |
| Voz | Professional FMTEAM `ced5a6d06416411883060cfa3603f8de` (engine `heygen_voice`) |
| Custo | ~26 créditos por reels de ~40s (igual pelo editor ou pela API) · pronto em 2 a 3 min pela API |
| Motor da montagem | `reels/render-montagem.cjs` |
| Modelo de montagem mais completo | `reels/r07-janeiro/montagem.html` (copiar e adaptar) |
| Modelo de capa | `reels/r07-janeiro/capa.html` |

Para ver os looks e vozes: ferramentas do HeyGen `list_avatar_looks` (ownership private) e `list_voices` (type private).
Sempre confira a imagem de prévia do look antes de gerar (foi assim que se descobriu o look errado).

---

## 1. Roteiro (30 a 45s)

Estrutura (detalhe em `reels/ROTEIRO-REELS.md`):
1. **Gancho** (0–3s): frase curta que para o dedo (pergunta, contraste, número ou identidade).
2. **Loop aberto**: "Fica até o final que eu te passo/mostro ...".
3. **Desenvolvimento**: 2 a 3 pontos curtos, uma quebra visual a cada 8–12s.
4. **Virada**: a sacada / o número / a lista.
5. **CTA** único.

Regras do texto pra voz:
- **Sem maiúsculas** no texto (a voz soa estranha); ênfase só com pontuação (`!`, `?`, `...`). Só a palavra-chave do CTA em maiúscula.
- **Pausas** com `<break time="0.5s"/>` entre frases e `<break time="1s"/>` antes de cada bloco novo e antes do CTA.
  As pausas deixam a fala melhor E viram os pontos de corte da montagem.
- ~100 a 120 palavras → ~35 a 42s na velocidade 1.3.
- Regras de copy do perfil (mentoria: "você", sem travessão, sem "não é X, é Y", "aluno", sem promessa de faturamento).

Mostrar o roteiro + legenda pro Fabricio e só gerar depois do ok (cada geração gasta crédito).

---

## 2. Gerar o vídeo do avatar (ferramenta HeyGen `create_video_from_avatar`)

Parâmetros que funcionaram (r05 em diante):
```json
{
  "avatarId": "b79fd0826aa14c748ccca1b6a5b2ac57",
  "title": "<título>",
  "aspectRatio": "9:16",
  "resolution": "1080p",
  "engine": {"type": "heygen-avatar-6"},
  "voiceId": "ced5a6d06416411883060cfa3603f8de",
  "voiceSettings": {"speed": 1.3, "engine_settings": {"engine_type": "heygen_voice", "expressiveness": 1, "inflection": 1.3}},
  "motionPrompt": "animado e entusiasmado, sorrindo, gestos abertos e enérgicos com as mãos, sobrancelhas expressivas, acena com a cabeça nas ênfases, aponta pra câmera no final",
  "script": "frase um. <break time=\"0.5s\"/> frase dois... <break time=\"1s\"/> Comenta PALAVRA que eu te chamo ..."
}
```
- `heygen-avatar-6` = Avatar 6 Pro (melhor qualidade). Sem isso a API usa o Turbo.
- Depois: `get_video` com o `video_id` até `status: completed` (usar um lembrete agendado de 2–3 min em vez de ficar consultando).
- Baixar o `video_url` com `curl -o avatar.mp4 "<url>"` (fica fora do repositório, ex.: scratchpad).
- Créditos: `get_account_info` antes e depois.

---

## 3. Descobrir os tempos da fala (onde entra cada tela)

Não há transcrição; os tempos saem das pausas:
```bash
ffmpeg -hide_banner -i avatar.mp4 -af silencedetect=n=-32dB:d=0.2 -f null - 2>&1 \
  | grep -oE "silence_(start|end): [0-9.]+" | paste - -
```
- Cada intervalo de silêncio ≈ um `<break>` do roteiro. Os de ~1s marcam os blocos e a pausa antes do CTA.
- Casar cada frase do roteiro com o trecho de fala entre dois silêncios. Dentro de uma frase, estimar palavras-chave
  proporcionalmente (≈0,25–0,3s por palavra em 1.3).
- Anotar um dicionário de tempos (S1, E1, S2, ...) pra preencher a montagem.

---

## 4. Montar as telas animadas (`montagem.html`)

É uma página 1080×1920 com **fundo transparente** que fica por cima do vídeo do avatar. Copie `reels/r07-janeiro/montagem.html`
e troque o conteúdo do `<body>` (o `<script>` do fim é o motor e quase não muda).

Cada elemento animado:
```html
<div class="e cap" data-in="1.05" data-out="3.4" data-a="up"><span class="H">TEXTO <span class="r">LARANJA</span></span></div>
```
- `data-in` / `data-out`: segundos em que entra e sai. `data-a`: animação de entrada
  (`up`, `left`, `drop`, `pop`, `slam`, `stick`, `cut`, `draw` pra rabisco em SVG, `swing`, `grow`).
- `data-shrink="1"`: o card do loop encolhe pro canto antes de sair (depois entra o `.badge` fixo no canto).
- Classes prontas: `.cap` (legenda creme sobre o avatar, embaixo), `.full.cream` / `.full.orange` (tela cheia = corte),
  `.cream` com `height:1056px` (painel de cima no formato tela em cima + avatar embaixo), `.hw` (letra à mão Caveat),
  `.lab` (rótulo Space Mono), `.H` (Anton caixa alta), `.r` (degradê laranja), `.cta` (faixa final), `.wipe` (transição).
- Transição: `<div class="e wipe" data-wipe="7.95"></div>` (faixa laranja diagonal no segundo indicado).
- Corte escuro antes do CTA: `<div id="flash" ...>` + no script `const F=<segundo do meio da pausa de 1s antes do CTA>`.
- Contadores/medidores (ex.: curtidas subindo, linha do tempo, medidor): bloco JS dentro de `setT(t)`.
- `const TOTAL=<duração do avatar.mp4>` no script.
- Exemplos/objetos falsos (prints, perfis) sempre com "EXEMPLO ILUSTRATIVO".

Estilo leve (mentoria): fundo creme `#F7F2EB`, tinta `#17110c`, laranja `#F2581F → #FF9A3A`, Anton + Inter + Space Mono + Caveat.
Pra outro perfil, troque as cores nas regras CSS do topo.

Prévia rápida de quadros (antes de renderizar tudo): abrir a página no Playwright, chamar `setT(t)` em alguns segundos,
tirar print com `omitBackground: true` e sobrepor num quadro do avatar com ffmpeg. Conferir texto cortado/sobreposto.

---

## 5. Renderizar (avatar + telas) — `reels/render-montagem.cjs`

```bash
PUNCH=<F> node render-montagem.cjs <pasta> <avatar.mp4> [ini_formato_b fim_formato_b]
```
- Tira print de cada quadro (25 fps) da `montagem.html` com fundo transparente e sobrepõe no vídeo com ffmpeg.
- `ini/fim formato_b`: intervalo em que o avatar vira o painel de baixo (recorte 1080×864 do rosto, a partir de y=520).
  Ajustar o `crop` se o enquadramento do avatar for outro.
- `PUNCH=<t>`: a partir de t o avatar troca de "câmera" (inclina 2°, desloca e fecha ~12%), escondido pela piscada escura.
  O Fabricio preferiu esse corte escuro ao flash claro com close no rosto.
- Saída: `<pasta>/reel.mp4` em 1080×1920, H.264 crf 16 (alta qualidade, ~20–28 MB), áudio do avatar.
- Leva ~1,5 min por reels. Depois conferir quadros-chave do `reel.mp4`.

---

## 6. Trilha de fundo (só quando for publicar pela API)

Música em alta do Instagram só dá pelo app. Pela API, mixar uma instrumental no arquivo:
- Buscar: ferramenta HeyGen `search_audio_sounds` (ex.: "upbeat motivational lofi hip-hop instrumental, no vocals").
  **Licença de uso fora do HeyGen não confirmada** — confirmar com o HeyGen ou usar banco livre (ex.: Pixabay Music).
- Mixar (baixa sozinha quando a voz fala, fade no começo e no fim):
```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4)
ffmpeg -y -i reel.mp4 -stream_loop -1 -i trilha.wav -filter_complex \
"[1:a]atrim=0:$D,volume=0.22,afade=t=in:d=0.8,afade=t=out:st=$(python3 -c "print($D-1.5)"):d=1.5[m];\
[0:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];\
[v1][md]amix=inputs=2:duration=first:normalize=0[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart reel-trilha.mp4
```

---

## 7. Capa

- Copiar `reels/r07-janeiro/capa.html`, tirar um quadro bom do avatar (`ffmpeg -ss <t> -i avatar.mp4 -frames:v 1 capa-frame.jpg`),
  trocar os textos e renderizar com Playwright (print 1080×1920 → `capa.jpg`).
- O grid do perfil mostra o recorte 3:4 do meio (y de 240 a 1680): manter o texto inteiro dentro dessa faixa e sem cobrir o rosto.

---

## 8. Publicar

**Pelo app (música em alta):** baixar o `reel.mp4` (link raw do GitHub), colar a legenda, escolher a música e agendar.

**Pelo ViralOS (automático, mentoria):** rota da conta extra `mentoria`:
```
POST https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/mentoria/schedule
{ "video": "<mp4 em base64>", "cover": "<jpg em base64>", "caption": "...", "scheduledFor": "2026-12-15T09:00:00-03:00", "aiGenerated": true }
```
- `aiGenerated: true` liga o rótulo oficial "Info de IA" (campo `is_ai_generated` da Meta). Pelo app: configurações avançadas → rótulo de IA.
- Resposta traz `id`, `videoUrl`, `coverUrl` (conferir que os dois abrem com HTTP 200).
- Publica no horário sozinho (robô `mentoria-fila`). Conferir depois em `GET https://qhzifnyjyxdushxorzrk.supabase.co/functions/v1/mentoria-porta/schedules` (`done` + `mediaId`).
- **Para a consultoria (@fabriciomourateam):** essa rota `ig-accounts/mentoria` é SÓ da mentoria. A consultoria usa a conexão
  principal do ViralOS (`/api/instagram`) e o mLabs; o outro chat precisa decidir por qual caminho publicar (não usar a chave `mentoria`).

---

## 9. Registro

- Cada reels: `reels/rXX-tema.md` (roteiro, texto exato do HeyGen, montagem, legenda, status, id do vídeo, créditos),
  pasta `reels/rXX-tema/` com `montagem.html`, `reel.mp4`, `reel-trilha.mp4`, `capa.html`, `capa.jpg`.
- Calendário: `marketing/instagram/calendario-insta.html` (array `P`) e republicar o artifact do calendário.
- Commit na main a cada etapa.

## 10. Lições aprendidas

- Conferir o look pela prévia antes de gerar (já saiu um com a roupa errada: 27 créditos perdidos).
- Maiúsculas no texto deixam a voz estranha; pausas `<break>` funcionam pela API.
- Velocidade 1.3 + expressiveness 1.0 + inflection 1.3 + motion prompt animado = o resultado que ele aprovou.
- O avatar ocupa o centro da tela (rosto ~y 640–1320): objetos em cima, legenda embaixo (~y 1490), nunca no rosto.
- Exportar em crf 16 (crf 21 deixava o rosto comprimido).

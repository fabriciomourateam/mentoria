# Reels r03 · Técnico x dono: ninguém te ensinou a gerir (HeyGen, ~40s, 9:16)

Status (03/12): roteiro aprovado; avatar gerado pelo Fabricio no HeyGen (vídeo 56d0b81e99b24825b2f712f776fd004e, 42,8s,
"Sua segunda profissão: ser dono"), com pausas de 0,5s entre as frases, voz Professional FMTEAM, expressão Enthusiastic,
velocidade "A lot faster". Montagem: `r03-tecnico-dono/reel.mp4` (camada `r03-tecnico-dono/montagem.html`), **aprovado pelo Fabricio em 03/12**.
Refazer: `node render-montagem.cjs r03-tecnico-dono <avatar.mp4> 15.4 22.8`.

Texto final usado no HeyGen (ajustado por ele, com pausas de 0,5s entre as frases):
```
Você estudou ANOS pra atender aluno. E quantos dias você estudou pra GERIR? [0,5s]
Fica até o final que eu te passo a sua primeira tarefa de dono! [0,5s]
Na faculdade você aprendeu protocolo, avaliação, periodização....
Ninguém te ensinou preço, processo, renovação. [0,5s]
Aí você resolve tudo com o que sabe: mais atendimento, mais conteúdo, mais WhatsApp.
E a consultoria cresce só até onde o seu braço alcança. [0,5s]
Ser bom de técnica te trouxe até aqui! [0,5s]
Pra passar daqui, você precisa assumir a SEGUNDA profissão: [0,5s] dono. [0,5s]
A tarefa é essa: uma hora por semana, na agenda, sem aluno nenhum.
Só você olhando pro negócio. Segunda de manhã, por exemplo!
Assim você consegue enxergar o que está te impedindo de crescer. [0,5s]
Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```
Lição: as pausas de 0,5s no HeyGen deixam a fala melhor e facilitam a montagem (cada pausa vira um ponto de corte).

## Configuração no HeyGen
- Avatar "Eu", look digital_twin `3511a19990f6474181132eff953d64ca`, voz padrão do look, engine heygen_voice
- Velocidade 1.1 · expressividade alta · 9:16 (1080×1920)
- Motion prompt: `animado, sorrindo, gestos abertos com as mãos, sobrancelhas expressivas, acena com a cabeça nas palavras em maiúscula, aponta pra câmera no final`

## Roteiro (modelo do ROTEIRO-REELS.md)
```
ABERTURA (cena): avatar em tela cheia, já falando. Ao lado/acima dele entram dois objetos:
  um diploma enrolado com etiqueta "ANOS" e um calendário em branco com "0 DIAS" (formato c)
GANCHO (0–4s) · técnica: contraste
  Fala: Você estudou ANOS pra atender aluno. E quantos dias você estudou pra GERIR?!
  TEXTO NA TELA: ANOS PRA ATENDER. QUANTOS DIAS PRA GERIR?
LOOP ABERTO (4–8s): Fica até o final que eu te passo a sua primeira tarefa de dono!
  (tela: etiqueta "TAREFA DE DONO" com um clipe, fica no canto até a virada)
DESENVOLVIMENTO:
  [0:08] Na faculdade você aprendeu protocolo, avaliação, periodização. Ninguém te ensinou preço, processo e renovação!
         (quebra de padrão: CORTE pra um caderno da faculdade em tela cheia; 3 itens ganham ✓ e 3 ganham ✗ à mão em Caveat)
  [0:16] Aí você resolve tudo com o que sabe: mais atendimento, mais conteúdo, mais WhatsApp. E a consultoria cresce só até onde o seu braço alcança!
         (quebra de padrão: tela em cima, avatar embaixo; uma barra sobe com "+ atendimento", "+ conteúdo", "+ WhatsApp" e bate num teto rabiscado: "seu braço")
VIRADA (0:25): Ser bom de técnica te trouxe até aqui. Pra passar daqui, você precisa assumir a SEGUNDA profissão: DONO!
  (corte pra tela laranja: um crachá com "2ª PROFISSÃO: DONO" desce balançando no cordão)
  [0:31] A tarefa é essa: uma hora por semana, na agenda, sem aluno nenhum. Só você olhando pro negócio. Segunda de manhã, por exemplo!
  (tela creme: agenda da semana; um bloco laranja "SEG 8h · HORA DE DONO" é escrito à mão; a etiqueta do loop se encaixa no bloco)
CTA (últimos 5s): Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
  (avatar em tela cheia, faixa: COMENTA "MENTORIA")
LEGENDA: ver abaixo
```

## Texto exato pra colar no HeyGen (≈105 palavras, ~40s em 1.1)
```
Você estudou ANOS pra atender aluno. E quantos dias você estudou pra GERIR?! Fica até o final que eu te passo a sua primeira tarefa de dono!

Na faculdade você aprendeu protocolo, avaliação, periodização. Ninguém te ensinou preço, processo e renovação!

Aí você resolve tudo com o que sabe: mais atendimento, mais conteúdo, mais WhatsApp. E a consultoria cresce só até onde o seu braço alcança!

Ser bom de técnica te trouxe até aqui. Pra passar daqui, você precisa assumir a SEGUNDA profissão: DONO!

A tarefa é essa: uma hora por semana, na agenda, sem aluno nenhum. Só você olhando pro negócio. Segunda de manhã, por exemplo!

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```
Dica pra montagem: deixe os parágrafos separados como acima. As pausas entre eles viram os pontos de corte das telas.

## Texto na tela (Anton caixa alta)
1. ANOS PRA ATENDER. QUANTOS DIAS PRA GERIR?
2. TAREFA DE DONO 📎 (fica no canto)
3. PROTOCOLO ✓ AVALIAÇÃO ✓ PERIODIZAÇÃO ✓ / PREÇO ✗ PROCESSO ✗ RENOVAÇÃO ✗
4. + ATENDIMENTO + CONTEÚDO + WHATSAPP → "seu braço" (Caveat)
5. 2ª PROFISSÃO: DONO
6. SEG 8h · HORA DE DONO
7. COMENTA "MENTORIA"

## Montagem com slides embutidos (proposta)
| Trecho | Avatar | Tela animada (estilo leve) |
|---|---|---|
| gancho | tela cheia | diploma "ANOS" e calendário "0 DIAS" caem em cima, sobre a parede; legenda embaixo |
| loop | tela cheia | etiqueta "TAREFA DE DONO" com clipe entra e encolhe pro canto |
| faculdade | **corte** | caderno pautado creme; ✓ ✓ ✓ e depois ✗ ✗ ✗ rabiscados no ritmo da fala |
| braço | **tela em cima (55%)**, avatar embaixo | barra subindo em 3 degraus e batendo num teto tracejado; "seu braço" + seta à mão |
| virada | **corte** | tela laranja; crachá "2ª PROFISSÃO: DONO" desce balançando |
| tarefa | **corte** | agenda da semana creme; bloco laranja escrito à mão; etiqueta do loop se encaixa |
| CTA | tela cheia | faixa COMENTA "MENTORIA" |
Mesmo motor do r02: `node render-montagem.cjs r03-tecnico-dono <avatar.mp4> <início> <fim do trecho "braço">`.

## Legenda
Você passou anos estudando pra atender bem. Protocolo, avaliação, periodização. Mas ninguém te ensinou preço, processo e renovação.

Por isso quase todo profissional tenta crescer com o que já sabe: mais atendimento, mais conteúdo, mais WhatsApp. E a consultoria fica do tamanho da sua agenda.

Tarefa de dono pra essa semana: bloqueia 1 hora na agenda, sem aluno nenhum, só pra olhar o seu negócio. Qual dia você vai marcar?

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.

#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital

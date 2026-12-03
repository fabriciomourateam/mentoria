# Reels r02 · Nicho: atender todo mundo deixa você invisível (HeyGen, ~40s, 9:16)

Status (03/12): avatar gerado pelo Fabricio no HeyGen (vídeo aac5fac396f746a49ee1b7cdbfb00cd9, 40,3s, "O erro de atender todo mundo no Instagram").
Montagem com slides embutidos: `r02-nicho/reel.mp4` (camada `r02-nicho/montagem.html`). **Aprovado pelo Fabricio em 03/12** (vídeo e legenda). Post manual pelo app + música; ainda não agendado.
Refazer a montagem: baixar o MP4 do HeyGen e rodar `node render-montagem.cjs r02-nicho <avatar.mp4> 18.45 24.95`
(os tempos das telas foram casados com as pausas da fala; se a fala mudar, ajustar data-in/data-out no montagem.html).

## Configuração no HeyGen
- Avatar "Eu", look digital_twin `3511a19990f6474181132eff953d64ca`, voz padrão do look, engine heygen_voice
- Velocidade 1.1 · expressividade alta · 9:16 (1080×1920) · fundo neutro claro (creme combina com as telas)
- Motion prompt: `animado, sorrindo, gestos abertos com as mãos, sobrancelhas expressivas, acena com a cabeça nas palavras em maiúscula, aponta pra câmera no final`

## Roteiro (modelo do ROTEIRO-REELS.md)
```
ABERTURA (cena): avatar em plano médio, já falando. Ao lado dele (formato c) entram 4 chips:
  GESTANTE · ATLETA · IDOSO · "SECAR PRO VERÃO"
GANCHO (0–3s) · técnica: identidade + tensão
  Fala: Você atende GESTANTE, atleta, idoso e quem quer secar pro verão?!
  TEXTO NA TELA: VOCÊ ATENDE TODO MUNDO?
LOOP ABERTO (3–7s): No final eu te passo um teste de UMA frase. Guarda isso!
  (tela: "TESTE DE 1 FRASE" com ícone de cadeado, fica no canto até a virada)
DESENVOLVIMENTO:
  [0:07] Atender todo mundo parece seguro. Mas o seu perfil fala com NINGUÉM!
  [0:12] A pessoa entra, vê dieta de gestante, treino de atleta, receita fit... e não se enxerga em lugar nenhum.
         (quebra de padrão: CORTE pra tela cheia com um grid de perfil misturado; seta à mão em Caveat: "e eu, onde fico?")
  [0:20] E tem mais! Cada público pede um protocolo, uma conversa e uma dúvida diferente. Você vira uma FÁBRICA de exceção!
         (quebra de padrão: cupons/post-its empilhando ao lado do avatar: "exceção 1", "exceção 2"... até 9)
VIRADA (0:28): Quando você escolhe pra quem fala, três coisas ficam fáceis: o CONTEÚDO, a VENDA e a ENTREGA!
  (corte pra tela laranja: 1 CONTEÚDO · 2 VENDA · 3 ENTREGA, entrando um por um)
  [0:33] O teste é esse: completa a frase. Eu ajudo ____ a ____. Travou?! Achou o problema!
  (tela creme: frase com as lacunas sublinhadas; a lacuna ganha um "?" à mão em Caveat)
CTA (últimos 5s): Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
  (avatar em tela cheia, faixa embaixo: COMENTA "MENTORIA")
LEGENDA: ver abaixo
```

## Texto exato pra colar no HeyGen (≈110 palavras, ~40s em 1.1)
```
Você atende GESTANTE, atleta, idoso e quem quer secar pro verão?! No final eu te passo um teste de UMA frase. Guarda isso!

Atender todo mundo parece seguro. Mas o seu perfil fala com NINGUÉM! A pessoa entra, vê dieta de gestante, treino de atleta, receita fit... e não se enxerga em lugar nenhum.

E tem mais! Cada público pede um protocolo, uma conversa e uma dúvida diferente. Você vira uma FÁBRICA de exceção!

Quando você escolhe pra quem fala, três coisas ficam fáceis: o CONTEÚDO, a VENDA e a ENTREGA!

O teste é esse: completa a frase. Eu ajudo... tal pessoa... a tal resultado. Travou?! Achou o problema!

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```
(As lacunas viram "tal pessoa / tal resultado" na fala porque a voz não lê "____"; na tela ficam as lacunas.)

## Texto na tela (legendas grandes, Anton caixa alta)
1. VOCÊ ATENDE TODO MUNDO?
2. TESTE DE 1 FRASE 🔒 (fica no canto)
3. SEU PERFIL FALA COM NINGUÉM
4. "E EU, ONDE FICO?" (Caveat, à mão)
5. FÁBRICA DE EXCEÇÃO
6. 1 CONTEÚDO · 2 VENDA · 3 ENTREGA
7. EU AJUDO ____ A ____.
8. COMENTA "MENTORIA"

## Montagem com slides embutidos (proposta)
Base (a) + (c): avatar em tela cheia o tempo todo, com objetos entrando ao lado dele e 3 cortes pra tela animada.
| Tempo | Avatar | Tela animada (estilo leve: creme `#F7F2EB`, Anton, degradê `#F2581F → #FF9A3A`, Caveat) |
|---|---|---|
| 0–7s | tela cheia, deslocado pra direita | 4 chips caem à esquerda, um por um; o 4º é riscado à mão |
| 7–12s | tela cheia | título SEU PERFIL FALA COM NINGUÉM entra por baixo |
| 12–20s | **corte** (avatar some) | grid 3×3 de perfil com posts de públicos diferentes (exemplo ilustrativo); seta Caveat "e eu, onde fico?" |
| 20–28s | volta, à direita | post-its empilham à esquerda com contador "exceção 1 → 9" |
| 28–33s | **corte** | tela laranja: 1 CONTEÚDO, 2 VENDA, 3 ENTREGA, entrando com batida |
| 33–38s | **corte** | tela creme: EU AJUDO ____ A ____. com "?" rabiscado; cadeado do loop abre |
| 38–43s | tela cheia | faixa COMENTA "MENTORIA" com seta à mão |
Transições: corte seco com leve zoom (1.0 → 1.04) e "wipe" laranja diagonal nas entradas das telas.
Ferramentas: telas a partir do CSS de `business/proto_hora.py`, animadas quadro a quadro como em `reel_hora.py` +
`render-reel.cjs`, e composição com o MP4 do avatar via ffmpeg (overlay com alfa + cortes nos tempos da fala).

## Legenda
Atender gestante, atleta, idoso e quem quer secar pro verão parece seguro. Na prática, o seu perfil fica falando com ninguém.

O que muda quando você escolhe pra quem fala:
1. O conteúdo fica fácil de fazer e fácil de reconhecer.
2. A venda fica mais curta, porque a pessoa se vê ali.
3. A entrega vira processo, e as exceções diminuem.

Teste rápido: completa a frase "Eu ajudo ____ a ____." Conseguiu sem travar?

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.

#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital

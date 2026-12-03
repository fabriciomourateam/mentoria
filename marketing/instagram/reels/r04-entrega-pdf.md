# Reels r04 · Entrega em PDF: o aluno não enxerga o que paga (HeyGen, ~42s, 9:16)

Status (03/12): roteiro aprovado; avatar gerado pelo Fabricio no HeyGen (vídeo 15815f41c0064d20acfbdc5dffd9f8a6, 38,4s,
"Pare de enviar o treino por PDF"; custou 26 créditos, saldo 843 → 817). Montagem: `r04-entrega-pdf/reel.mp4`
(camada `r04-entrega-pdf/montagem.html`), **aprovado pelo Fabricio em 03/12**. Refazer: `PUNCH=34.42 node render-montagem.cjs r04-entrega-pdf <avatar.mp4> 13.6 17.77` (PUNCH = corte de "segunda câmera" com piscada escura antes do CTA; o Fabricio achou o flash claro com close no rosto estranho e preferiu este).

Texto final usado no HeyGen (sem maiúsculas, que soavam estranhas; pausas de 0,5s e 1s):
```
Seu aluno paga o mês inteiro e recebe... um PDF? [0,5s]
No final eu te passo as três coisas que mudam isso. [0,5s]
Pensa do lado do aluno. Ele paga, recebe um arquivo no WhatsApp... e o arquivo some no meio de mil conversas. [1s]
Ele não vê o seu raciocínio. Não vê o plano. Não vê a evolução. [0,5s]
E o que ele não vê, ele não valoriza! [0,5s]
Aí chega a renovação e ele acha caro. [1s]
As três coisas são, uma Boas Vindas que explica o caminho. [0,5s]
Um lugar fixo pra ele achar tudo. [0,5s]
E a evolução mostrada pra ele, com número e foto! [0,5s]
Faz isso essa semana e repara na diferença das respostas! [1s]
Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```

## Configuração no HeyGen (a que funcionou no r03)
- Avatar "Eu", look digital_twin `3511a19990f6474181132eff953d64ca`
- Voz Professional FMTEAM · Expression Enthusiastic · Speed "A lot faster" · Motion Natural
- **Pausa de 0,5s em cada [pausa]** (botão "Add pause"): cada pausa vira um ponto de corte da montagem

## Roteiro (modelo do ROTEIRO-REELS.md)
```
ABERTURA (cena): avatar em tela cheia, já falando. Por cima entra um print de WhatsApp com um arquivo
  "dieta_final_v3.pdf · 2 págs" (formato c, exemplo ilustrativo)
GANCHO (0–4s) · técnica: quebra de expectativa
  Fala: Seu aluno paga o mês inteiro e recebe... um PDF?!
  TEXTO NA TELA: PAGA O MÊS INTEIRO. RECEBE UM PDF?
LOOP ABERTO (4–7s): No final eu te passo as TRÊS coisas que mudam isso!
  (tela: card "3 COISAS" com uma caixinha de presente, fica no canto até o final)
DESENVOLVIMENTO:
  [0:07] Pensa do lado do aluno. Ele paga, recebe um arquivo no WhatsApp... e o arquivo some no meio de mil conversas.
         (quebra de padrão: CORTE pra lista de conversas do WhatsApp em tela cheia; a conversa do PDF afunda
          enquanto chegam grupos e mensagens; Caveat: "cadê a dieta?")
  [0:14] Ele não vê o seu raciocínio. Não vê o plano. Não vê a evolução.
         (quebra de padrão: tela em cima, avatar embaixo; 3 olhos riscados: RACIOCÍNIO, PLANO, EVOLUÇÃO)
  [0:19] E o que ele não vê, ele não VALORIZA!
         (corte pra tela laranja com a frase)
  [0:22] Aí chega a renovação e ele acha caro.
         (avatar em tela cheia; balão de WhatsApp do aluno: "tá meio caro pra mim agora..." · exemplo ilustrativo)
VIRADA (0:25): As três coisas: uma BOAS-VINDAS que explica o caminho. Um LUGAR FIXO pra ele achar tudo. E a EVOLUÇÃO mostrada pra ele, com número e foto!
  (corte pra tela creme; checklist montando 1, 2, 3 com um objeto em cada: card "Semana 1: o seu caminho",
   uma pasta "tudo aqui", um mini gráfico subindo; o presente do loop abre)
  [0:35] Faz isso essa semana e repara na diferença das respostas!
CTA (últimos 5s): Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
  (avatar em tela cheia, faixa: COMENTA "MENTORIA")
LEGENDA: ver abaixo
```

## Texto exato pra colar no HeyGen (≈115 palavras)
```
Seu aluno paga o mês inteiro e recebe... um PDF?! [pausa]
No final eu te passo as TRÊS coisas que mudam isso! [pausa]
Pensa do lado do aluno. Ele paga, recebe um arquivo no WhatsApp... e o arquivo some no meio de mil conversas. [pausa]
Ele não vê o seu raciocínio. Não vê o plano. Não vê a evolução. [pausa]
E o que ele não vê, ele não VALORIZA! [pausa]
Aí chega a renovação e ele acha caro. [pausa]
As três coisas: uma BOAS-VINDAS que explica o caminho. [pausa]
Um LUGAR FIXO pra ele achar tudo. [pausa]
E a EVOLUÇÃO mostrada pra ele, com número e foto! [pausa]
Faz isso essa semana e repara na diferença das respostas! [pausa]
Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```
(Os [pausa] não vão no texto: no lugar de cada um, use "Add pause" de 0,5s.)

## Texto na tela (Anton caixa alta)
1. PAGA O MÊS INTEIRO. RECEBE UM PDF?
2. 3 COISAS 🎁 (fica no canto)
3. "cadê a dieta?" (Caveat, sobre a lista de conversas)
4. NÃO VÊ: RACIOCÍNIO · PLANO · EVOLUÇÃO
5. O QUE ELE NÃO VÊ, ELE NÃO VALORIZA
6. "tá meio caro pra mim agora..." (balão)
7. 1 BOAS-VINDAS · 2 LUGAR FIXO · 3 EVOLUÇÃO À VISTA
8. COMENTA "MENTORIA"

## Montagem com slides embutidos (proposta)
| Trecho | Avatar | Tela animada (estilo leve) |
|---|---|---|
| gancho | tela cheia | print de WhatsApp cai em cima com o arquivo PDF; legenda embaixo |
| loop | tela cheia | card "3 COISAS" com presente, encolhe pro canto |
| mil conversas | **corte** | lista de conversas; a do PDF afunda, chegam grupos e notificações; "cadê a dieta?" à mão |
| não vê | **tela em cima (55%)**, avatar embaixo | 3 olhos riscados entrando um a um no ritmo da fala |
| não valoriza | **corte** | tela laranja com a frase |
| renovação | tela cheia | balão do aluno "tá meio caro pra mim agora..." |
| 3 coisas | **corte** | checklist creme com card, pasta e mini gráfico; o presente abre |
| semana / CTA | tela cheia | legenda "FAZ ESSA SEMANA" e faixa COMENTA "MENTORIA" |
Mesmo motor do r02 e r03: `node render-montagem.cjs r04-entrega-pdf <avatar.mp4> <início> <fim do trecho "não vê">`.

## Legenda
O aluno paga o mês inteiro e recebe um arquivo no WhatsApp, que some no meio das conversas dele. Ele não vê o seu raciocínio, o plano nem a evolução. E na renovação, acha caro.

Três coisas que mudam a percepção da sua entrega:
1. Boas-vindas que explicam o caminho das primeiras semanas.
2. Um lugar fixo onde o aluno acha tudo.
3. Evolução mostrada pra ele, com número e foto.

Qual das três você ainda não tem hoje?

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.

#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital

# Reels r05 · Mil curtidas, zero aluno novo (HeyGen via API, ~42s, 9:16)

Status (03/12): roteiro aprovado; **versão de teste** gerada pela API (vídeo 5646a24fbe0eb565834d4a7085d73ebc, 40,2s, 27 créditos,
saldo 817 → 790, pronto em ~3 min). Montagem: `r05-curtidas/reel.mp4`. Refazer: `PUNCH=36.92 node render-montagem.cjs r05-curtidas <avatar.mp4> 12.3 16.05`.

**Atenção, look errado:** o ID `3511a199...` ("Eu -- 1") é o visual de **regata com tatuagem**. O que ele usa no editor
(camisa preta, estúdio com o logo) é o look **"Eu" = `b79fd0826aa14c748ccca1b6a5b2ac57`** (voz padrão dele é a instant "Eu";
usar `voiceId` da Professional FMTEAM). Aguardando ele decidir se gera de novo com o look certo.

Resultado do teste da API: as pausas `<break time="..."/>` funcionaram (os 3 silêncios de 1s apareceram em 15,0s, 23,0s e 36,2s);
speed 1.2 deu duração parecida com o "A lot faster" do editor; custo igual ao do editor (26 vs 27 créditos).

## Configuração na API (equivalente ao que ele usa no editor)
- Avatar look `3511a19990f6474181132eff953d64ca` ("Eu -- 1", digital twin) · engine Avatar 6 Pro (`heygen-avatar-6`) · 9:16 · 1080p
- Voz **Professional FMTEAM** (`ced5a6d06416411883060cfa3603f8de`) · engine `heygen_voice`
- "Enthusiastic" → expressiveness 0.8 · "A lot faster" → speed 1.2 (a calibrar comparando a duração com o r04)
- Motion "Natural" → padrão do Avatar 6, sem motion prompt
- Pausas: `<break time="0.5s"/>` e `<break time="1s"/>` no texto (teste: conferir na análise de silêncio se viraram pausa)
- Sem maiúsculas no texto (ele achou que soam estranhas); ênfase só com pontuação

## Texto pro HeyGen
```
Mil curtidas... e nenhum aluno novo. Já aconteceu com você? [0,5s]
Fica até o final que eu te mostro o teste que eu faço antes de postar. [0,5s]
Repara quem curte o seu conteúdo técnico. [0,5s]
É nutricionista, é personal, é colega de profissão. [0,5s]
Eles curtem, salvam... e nunca vão te contratar. [1s]
O seu aluno não quer aula de bioquímica. [0,5s]
Ele quer se ver no post: a rotina dele, a dúvida dele, o resultado de alguém parecido com ele. [1s]
E mesmo quando ele se vê, precisa de um caminho: um convite claro pra falar com você. [0,5s]
O teste é esse: antes de postar, pergunta... [0,5s] o meu aluno entenderia isso sem pesquisar no Google? [0,5s]
Se a resposta for não, você está postando pra colega. [1s]
Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário!
```

## Montagem com slides embutidos (proposta)
| Trecho | Avatar | Tela animada (estilo leve) |
|---|---|---|
| gancho | tela cheia | painel de métricas do post caindo em cima: ♥ 1.000 subindo, "alunos novos: 0" parado (exemplo ilustrativo) |
| loop | tela cheia | card "O TESTE" com uma lupa, encolhe pro canto |
| quem curte | **corte** | lista "curtido por": nutri, personal, nutri, personal... avatares com crachá "colega"; "e o aluno?" à mão |
| curtem, salvam | **tela em cima**, avatar embaixo | ícones ♥ e 🔖 enchendo; contrato riscado "nunca vão te contratar" |
| bioquímica | tela cheia | post técnico cheio de termos (ex.: "via glicolítica") que embaça; legenda "AULA DE BIOQUÍMICA?" |
| se ver | **corte** | 3 cartões: A ROTINA DELE · A DÚVIDA DELE · ALGUÉM COMO ELE |
| caminho | tela cheia | seta à mão até um botão "fala comigo" |
| o teste | **corte** | tela creme: "MEU ALUNO ENTENDERIA SEM O GOOGLE?" com SIM / NÃO; NÃO marcado → "postando pra colega" |
| CTA | **corte escuro de segunda câmera** (PUNCH) + faixa COMENTA "MENTORIA" | |

## Legenda
Mil curtidas e nenhum aluno novo costuma ter um motivo: quem curte conteúdo técnico é colega de profissão. Eles curtem, salvam e não te contratam.

O aluno quer se ver no post: a rotina dele, a dúvida dele, o resultado de alguém parecido com ele. E precisa de um convite claro pra falar com você.

Teste antes de postar: o seu aluno entenderia isso sem pesquisar no Google?

Qual foi o último post seu que passou nesse teste?

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.

#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital

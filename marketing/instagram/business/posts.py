# Conteúdo dos carrosséis educativos (gerar audiência, sem chamar pra mentoria).
# **negrito**  [[laranja]]   k: cover | stmt | red | dark | final
FINAL_B = "Eu te chamo no direct pra uma **avaliação gratuita** do seu cenário. Ou toca no link da bio."
CTA = "\n\nComenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.\n\n#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital"

POSTS = {
"c01-estrutura": {
  "caption": """Uma boa consultoria online tem 5 peças. A maioria dos profissionais monta só uma.

Quem leva o consultório pro online do mesmo jeito (atende, entrega o plano e some até o retorno) tem um atendimento online. Não uma consultoria.

Uma consultoria de verdade tem 5 peças:
1. Entrada
2. Entrega
3. Acompanhamento
4. Renovação
5. Números

Quantas você tem hoje? Me conta nos comentários.

Salva pra montar a sua."""+CTA,
  "slides": [
    {"k":"cover","kicker":"Uma boa consultoria online tem","big":"5 peças.","bs":300,"sub":"E a maioria dos profissionais monta só uma: [[a entrega.]]","lab":"A estrutura de uma boa consultoria online"},
    {"k":"stmt","lab":"O erro mais comum","H":"Fazer online o mesmo do [[consultório.]]","B":"Atende, entrega o plano e some até o retorno. **O aluno fica sozinho justo quando mais precisa de você.**"},
    {"k":"stmt","H":"As 5 [[peças.]]","hs":180,"items":["Entrada","Entrega","Acompanhamento","Renovação","Números"]},
    {"k":"stmt","lab":"Peças 1 e 2","H":"Entrada e [[entrega.]]","B":"**Entrada:** o que acontece entre o pagamento e o primeiro contato. Boas-vindas, anamnese e prazo claro. **Entrega:** um plano que ele entende sozinho, sem precisar te chamar pra decifrar."},
    {"k":"red","lab":"Peça 3","H":"Acompanhamento [[é o produto.]]","B":"Plano qualquer um acha na internet. **O que ele não acha sozinho é alguém olhando o progresso toda semana e ajustando a rota.**"},
    {"k":"dark","lab":"Peças 4 e 5","H":"Renovação se planeja [[no dia 1.]]","B":"E os números você olha toda semana: quantos entraram, quantos ficaram, quantos renovaram. **Sem isso, você descobre o problema quando o mês já fechou.**"},
    {"k":"stmt","lab":"Faz o check","H":"Quantas das 5 você [[tem hoje?]]","B":"Se a resposta é \"só a entrega\", você tem um atendimento online. **Ainda não tem uma consultoria.**"},
    {"k":"final","H":"Salva pra montar [[a sua.]]","B":FINAL_B},
  ]},
"c02-hora": {
  "caption": """Quem vende hora coloca um teto no próprio faturamento.

Quem cobra por hora coloca um teto no próprio faturamento: o dia tem o mesmo tamanho todo mês. Crescer vira sinônimo de trabalhar mais, até o dia em que não cabe mais.

Mentalidade de empresário significa montar programa, processo e rotina pra que o aluno tenha resultado até nas horas em que você não está olhando.

Se você parar 15 dias, o que acontece com o seu negócio?"""+CTA,
  "slides": [
    {"k":"cover","kicker":"Quem vende","big":"Horas","bs":300,"sub":"já colocou um [[teto]] no próprio salário.","lab":"Mentalidade de empresário"},
    {"k":"stmt","lab":"A conta que ninguém faz","H":"Seu dia tem o mesmo tamanho [[todo mês.]]","B":"Se cada real que entra depende de uma hora sua, crescer significa trabalhar mais. **Até o dia em que não cabe mais.**"},
    {"k":"red","lab":"Exemplo ilustrativo","H":"8h × 22 dias","nw":1,"hs":168,"big":"= 176 horas.","bigs":180,"B":"É o máximo que quem vende hora consegue vender no mês. **Sem férias, sem doença, sem imprevisto.**"},
    {"k":"stmt","lab":"O que muda na cabeça do empresário","H":"Isso funciona [[sem mim?]]","B":"Sumir do atendimento não resolve. **O objetivo é o aluno ter resultado mesmo nas horas em que você não está olhando.**"},
    {"k":"stmt","H":"Mesma profissão. [[Outra cabeça.]]","rows":[["Quanto cobro pela consulta?","Quanto vale o resultado em 3 meses?"],["Preciso de mais alunos","Preciso que eles fiquem mais"],["Respondo tudo na hora","Tenho horário e processo"],["Faço tudo sozinho","Sei o que delegar"]]},
    {"k":"dark","lab":"Na prática","H":"Programa, processo [[e rotina.]]","B":"Programa de meses no lugar de consulta solta. Processo que se repete igual com todo aluno. **Rotina com hora pra atender e hora pra gerir.**"},
    {"k":"stmt","lab":"Uma pergunta pra hoje","H":"Se você parar 15 dias, [[o que acontece?]]","B":"Se a resposta é \"para tudo\", você tem um emprego que criou pra si mesmo. **Dá pra mudar isso sem largar o atendimento.**"},
    {"k":"final","H":"Pensa nisso [[essa semana.]]","B":FINAL_B},
  ]},
"c03-agenda-cheia": {
  "caption": """Agenda cheia pode ser sinal de preço baixo.

Exemplo ilustrativo:
60 consultas de R$ 150 = R$ 9 mil
30 programas de R$ 450 = R$ 13,5 mil

Metade das pessoas, mais faturamento e tempo pra acompanhar cada uma direito. Resultado melhor vira indicação e renovação.

Crescer de verdade é escolher pra quem você atende, quanto cobra e quanto tempo dedica a cada um."""+CTA,
  "slides": [
    {"k":"cover","photo":"computador.jpg","kicker":"Agenda cheia pode ser sinal de","big":"preço baixo.","bs":264,"sub":"Mais gente, mais cansaço e [[a mesma margem]] no fim do mês.","lab":"Mentalidade de empresário"},
    {"k":"stmt","H":"Lotou e o dinheiro [[não acompanhou?]]","B":"É o padrão de quem cresce no volume: mais aluno, mais cansaço, mesma margem. **A demanda está aí. O que trava é o modelo.**"},
    {"k":"stmt","H":"3 sinais de que [[é o modelo.]]","items":["Você não tem horário pra pensar no negócio.","Seu preço é o mesmo de 2 anos atrás.","Todo mês começa do zero."]},
    {"k":"red","lab":"Exemplo ilustrativo","H":"60 × R$ 150 = R$ 9 mil","nw":1,"hs":92,"big":"30 × R$ 450 = R$ 13,5 mil","bigs":92,"B":"**Metade das pessoas. Mais faturamento.** E tempo pra atender cada uma direito."},
    {"k":"stmt","lab":"Por que funciona","H":"Menos gente, [[mais perto.]]","B":"Com metade dos alunos você consegue acompanhar de verdade. **Resultado melhor vira indicação e renovação.**"},
    {"k":"dark","H":"Crescer é [[escolher.]]","B":"Escolher pra quem você atende, quanto cobra e quanto tempo dedica a cada um. **Quem decide isso é o dono do negócio.**"},
    {"k":"stmt","lab":"Faz a conta da sua agenda","H":"Quanto você ganha por hora [[de verdade?]]","B":"Some atendimento, mensagens, plano e ajustes. Divida o que entrou no mês por esse tempo. **O número costuma assustar.**"},
    {"k":"final","H":"Salva e faz a conta [[hoje.]]","B":FINAL_B},
  ]},
"c04-hora-real": {
  "caption": """Sua consulta custa R$ 200. Sua hora provavelmente vale menos da metade disso.

A consulta não termina quando a chamada acaba. Tem o plano, as mensagens, os ajustes, o retorno. Esse tempo também é seu, e ninguém está pagando por ele.

Exemplo ilustrativo: 4 horas por aluno. R$ 200 ÷ 4h = R$ 50 a hora, antes de imposto e ferramentas.

Duas saídas: precificar o pacote inteiro ou reduzir o tempo sem reduzir o cuidado.

Desafio: cronometra uma semana e me conta o resultado."""+CTA,
  "slides": [
    {"k":"cover","photo":"computador.jpg","kicker":"Sua consulta custa R$ 200.","big":"sua hora","bs":264,"sub":"provavelmente vale [[menos da metade]] disso.","lab":"A conta que quase ninguém faz"},
    {"k":"stmt","H":"A consulta não acaba [[na chamada.]]","B":"Tem o plano, as mensagens, os ajustes, o retorno. **Esse tempo também é seu, e ninguém está pagando por ele.**"},
    {"k":"stmt","lab":"Exemplo ilustrativo","H":"Pra onde vai [[o tempo.]]","items":["1h de consulta","1h montando o plano","1h30 de mensagens no mês","30min de ajustes"],"B":"**Total: 4 horas por aluno.**"},
    {"k":"red","lab":"Exemplo ilustrativo","H":"R$ 200 ÷ 4h","nw":1,"hs":180,"big":"= R$ 50 a hora.","bigs":156,"B":"E ainda sai imposto, plataforma e ferramentas. **A consulta de R$ 200 vira uma hora de R$ 40.**"},
    {"k":"stmt","lab":"Saída 1","H":"Precifique o [[pacote inteiro.]]","B":"Some todo o tempo que um aluno consome em 3 meses e coloque um preço que **pague esse tempo com margem.**"},
    {"k":"dark","lab":"Saída 2","H":"Menos tempo, [[mesmo cuidado.]]","B":"Material pronto pras dúvidas que se repetem, check-in por formulário, horário fixo pra mensagens. **Processo libera hora.**"},
    {"k":"stmt","lab":"Faz agora","H":"Cronometra [[uma semana.]]","B":"Anota cada minuto que você gasta por aluno fora da consulta. **Na sexta você vai saber quanto vale a sua hora.**"},
    {"k":"final","H":"Me conta o seu [[resultado.]]","B":FINAL_B},
  ]},
"c05-semana-1": {
  "caption": """O aluno decide se fica na semana 1, bem antes do retorno e do fim do plano.

Pagou e ficou dias sem notícia? É aí que nasce o arrependimento.

O que precisa acontecer:
1. Boas-vindas no mesmo dia do pagamento
2. Prazo claro de quando o plano chega
3. Uma vitória pequena nos primeiros 7 dias

Regra simples: no máximo 24 horas entre o pagamento e o seu primeiro contato.

Teste: compra o seu próprio serviço e anota o que você recebe e quando."""+CTA,
  "slides": [
    {"k":"cover","photo":"palco-tijolo.jpg","kicker":"O aluno decide se fica","big":"na semana 1.","bs":240,"sub":"Bem antes do retorno e do [[fim do plano.]]","lab":"A estrutura de uma boa consultoria online"},
    {"k":"stmt","H":"Pagou e ficou dias [[sem notícia?]]","B":"É aí que nasce o arrependimento. A pessoa estava empolgada e o silêncio esfria. **Quem esfria na semana 1 raramente renova.**"},
    {"k":"stmt","H":"O que precisa [[acontecer.]]","items":["Boas-vindas no mesmo dia do pagamento.","Prazo claro de quando o plano chega.","Uma vitória pequena nos primeiros 7 dias."]},
    {"k":"red","lab":"A regra","H":"24 horas.","hs":276,"B":"É o tempo máximo entre o pagamento e o seu primeiro contato. **Pode ser uma mensagem pronta, mas tem que chegar.**"},
    {"k":"stmt","lab":"A vitória pequena","H":"Uma meta que dá pra bater [[em 7 dias.]]","B":"Beber 2 litros de água, treinar 3 vezes, dormir antes da meia-noite. **Ele precisa sentir que já começou a dar certo.**"},
    {"k":"dark","H":"Primeira impressão [[vira renovação.]]","B":"Quem é bem recebido confia mais, segue melhor o plano e tem mais resultado. **Tudo isso aparece lá na frente, na hora de renovar.**"},
    {"k":"stmt","lab":"Faz o teste","H":"Compra o seu [[próprio serviço.]]","B":"Paga, espera e anota o que você recebe e quando. **Do lado de lá, a experiência costuma ser bem diferente.**"},
    {"k":"final","H":"Salva pra revisar [[a sua entrada.]]","B":FINAL_B},
  ]},
"c06-renovacao": {
  "caption": """Renovação se planeja, e começa no primeiro dia.

Mandar mensagem no fim do plano é tarde: se a pessoa chegou no último mês sem saber o que vem depois, a decisão de sair já foi tomada.

Como planejar:
1. Mostre a jornada inteira logo no início
2. Marque a evolução a cada mês
3. Apresente a próxima fase antes do fim

Exemplo ilustrativo: com 40 alunos, sair de 30% pra 60% de renovação são 12 alunos a mais por ciclo. Sem gastar um real pra trazer gente nova.

Qual é a sua taxa de renovação hoje?"""+CTA,
  "slides": [
    {"k":"cover","photo":"retrato.jpg","kicker":"Renovação","big":"se planeja.","bs":258,"sub":"E começa no [[primeiro dia]] do plano.","lab":"A estrutura de uma boa consultoria online"},
    {"k":"stmt","H":"Pedir no fim do plano [[é tarde.]]","B":"Se a pessoa chegou no último mês sem saber o que vem depois, a decisão de sair já foi tomada. **Você só fica sabendo agora.**"},
    {"k":"stmt","H":"Como [[planejar.]]","items":["Mostre a jornada inteira logo no início.","Marque a evolução a cada mês.","Apresente a próxima fase antes do fim."]},
    {"k":"red","lab":"Exemplo ilustrativo · 40 alunos","H":"De 30% pra 60%","nw":1,"hs":168,"big":"= 12 alunos a mais.","bigs":132,"B":"Por ciclo, **sem gastar um real pra trazer gente nova.** Por isso renovação vem antes de captação."},
    {"k":"stmt","lab":"A jornada","H":"Fase 1, fase 2, [[fase 3.]]","B":"Quando o aluno enxerga que existe um próximo passo, **renovar vira o próximo passo natural.**"},
    {"k":"dark","H":"Evolução que ele não vê [[não existe.]]","B":"Foto, medida, carga, peso, como se sente. Mostre o antes e o agora todo mês. **É isso que ele lembra na hora de decidir.**"},
    {"k":"stmt","lab":"Faz agora","H":"Qual é a sua taxa [[de renovação?]]","B":"Dos últimos 10 alunos que terminaram, quantos continuaram? **Se você não sabe o número, esse é o primeiro problema.**"},
    {"k":"final","H":"Salva pra planejar [[a próxima fase.]]","B":FINAL_B},
  ]},
"c07-4-numeros": {
  "caption": """Faturamento é só o placar. Quando ele cai, o problema começou semanas antes.

Os 4 números que todo consultor online deveria olhar toda semana:
1. Contatos novos
2. Quantos viraram venda
3. Alunos ativos
4. Quantos renovaram

Se as vendas caem, você sabe onde olhar: chegou menos gente ou converteu menos? São problemas diferentes, com soluções diferentes.

Uma planilha, 4 colunas, 10 minutos toda segunda."""+CTA,
  "slides": [
    {"k":"cover","photo":"palco-microfone.jpg","kicker":"Olhar só o faturamento é ver","big":"tarde demais.","bs":228,"sub":"Ele é o resultado. Esses [[4 números]] mostram antes.","lab":"Mentalidade de empresário"},
    {"k":"stmt","H":"Faturamento é [[só o placar.]]","B":"Quando ele cai, o problema começou semanas antes. **Quem olha só o placar descobre tarde.**"},
    {"k":"stmt","H":"Os 4 [[números.]]","hs":180,"items":["Contatos novos na semana.","Quantos viraram venda.","Alunos ativos.","Quantos renovaram."]},
    {"k":"red","lab":"Exemplo ilustrativo","H":"20 contatos × 25%","nw":1,"hs":144,"big":"= 5 vendas.","bigs":180,"B":"Se as vendas caem, você sabe onde olhar: **chegou menos gente ou converteu menos?** São problemas diferentes."},
    {"k":"stmt","lab":"Por que toda semana","H":"Uma semana dá pra corrigir. [[Um mês, não.]]","B":"Olhando toda semana você ajusta no meio do caminho, **antes de virar um mês ruim.**"},
    {"k":"dark","H":"Dono decide [[olhando número.]]","B":"\"O mês tá fraco\" não ajuda ninguém. \"A conversão caiu de 25% pra 12%\" mostra onde agir. **Com o número, a próxima ação fica óbvia.**"},
    {"k":"stmt","lab":"Faz agora","H":"Uma planilha, [[4 colunas.]]","B":"Toda segunda, 10 minutos. **Em um mês você vai conhecer o seu negócio melhor do que em um ano de feeling.**"},
    {"k":"final","H":"Salva e começa [[segunda.]]","B":FINAL_B},
  ]},
"c08-bastidor-placas": {
  "caption": """O que tem por trás dessas placas.

Muita gente vê a placa e pergunta qual foi o segredo. A resposta é meio sem graça: estrutura, montada peça por peça.

O que mudou no caminho:
1. Parei de vender consulta avulsa e passei a vender acompanhamento.
2. Coloquei processo na entrada, na entrega e na renovação.
3. Montei um time pra eu deixar de ser o gargalo.
4. Passei a olhar os números toda semana.

Hoje são +2 mil transformações e +200 alunos ativos no meu time.

Na quinta eu falei que faturamento é só o placar. A placa também é. O jogo foi jogado antes, nos bastidores.

É esse caminho que eu passo na mentoria pra treinador e nutricionista que já atende e quer escalar."""+CTA,
  "slides": [
    {"k":"cover","photo":"trofeus-edit.jpg","phstyle":"width:1250px;background-position:50% 10%","kicker":"O que tem por trás","big":"das placas.","bs":250,"sub":"Estrutura, processo e [[número toda semana.]]","lab":"Bastidores"},
    {"k":"stmt","H":"Toda placa tem [[um bastidor.]]","B":"Muita gente vê a placa e pergunta qual foi o segredo. **A resposta é meio sem graça: estrutura, montada peça por peça.**"},
    {"k":"stmt","H":"O que mudou [[no caminho.]]","items":["Vender acompanhamento, sem consulta avulsa.","Processo na entrada, entrega e renovação.","Time, pra eu deixar de ser o gargalo.","Números olhados toda semana."]},
    {"k":"red","lab":"Hoje","H":"+2 mil transformações","nw":1,"hs":120,"big":"+200 alunos ativos.","bigs":150,"B":"No meu time, com processo e número toda semana. **Sem eu precisar estar em todo atendimento.**"},
    {"k":"stmt","lab":"O que ninguém vê","H":"A placa também [[é placar.]]","B":"Na quinta eu falei que faturamento é só o placar. **O jogo foi jogado antes:** na entrada, no acompanhamento, na renovação."},
    {"k":"dark","H":"A estrutura [[vem primeiro.]]","B":"Quem espera faturar pra depois se organizar fica preso na agenda. **Primeiro a estrutura. O número vem atrás.**"},
    {"k":"stmt","lab":"Por que eu conto isso","H":"É isso que [[eu ensino.]]","B":"Na mentoria eu passo esse caminho pra treinador e nutricionista que já atende e quer escalar. **No seu negócio, com os seus números.**"},
    {"k":"final","H":"Quer montar [[a sua?]]","B":FINAL_B},
  ]},
"c18-preco": {
  "caption": """Seu aluno paga R$ 150 e você atende como se fosse R$ 1.500?

Preço baixo não atrai o aluno certo. Atrai quem compara só o valor e some no primeiro obstáculo. E ainda te deixa sem tempo pra entregar bem.

Antes de mexer no preço, olha 3 coisas:
1. O que o aluno recebe de verdade: plano, acompanhamento, ajustes, suporte.
2. Quanto do seu tempo cada aluno consome por mês.
3. O resultado que ele leva. É isso que ele paga, não as horas.

Cobrar pelo valor da entrega é montar uma entrega que justifique o preço, e saber explicar isso na hora da venda.

Quanto vale, pro seu aluno, o resultado que você entrega hoje?"""+CTA,
  "slides": [
    {"k":"cover","kicker":"Seu aluno paga pouco e você","big":"entrega muito?","bs":232,"sub":"Preço baixo não atrai [[o aluno certo.]]","lab":"Preço"},
    {"k":"stmt","H":"Preço baixo [[não protege.]]","B":"Atrai quem compara só o valor e some no primeiro obstáculo. **E ainda te deixa sem tempo pra entregar bem.**"},
    {"k":"stmt","H":"Antes de mexer no preço, [[olha 3 coisas.]]","hs":150,"items":["O que o aluno recebe de verdade.","Quanto do seu tempo ele consome.","O resultado que ele leva."]},
    {"k":"red","lab":"Exemplo ilustrativo","H":"R$ 150 × 40 alunos","nw":1,"hs":132,"big":"= R$ 6.000.","bigs":170,"B":"Com 40 alunos pra acompanhar. **Com R$ 300, 20 alunos faturam o mesmo e você tem o dobro de tempo por aluno.**"},
    {"k":"stmt","lab":"O que ele paga","H":"Ele não paga [[a sua hora.]]","B":"Paga o resultado que leva pra casa. **Se a entrega muda a vida dele, o preço fala disso.**"},
    {"k":"dark","H":"Preço sobe quando a entrega [[também sobe.]]","B":"Mais acompanhamento, mais ajuste, mais clareza no processo. **Aí você explica o valor sem pedir desculpa.**"},
    {"k":"stmt","lab":"Faz agora","H":"Quanto vale o resultado [[que você entrega?]]","B":"Escreve em uma frase o que o aluno ganha no fim do plano. **Se você não consegue, o preço baixo é só sintoma.**"},
    {"k":"final","H":"Salva pra rever [[o seu preço.]]","B":FINAL_B},
  ]},
"c19-lista-espera": {
  "caption": """Agenda cheia não é motivo pra recusar aluno.

Quando você diz "não tenho vaga" e para por aí, o interessado esfria e vai pro concorrente. Ou desiste de vez.

Uma lista de espera resolve três coisas:
1. Você não perde o contato de quem queria entrar.
2. Quando abre vaga, você já tem a venda quase fechada.
3. A fila mostra pro mercado que sua consultoria tem demanda.

Como montar:
- Peça nome e WhatsApp e avise quando abre vaga.
- Diga o prazo provável (ex.: próximo ciclo).
- Mantenha contato com conteúdo útil enquanto espera.

Quantas pessoas você já deixou escapar por falta de vaga?"""+CTA,
  "slides": [
    {"k":"cover","photo":"palco.jpg","kicker":"Agenda cheia não é","big":"dizer não.","bs":260,"sub":"Quem recebe um não [[some.]] Quem entra na fila volta.","lab":"Lista de espera"},
    {"k":"stmt","H":"\"Não tenho vaga\" e [[acabou?]]","B":"O interessado esfria e vai procurar outro. **Você acabou de perder uma venda que estava pronta.**"},
    {"k":"stmt","H":"Lista de espera [[resolve 3 coisas.]]","hs":150,"items":["Você guarda o contato de quem queria entrar.","Quando abre vaga, a venda já está quase fechada.","A fila mostra que existe demanda."]},
    {"k":"red","lab":"Exemplo ilustrativo","H":"10 por mês na fila","nw":1,"hs":132,"big":"= 3 a 5 alunos.","bigs":150,"B":"Se só uma parte converte quando abre vaga, **você já começa o ciclo com aluno entrando, sem gastar com captação.**"},
    {"k":"stmt","lab":"Como montar","H":"Nome, WhatsApp [[e prazo.]]","B":"Peça os dois contatos e diga **quando deve abrir a próxima vaga.** Prazo claro faz a pessoa esperar."},
    {"k":"dark","H":"Quem espera [[precisa de contato.]]","B":"Manda um conteúdo útil de vez em quando. **Quando abrir a vaga, ele já confia em você.**"},
    {"k":"stmt","lab":"Faz agora","H":"Quantos você [[já deixou escapar?]]","B":"Conta os últimos pedidos de vaga que você recusou. **Cada um poderia estar numa lista.**"},
    {"k":"final","H":"Salva e monta [[a sua fila.]]","B":FINAL_B},
  ]},
"c20-prova": {
  "caption": """Seu aluno emagreceu e você não tem prova nenhuma?

Resultado sem registro vira só memória. E memória não vende pra quem ainda não te conhece.

Como juntar prova sem esforço:
1. Foto e medidas no dia 1, assim a evolução existe desde o início.
2. Check-in a cada mês com os mesmos dados, no mesmo padrão.
3. Pede o depoimento no auge do resultado, quando o aluno está feliz.
4. Pede autorização antes de publicar qualquer coisa.

Registrar é rotina. Prova é consequência.

Quantos alunos seus já têm antes e depois organizado?"""+CTA,
  "slides": [
    {"k":"cover","photo":"retrato.jpg","kicker":"O resultado existe e você","big":"não registrou.","bs":210,"sub":"Memória não vende. [[Prova vende.]]","lab":"Prova de resultado"},
    {"k":"stmt","H":"Resultado sem registro [[vira memória.]]","B":"E memória não convence quem ainda não te conhece. **Quem não vê prova, não compra.**"},
    {"k":"stmt","H":"Como juntar prova [[sem sofrer.]]","hs":150,"items":["Foto e medidas no dia 1.","Check-in mensal, sempre no mesmo padrão.","Depoimento pedido no auge do resultado.","Autorização antes de publicar."]},
    {"k":"red","lab":"Exemplo ilustrativo","H":"30 alunos ativos","nw":1,"hs":132,"big":"= 30 histórias.","bigs":150,"B":"Registradas desde o dia 1. **Cada mês que passa sem registro é uma prova que você deixa de ter.**"},
    {"k":"stmt","lab":"Quando pedir","H":"Peça no auge, [[não no fim.]]","B":"Quando ele bate a meta e está feliz, **o depoimento sai natural.** Esperar o plano acabar é arriscar o silêncio."},
    {"k":"dark","H":"Registrar é rotina. [[Prova é consequência.]]","B":"Não precisa de estúdio. **Precisa de um padrão que se repete todo mês.**"},
    {"k":"stmt","lab":"Faz agora","H":"Quantos têm [[antes e depois?]]","B":"Abre a pasta dos seus alunos ativos e conta. **Esse número mostra o tamanho da sua prova hoje.**"},
    {"k":"final","H":"Salva pra montar [[a sua prova.]]","B":FINAL_B},
  ]},
}

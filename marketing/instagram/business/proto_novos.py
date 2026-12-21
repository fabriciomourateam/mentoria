# c18 Preço, c19 Lista de espera, c20 Prova: molde proto (fundo claro, objetos reais, escrita à mão), baseado em proto_desconto.
import os
import proto_hora as B
import proto_desconto as D
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = D.CSS
ORANGE, DARK = 4, 6
ROWS_Y = D.ROWS_Y
CTA = "\n\nComenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.\n\n#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital"


def line_svg():
    endx = X(8, 900)
    o = lambda x: X(ORANGE, x)
    d_ = lambda x: X(DARK, x)
    yb = 880
    d = f"M40,{LY} L{o(20)},{LY} C{o(80)},{LY} {o(80)},560 {o(160)},560 L{o(420)},560 C{o(470)},560 {o(450)},{yb} {o(520)},{yb} L{o(700)},{yb} C{o(780)},{yb} {o(800)},{yb - 30} {o(820)},{yb - 60} L{o(1040)},{yb - 60} C{o(1070)},{yb - 60} {o(1070)},{LY} {o(1080)},{LY} L{d_(140)},{LY} "
    d += f"M{d_(140)},{ROWS_Y[0]} L{d_(140)},{ROWS_Y[-1]} C{d_(140)},1110 {d_(180)},1110 {d_(260)},1110 L{d_(990)},1110 C{d_(1050)},1110 {d_(1050)},{LY} {d_(1090)},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    lt = f'<circle cx="{o(160)}" cy="560" r="13" fill="#140c06"/><circle cx="{o(520)}" cy="{yb}" r="13" fill="#fff"/>'
    lt += "".join(f'<circle cx="{d_(140)}" cy="{y}" r="15" fill="#FF9A3A"/>' for y in ROWS_Y)
    svg = D.line_svg.__code__  # (não usado) mantém import
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" clip-path="url(#co)"/>
{lt}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def msgs(lst):
    out = ""
    for k, t, tm in lst:
        if k == "sep":
            out += f'<div class="sep">{t}</div>'
        else:
            out += f'<div class="m{" o" if k == "o" else ""}" style="font-size:26px">{t}<em>{tm}</em></div>'
    return '<div class="hd"><i></i><div>Contato<small>online</small></div></div><div class="bd" style="gap:8px;padding:14px 20px">' + out + '</div>'


def slides(c):
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{c["serie"]}</div>'
        f'<div class="a" style="left:80px;top:210px;width:960px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">{c["hook"]}</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">{c["sub"]}</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    s.append(("", ch(2) +
        f'<div class="a lab" style="left:80px;top:250px">{c["l2"]}</div>'
        f'<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">{c["h2"]}</div>'
        f'<div class="a obj wa" style="left:70px;top:{LY + 35}px;width:720px">{msgs(c["chat"])}</div>'
        f'<div class="a hw" style="left:800px;top:880px;width:240px;font-size:60px;transform:rotate(-4deg)">{c["hw2"]}</div>'
        + arrow(790, 1130, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1300px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    opts = "".join(f'<div class="opt"><i>{l}</i>{t}</div>' for l, t in zip("ABC", c["opts"]))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        f'<div class="a H" style="left:80px;top:350px;width:920px;font-size:{c.get("fq", 104)}px">{c["q"]}</div>'
        f'<div class="a" style="left:80px;top:{LY + 80}px;width:520px;display:flex;flex-direction:column;gap:18px">{opts}</div>'
        '<div class="a hw" style="left:640px;top:1130px;width:400px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        f'<div class="a lab" style="left:80px;top:150px">{c["l4"]}</div>'
        f'<div class="a H" style="left:80px;top:190px;width:920px;font-size:{c.get("f4", 104)}px;color:#140c06">{c["t4"]}</div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        f'<div class="H" style="font-size:{c.get("f4b", 96)}px;color:#140c06">{c["b4"]}</div>'
        f'<div class="B" style="font-size:38px;color:#140c06;margin-top:26px"><b>{c["s4"]}</b></div></div>'))
    r1, r2 = c["calc"]
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        f'<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">{c["ans"]}</div>'
        f'<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">{c["b5"]}</div>'
        f'<div class="a obj calc" style="left:490px;top:360px;width:520px"><div class="t">{c["ct"]}</div>'
        f'<div class="row"><span>{r1[0]}</span><b>{r1[1]}</b></div><div class="row g"><span>{r2[0]}</span><b>{r2[1]}</b></div></div>'
        f'<div class="a hw" style="left:100px;top:1000px;width:480px;font-size:60px;transform:rotate(-4deg)">{c["hw5"]}</div>'
        + arrow(340, 1150, 200, 90)))
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 44}px;width:800px"><div class="H" style="font-size:44px"><span class="r">{k + 1}.</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:2px">{b}</div></div>' for k, ((h, b), y) in enumerate(zip(c["steps"], ROWS_Y)))
    s.append(("dark", ch(6) +
        f'<div class="a lab" style="left:80px;top:122px">{c["l6"]}</div>'
        f'<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">{c["h6"]}</div>' + txt))
    li = "".join(f'<div class="li" style="font-size:31px"><i></i>{t}</div>' for t in c["notes"])
    s.append(("", ch(7) +
        f'<div class="a lab" style="left:80px;top:150px">{c["l7"]}</div>'
        f'<div class="a H" style="left:80px;top:190px;width:960px;font-size:84px">{c["h7"]}</div>'
        f'<div class="a obj notes" style="left:90px;top:{LY - 20}px;width:680px">'
        f'<div class="top"><span>‹ Notas</span><span>OK</span></div><div class="t">{c["nt"]}</div><div class="d">{c["nd"]}</div>{li}</div>'
        f'<div class="a hw" style="left:800px;top:820px;width:260px;font-size:54px;transform:rotate(4deg)">{c["hw7"]}</div>'
        '<div class="a hw" style="left:800px;top:1120px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>usar ✓</div>'))
    s.append(("", ch(8) +
        f'<div class="a H" style="left:80px;top:190px;width:920px;font-size:104px;line-height:1.22">{c["h8"]}</div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


def build(c):
    out = os.path.join(HERE, c["dir"])
    os.makedirs(out, exist_ok=True)
    secs = "".join(f'<section class="s {cls}" style="left:{i * W}px">{h}</section>' for i, (cls, h) in enumerate(slides(c)))
    giant = f'<div class="giant" style="top:430px;font-size:{c.get("gs", 262)}px">{c["giant"]}<span class="r">.</span></div>'
    doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
           '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
           f'<style>{CSS}</style></head><body><div id="pano">{secs}{line_svg()}{giant}</div>'
           '<script>document.fonts.ready.then(()=>{document.body.dataset.ready="1"})</script></body></html>')
    open(os.path.join(out, "index.html"), "w").write(doc)
    open(os.path.join(out, "legenda.txt"), "w").write(c["caption"] + CTA)
    print("ok", out)


POSTS = [
{"dir": "c18-preco", "serie": "A conta que ninguém faz #9", "giant": "PREÇO", "gs": 290,
 "hook": "Seu aluno paga R$ 150 e você atende como se fosse R$ 1.500?",
 "sub": f'Preço baixo atrai {circ("só quem", 9.6)} compara valor.',
 "l2": "A conversa de sempre", "h2": 'Quanto <span class="r">custa?</span>',
 "chat": [("", "quanto custa o acompanhamento?", "10:12"), ("o", "R$ 150 por mês", "10:13"), ("", "barato! fechado", "10:13"), ("sep", "2 meses depois", ""), ("", "dá pra você me responder o dia todo?", "23:48")],
 "hw2": "barato<br>chama<br>muita<br>cobrança.",
 "q": 'Chuta: 40 alunos a R$ 150 ou 20 a R$ 300. <span class="r">Quem fatura mais?</span>', "opts": ["Os 40", "Os 20", "Dá igual"],
 "l4": "Exemplo ilustrativo", "t4": 'R$ 150 × 40 <span style="color:#fff">= R$ 6.000.</span>', "f4": 104,
 "b4": "R$ 300 × 20 = R$ 6.000.", "s4": "Mesmo faturamento, metade dos alunos pra acompanhar.",
 "ans": 'Letra <span class="r">C.</span>', "b5": "O faturamento é o mesmo. <b>Muda o tempo que sobra por aluno.</b>", "ct": "Faturamento por mês",
 "calc": [("40 alunos × R$ 150", "= R$ 6.000"), ("20 alunos × R$ 300", "= R$ 6.000")], "hw5": "o dobro de tempo<br>pra entregar bem.",
 "l6": "Antes de mexer no preço", "h6": 'Confere <span class="r">isso.</span>',
 "steps": [("Entrega", "O que o aluno recebe de verdade."), ("Tempo", "Quanto do seu tempo cada um consome."), ("Resultado", "O que ele leva pra casa."), ("Prova", "Mostra o antes e depois."), ("Reajuste", "Sobe primeiro pros alunos novos.")],
 "l7": "Cola do lado do WhatsApp", "h7": 'Pra explicar <span class="r">o valor.</span>', "nt": "Por que esse preço", "nd": "valor antes do preço",
 "notes": ["Acompanhamento toda semana", "Ajuste do plano quando precisar", "Acesso direto a mim", "Foco no seu resultado"], "hw7": "valor antes<br>do preço",
 "h8": 'Quanto vale o resultado <span class="r">que você entrega?</span>',
 "caption": """Seu aluno paga R$ 150 e você atende como se fosse R$ 1.500?

Preço baixo não protege. Atrai quem compara só o valor e some no primeiro obstáculo. E ainda te deixa sem tempo pra entregar bem.

Exemplo ilustrativo: 40 alunos a R$ 150 faturam R$ 6.000. 20 alunos a R$ 300 faturam o mesmo, com metade dos alunos pra acompanhar.

Antes de mexer no preço, confere:
1. O que o aluno recebe de verdade.
2. Quanto do seu tempo cada um consome.
3. O resultado que ele leva pra casa.
4. Se você mostra prova (antes e depois).
5. Sobe primeiro pros alunos novos.

Quanto vale o resultado que você entrega?"""},
{"dir": "c19-lista-espera", "serie": "A conta que ninguém faz #10", "giant": "FILA", "gs": 300,
 "hook": "Agenda cheia e você respondeu “não tenho vaga”?",
 "sub": f'Um não esfria. {circ("Uma lista", 9.6)} de espera faz voltar.',
 "l2": "A conversa que perde venda", "h2": 'Sem <span class="r">vaga?</span>',
 "chat": [("", "oi, quero entrar na consultoria", "15:20"), ("o", "no momento estou sem vaga 😕", "15:41"), ("", "tudo bem, obrigado", "15:42"), ("sep", "3 semanas depois", ""), ("", "acabei fechando com outro profissional", "09:05")],
 "hw2": "o não<br>custou<br>um aluno.",
 "q": 'Chuta: de 10 pessoas que ouvem “sem vaga”, <span class="r">quantas voltam?</span>', "fq": 88, "opts": ["Quase todas", "Metade", "Poucas"],
 "l4": "Exemplo ilustrativo", "t4": '10 pessoas na fila <span style="color:#fff">por mês.</span>', "f4": 100,
 "b4": "= 3 a 5 alunos.", "s4": "No próximo ciclo, sem gastar um real com captação.",
 "ans": 'Letra <span class="r">C.</span>', "b5": "Quase ninguém volta sozinho. <b>Quem entra na fila volta quando você chama.</b>", "ct": "Contatos guardados",
 "calc": [("Sem lista de espera", "= 0"), ("Com lista de espera", "= 10")], "hw5": "contato guardado<br>é venda futura.",
 "l6": "Como montar", "h6": 'Faz <span class="r">assim.</span>',
 "steps": [("Pede o contato", "Nome e WhatsApp, antes do não."), ("Diz o prazo", "Ex.: abre no próximo ciclo."), ("Avisa quando abrir", "Mensagem direta, na hora."), ("Mantém contato", "Conteúdo útil enquanto espera."), ("Fecha a fila primeiro", "Quem esperou já confia em você.")],
 "l7": "Cola do lado do WhatsApp", "h7": 'Quando <span class="r">sem vaga.</span>', "nt": "Resposta pra sem vaga", "nd": "não perde o contato",
 "notes": ["No momento estou sem vaga", "Posso te colocar na lista de espera", "Me passa nome e WhatsApp", "Te aviso assim que abrir"], "hw7": "um não vira<br>um ‘te aviso’",
 "h8": 'Quantas pessoas você já deixou <span class="r">escapar?</span>',
 "caption": """Agenda cheia e você respondeu "não tenho vaga"?

Um não esfria o interessado. Uma lista de espera faz ele voltar quando você chama.

Exemplo ilustrativo: 10 pessoas na fila por mês podem virar 3 a 5 alunos no próximo ciclo, sem gastar com captação.

Como montar:
1. Pede nome e WhatsApp, antes do não.
2. Diz o prazo provável de abertura.
3. Avisa quando abrir vaga.
4. Mantém contato com conteúdo útil enquanto espera.
5. Fecha a fila primeiro: quem esperou já confia em você.

Quantas pessoas você já deixou escapar por falta de vaga?"""},
{"dir": "c20-prova", "serie": "A conta que ninguém faz #11", "giant": "PROVA", "gs": 290,
 "hook": "Seu aluno emagreceu e você não tem prova nenhuma?",
 "sub": f'Resultado sem registro vira {circ("só memória", 9.6)}.',
 "l2": "A conversa de sempre", "h2": 'Cadê o <span class="r">antes?</span>',
 "chat": [("", "você tem resultado de alunos?", "11:02"), ("o", "tenho vários!", "11:03"), ("", "pode me mandar?", "11:03"), ("sep", "10 minutos procurando", ""), ("o", "vou achar e já te envio…", "11:14")],
 "hw2": "sem registro,<br>sem venda.",
 "q": 'Chuta: qual o melhor momento pra <span class="r">pedir depoimento?</span>', "opts": ["No fim", "No auge", "Se ele pedir"],
 "l4": "Exemplo ilustrativo", "t4": '30 alunos ativos, <span style="color:#fff">1 registro no dia 1.</span>', "f4": 92,
 "b4": "= 30 histórias.", "s4": "Cada mês sem registro é uma prova a menos.",
 "ans": 'Letra <span class="r">B.</span>', "b5": "No auge, o aluno está feliz e <b>o depoimento sai natural.</b>", "ct": "Quando pedir",
 "calc": [("No fim do plano", "= promessa"), ("No auge do resultado", "= depoimento")], "hw5": "pede quando<br>ele está feliz.",
 "l6": "Registra assim", "h6": 'Faz <span class="r">isso.</span>',
 "steps": [("Dia 1", "Foto e medidas, antes de começar."), ("Todo mês", "Check-in no mesmo padrão."), ("No auge", "Pede o depoimento na hora."), ("Autorização", "Pergunta antes de publicar."), ("Uma pasta", "Um lugar só pra cada aluno.")],
 "l7": "Cola do lado do check-in", "h7": 'Check-in <span class="r">mensal.</span>', "nt": "Check-in do mês", "nd": "mesmo padrão sempre",
 "notes": ["Foto de frente, lado e costas", "Peso e medidas", "Como se sente (0 a 10)", "Posso usar seu resultado?"], "hw7": "registrar é<br>rotina.",
 "h8": 'Quantos alunos têm <span class="r">antes e depois?</span>',
 "caption": """Seu aluno emagreceu e você não tem prova nenhuma?

Resultado sem registro vira só memória. E memória não vende pra quem ainda não te conhece.

Pede depoimento no auge do resultado, quando o aluno está feliz. No fim do plano a emoção já passou.

Como registrar:
1. Dia 1: foto e medidas.
2. Todo mês: check-in no mesmo padrão.
3. No auge: pede o depoimento.
4. Pergunta antes de publicar qualquer coisa.
5. Uma pasta por aluno.

Quantos alunos seus têm antes e depois organizado?"""},
]

if __name__ == "__main__":
    for c in POSTS:
        build(c)

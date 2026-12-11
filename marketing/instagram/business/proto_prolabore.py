# "Pró-labore" (A conta que ninguém faz #6) no estilo LEVE + recursos disruptivos.
# Linha: no laranja se divide em 3 destinos do dinheiro; no escuro, 3 caminhos.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c13-prolabore")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #6"
GIANT = '<div class="giant" style="top:430px;font-size:250px">SALÁRIO<span class="r">.</span></div>'

CSS = Wh.CSS + """
.bank{background:#fff;border-radius:30px;box-shadow:0 24px 50px rgba(60,30,10,.16);padding:24px 28px;transform:rotate(-2deg)}
.bank .t{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#8e8e93;margin-bottom:6px}
.bank .row{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-top:1px solid #f0ebe3;font-size:28px}
.bank .row span{font-weight:600} .bank .row small{display:block;font-size:18px;color:#8e8e93;font-weight:500}
.bank .in{color:#1f8a4c;font-weight:800} .bank .out{color:#17110c;font-weight:700}
.hol{background:#fffdf8;border:2px solid #e6ddd2;border-radius:18px;padding:26px 30px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(2deg);font-family:"Space Mono",monospace;font-size:26px;color:#2a221c}
.hol .h{font-family:Anton,sans-serif;font-size:44px;text-transform:uppercase;color:#17110c;margin-bottom:10px}
.hol .r{display:flex;justify-content:space-between;padding:8px 0;border-bottom:2px dashed #d8cfc3;background:none;-webkit-text-fill-color:initial;color:inherit;filter:none}
.hol .r b{color:#17110c}
"""


def line_svg():
    endx = X(8, 900)
    f0, f1 = X(DARK, 60), X(DARK, 1020)
    br = [LY - 200, LY, LY + 200]
    d = f"M40,{LY} L{X(ORANGE, 160)},{LY} "
    s0 = X(ORANGE, 160)
    ends = [(X(ORANGE, 640), LY - 190), (X(ORANGE, 640), LY), (X(ORANGE, 640), LY + 190)]
    for ex, ey in ends:
        d += f"M{s0},{LY} C{s0 + 160},{LY} {s0 + 160},{ey} {s0 + 320},{ey} L{ex},{ey} "
    d += f"M{X(ORANGE, 640)},{LY} L{f0},{LY} "
    for y in br:
        d += f"M{f0},{LY} C{f0 + 80},{LY} {f0 + 80},{y} {f0 + 170},{y} L{f1 - 170},{y} C{f1 - 80},{y} {f1 - 80},{LY} {f1},{LY} "
    d += f"M{f1},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    labs = [("1º SEU SALÁRIO", "#fff"), ("2º CUSTOS E IMPOSTOS", "#140c06"), ("3º CAIXA DA EMPRESA", "#140c06")]
    lt = "".join(f'<circle cx="{ex}" cy="{ey}" r="14" fill="{c}"/><text x="{ex + 30}" y="{ey + (-26 if ey == LY else 14)}" font-family="Anton" font-size="40" fill="{c}">{t}</text>'
                 for (ex, ey), (t, c) in zip(ends, labs))
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="12" stroke-linecap="round" clip-path="url(#co)"/>
{lt}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Se você fica com o que sobra no fim do mês, você ainda não tem</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Pró-labore é o salário fixo do dono. E ele sai {circ("primeiro", 10.4)}.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    rows = [("Pix recebido", "aluno · plano trimestral", "+ 870,00", "in"), ("Mercado", "", "− 412,30", "out"),
            ("Plataforma de treino", "assinatura", "− 199,00", "out"), ("iFood", "", "− 86,90", "out"),
            ("Pix recebido", "aluno · renovação", "+ 650,00", "in"), ("Academia", "mensalidade", "− 149,00", "out")]
    bank = ('<div class="t"><span>Conta pessoal</span><span>hoje</span></div>' + "".join(
        f'<div class="row"><span>{a}<small>{b}</small></span><span class="{c}">{v}</span></div>' for a, b, v, c in rows))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">Onde o dinheiro mora</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Uma conta só <span class="r">pra tudo?</span></div>'
        f'<div class="a obj bank" style="left:80px;top:{LY + 40}px;width:680px">{bank}</div>'
        '<div class="a hw" style="left:790px;top:840px;width:270px;font-size:56px;transform:rotate(-4deg)">quanto a<br>consultoria<br>lucrou?<br>ninguém sabe.</div>'
        + arrow(770, 1130, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1300px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:116px">Chuta: qual a <span class="r">ordem certa?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 50}px;width:920px;display:flex;flex-direction:column;gap:18px">'
        '<div class="opt" style="font-size:40px"><i>A</i>Pago as contas e fico com o que sobra</div>'
        '<div class="opt" style="font-size:40px"><i>B</i>Tiro meu salário e a empresa vive com o resto</div>'
        '<div class="opt" style="font-size:40px"><i>C</i>Depende do mês</div></div>'
        '<div class="a hw" style="left:560px;top:1185px;width:480px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Todo mês, na mesma ordem</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">Entrou dinheiro. <span style="color:#fff">Três destinos.</span></div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        '<div class="H" style="font-size:96px;color:#140c06">Você também é custo.</div>'
        '<div class="B" style="font-size:38px;color:#140c06;margin-top:8px">O seu salário entra no planejamento <b>antes de qualquer outra despesa.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">B.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">Você vira <b>funcionário do seu próprio negócio.</b></div>'
        '<div class="a obj hol" style="left:490px;top:300px;width:550px"><div class="h">Pró-labore</div>'
        '<div class="r"><span>Empresa</span><b>Sua consultoria</b></div>'
        '<div class="r"><span>Pagar a</span><b>Você</b></div>'
        '<div class="r"><span>Valor</span><b>fixo</b></div>'
        '<div class="r"><span>Data</span><b>' + "todo " + circ("dia 5", 11.2) + '</b></div></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">mês bom ou<br>mês fraco.</div>'
        + arrow(340, 1140, 200, 90)))
    rows6 = [("1.", "Duas contas: a sua e a da empresa", "O dinheiro do aluno entra na conta do negócio."),
             ("2.", "Pró-labore fixo, todo mês", "Um valor que o negócio aguenta pagar sempre."),
             ("3.", "O resto fica no caixa", "Reserva pro mês fraco e pra investir.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 112}px;width:780px"><div class="H" style="font-size:44px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:4px">{b}</div></div>' for (n, h, b), y in zip(rows6, [LY - 200, LY, LY + 200]))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">Como separar</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Dono com <span class="r">salário.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz essa semana</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Separa as <span class="r">contas.</span></div>'
        f'<div class="a obj notes" style="left:110px;top:{LY + 40}px;width:640px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Meu pró-labore</div><div class="d">combina os detalhes com o seu contador</div>'
        '<div class="li"><i></i>Conta só do negócio</div><div class="li"><i></i>Valor fixo que cabe todo mês</div>'
        '<div class="li"><i></i>Dia certo pra transferir</div><div class="li"><i></i>Resto fica no caixa</div></div>'
        '<div class="a hw" style="left:790px;top:880px;width:270px;font-size:54px;transform:rotate(4deg)">primeiro<br>você, depois<br>o resto</div>'
        '<div class="a hw" style="left:790px;top:1150px;width:270px;font-size:46px;transform:rotate(-3deg)">salva pra<br>fazer essa<br>semana ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Quanto você lucrou <span class="r">mês passado?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Se você fica com o que sobra no fim do mês, você ainda não tem salário.

Pró-labore é o salário fixo do dono. E ele sai primeiro: entrou dinheiro, você separa o seu, paga custos e impostos e o resto fica no caixa da empresa.

Como começar:
1. Duas contas: a sua e a do negócio (o dinheiro do aluno entra na do negócio)
2. Um pró-labore fixo, num valor que a consultoria aguenta pagar todo mês
3. O que sobra fica no caixa, pra mês fraco e pra investir

Com isso você finalmente enxerga quanto a consultoria lucra de verdade. Os detalhes (valor, imposto) vale combinar com o seu contador.

Você sabe quanto a sua consultoria lucrou mês passado?

Comenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.

#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital"""


def build():
    os.makedirs(OUT, exist_ok=True)
    secs = "".join(f'<section class="s {cls}" style="left:{i * W}px">{h}</section>' for i, (cls, h) in enumerate(slides()))
    doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
           '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
           f'<style>{CSS}</style></head><body><div id="pano">{secs}{line_svg()}{GIANT}</div>'
           '<script>document.fonts.ready.then(()=>{document.body.dataset.ready="1"})</script></body></html>')
    open(os.path.join(OUT, "index.html"), "w").write(doc)
    open(os.path.join(OUT, "legenda.txt"), "w").write(CAPTION)
    print("ok", OUT)


if __name__ == "__main__":
    build()

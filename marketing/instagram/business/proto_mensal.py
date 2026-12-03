# "Plano mensal" (A conta que ninguém faz #4) no estilo LEVE + recursos disruptivos.
# Linha: no slide laranja se divide em duas (trimestral segue reta, mensal despenca no mês 2);
# no escuro vira 3 caminhos. Capa com objeto (notificação de cancelamento).
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c11-plano-mensal")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #4"
GIANT = '<div class="giant" style="top:440px;font-size:250px">MÊS <span class="r">2.</span></div>'

CSS = Wh.CSS + """
.notif{background:rgba(255,255,255,.92);border-radius:24px;padding:18px 22px;box-shadow:0 18px 40px rgba(60,30,10,.16);display:flex;gap:16px;align-items:center;transform:rotate(-2deg)}
.notif i{width:56px;height:56px;border-radius:14px;background:linear-gradient(135deg,#F2581F,#FF9A3A);flex:0 0 56px;display:grid;place-items:center;color:#fff;font-style:normal;font-family:Anton;font-size:30px}
.notif b{display:block;font-size:20px;color:#8e8e93;font-weight:600;text-transform:uppercase;letter-spacing:.04em}
.notif span{font-size:34px;font-weight:700;line-height:1.2}
.sheet{background:#fff;border-radius:22px;box-shadow:0 24px 50px rgba(60,30,10,.16);overflow:hidden;transform:rotate(2deg);font-size:36px}
.sheet .hd{background:#1d6f42;color:#fff;font-weight:700;padding:14px 22px;font-size:24px}
.sheet table{border-collapse:collapse;width:100%}
.sheet td,.sheet th{border:1px solid #e3e3e3;padding:12px 14px;text-align:center}
.sheet th{background:#f3f3f3;font-size:26px;color:#555}
.sheet td:first-child{text-align:left;font-weight:700}
.sheet .bad{color:#c0392b;font-weight:800} .sheet .ok{color:#1d6f42;font-weight:800}
.plans{display:flex;flex-direction:column;gap:14px}
.plan{background:#fff;border-radius:22px;padding:20px 26px;box-shadow:0 14px 30px rgba(60,30,10,.12);display:flex;align-items:center;gap:18px;border:2.5px solid transparent}
.plan.top{border-color:#F2581F;transform:scale(1.04)}
.plan .n{font-family:Anton;font-size:46px;text-transform:uppercase;flex:1}
.plan .n small{display:block;font-family:Inter;font-size:22px;font-weight:600;color:#8e8e93;text-transform:none}
.plan .p{font-family:Anton;font-size:46px;white-space:nowrap}
.plan .tag{position:absolute;top:-16px;right:24px;background:#F2581F;color:#fff;font-size:18px;font-weight:800;padding:4px 12px;border-radius:999px;text-transform:uppercase}
"""


def line_svg():
    s0, s1 = X(ORANGE, 110), X(ORANGE, 980)
    f0, f1 = X(DARK, 60), X(DARK, 1020)
    br = [LY - 200, LY, LY + 200]
    endx = X(8, 900)
    m2 = X(ORANGE, 400)
    d = f"M40,{LY} L{X(8, 0) if False else f0},{LY} "
    for y in br:
        d += f"M{f0},{LY} C{f0 + 80},{LY} {f0 + 80},{y} {f0 + 170},{y} L{f1 - 170},{y} C{f1 - 80},{y} {f1 - 80},{LY} {f1},{LY} "
    d += f"M{f1},{LY} L{endx},{LY} L{endx},{LY + 95}"
    drop = f"M{s0},{LY} C{m2 - 120},{LY} {m2 - 60},{LY + 10} {m2},{LY + 120} S{m2 + 220},{LY + 230} {s1},{LY + 250}"
    ox = X(ORANGE, 0)
    mk = lambda x, t: (f'<line x1="{x}" y1="{LY - 30}" x2="{x}" y2="{LY + 30}" stroke="#140c06" stroke-width="4"/>'
                       f'<text x="{x}" y="{LY + 62}" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="24" fill="#140c06">{t}</text>')
    marks = mk(X(ORANGE, 110), "MÊS 1") + mk(m2, "MÊS 2") + mk(X(ORANGE, 690), "MÊS 3")
    labels = (f'<text x="{s1}" y="{LY - 20}" text-anchor="end" font-family="Anton" font-size="40" fill="#fff">TRIMESTRAL · 30</text>'
              f'<text x="{s1}" y="{LY + 300}" text-anchor="end" font-family="Anton" font-size="40" fill="#140c06">MENSAL · 15</text>'
              f'<circle cx="{s1}" cy="{LY + 250}" r="14" fill="#140c06"/>')
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<g fill="none" clip-path="url(#co)"><path d="{d}" stroke="#fff" stroke-width="16"/><path d="{drop}" stroke="#140c06" stroke-width="12" stroke-dasharray="26 18" stroke-linecap="round"/></g>
{marks}{labels}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:48px;line-height:1.12;font-weight:700;letter-spacing:-.025em">O aluno do plano mensal costuma sair no</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:76px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'bem {circ("antes", 4.1)} do resultado aparecer.</div>'
        '<div class="a obj notif" style="left:90px;top:990px;width:780px;font-size:1.1em"><i>!</i><div><b>Pagamento · agora</b><span>Aluno não renovou o plano mensal</span></div></div>'
        '<div class="a hw" style="left:830px;top:1180px;font-size:58px">arrasta →</div>'))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">O mês 1 é a parte difícil</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Adaptação, rotina nova <span class="r">e fome.</span></div>'
        f'<div class="a obj wa" style="left:70px;top:{LY + 60}px;width:690px">'
        '<div class="hd"><i></i><div>Aluno<small>online</small></div></div>'
        '<div class="bd"><div class="m">Fabricio, esse mês foi puxado... não vi tanta diferença ainda<em>30/01</em></div>'
        '<div class="m">vou dar uma pausa e volto depois<em>30/01</em></div></div></div>'
        '<div class="a hw" style="left:790px;top:840px;width:270px;font-size:58px;transform:rotate(-4deg)">saiu um<br>mês antes<br>da parte<br>boa.</div>'
        + arrow(770, 1110, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar · 30 alunos no mensal</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:112px">Chuta: quantos <span class="r">ficam no mês 2?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:600px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt"><i>A</i>25 alunos</div><div class="opt"><i>B</i>20 alunos</div><div class="opt"><i>C</i>15 alunos</div></div>'
        '<div class="a hw" style="left:720px;top:900px;width:320px;font-size:58px;transform:rotate(-5deg)">comenta<br>seu chute<br>e arrasta</div>'
        + arrow(800, 1120, 120, 110)))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo · 50% de saída no mensal</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">30 alunos <span style="color:#fff">entram.</span></div>'
        '<div class="a" style="left:80px;top:1040px;width:920px">'
        '<div class="H" style="font-size:96px;color:#140c06">Metade sai no mês 2.</div>'
        '<div class="B" style="font-size:36px;color:#140c06;margin-top:8px">No trimestral, <b>os 30 seguem até o fim do ciclo</b> e chegam no resultado.</div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:400px;font-size:38px">E todo mês você precisa <b>repor quem saiu.</b></div>'
        '<div class="a obj sheet" style="left:460px;top:470px;width:590px"><div class="hd">alunos-ativos.xlsx</div><table>'
        '<tr><th></th><th>Mês 1</th><th>Mês 2</th><th>Mês 3</th></tr>'
        '<tr><td>Mensal</td><td>30</td><td class="bad">' + circ("15", 5.2) + '</td><td class="bad">12</td></tr>'
        '<tr><td>Trimestral</td><td>30</td><td class="ok">30</td><td class="ok">30</td></tr></table></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">15 vagas pra<br>encher de novo.</div>'
        + arrow(360, 1140, 200, 90)))
    rows = [("1.", "Venda o resultado de 3 meses", "O aluno compra a transformação inteira."),
            ("2.", "Trimestral e semestral primeiro", "São as opções que você apresenta antes."),
            ("3.", "Mensal mais caro, a exceção", "Existe, mas sai mais caro por mês.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 112}px;width:780px"><div class="H" style="font-size:48px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:4px">{b}</div></div>' for (n, h, b), y in zip(rows, [LY - 200, LY, LY + 200]))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">Como vender ciclo</div>'
        '<div class="a H" style="left:80px;top:185px;width:920px;font-size:120px">Três <span class="r">mudanças.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Reorganiza a sua <span class="r">tabela de planos.</span></div>'
        f'<div class="a obj plans" style="left:90px;top:{LY + 40}px;width:680px">'
        '<div class="plan top" style="position:relative"><div class="tag">mais escolhido</div><div class="n">Trimestral<small>3x no cartão</small></div><div class="p">R$ 290</div></div>'
        '<div class="plan"><div class="n">Semestral<small>6x no cartão</small></div><div class="p">R$ 250</div></div>'
        '<div class="plan" style="opacity:.75"><div class="n">Mensal<small>sem fidelidade</small></div><div class="p">R$ 350</div></div></div>'
        '<div class="a hw" style="left:800px;top:820px;width:260px;font-size:54px;transform:rotate(4deg)">copia a<br>lógica,<br>não o<br>preço</div>'
        '<div class="a hw" style="left:800px;top:1140px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>ajustar<br>hoje ✓</div>'
        '<div class="a lab" style="left:90px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">valores ilustrativos</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Qual plano mais vende <span class="r">na sua consultoria?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Plano mensal é um convite pra desistir no mês 2.

O resultado de verdade aparece entre o 2º e o 3º mês. Se o plano acaba no mês 1, você entrega a parte mais difícil (adaptação, rotina nova, fome) e o aluno sai antes de ver a parte boa.

Como vender ciclo:
1. Venda o resultado de 3 meses, com começo, meio e fim
2. Trimestral e semestral como padrão
3. Mensal mais caro, como exceção

Exemplo ilustrativo: 30 alunos no mensal com 50% de saída viram 15 no mês 2. No trimestral, os 30 seguem até o fim do ciclo.

Qual plano mais vende na sua consultoria hoje?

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

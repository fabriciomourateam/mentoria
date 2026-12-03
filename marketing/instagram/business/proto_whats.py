# "Responder na hora" (A conta que ninguém faz #2) no estilo LEVE + recursos disruptivos.
# Reusa CSS e helpers do proto_hora. Linha: vira a régua do dia (0h–24h) no slide laranja e se divide em 3 no escuro.
# Uso: python3 proto_whats.py ; render: node <r1.cjs> c09-whatsapp ; reels: REEL_MOD=proto_whats python3 reel_hora.py
import os, math
import proto_hora as B
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c09-whatsapp")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #2"
GIANT = '<div class="giant" style="top:370px;font-size:330px">REFÉM<span class="r">.</span></div>'

CSS = B.CSS + """
/* tela de bloqueio */
.lock{background:linear-gradient(170deg,#2b2320,#120d0a);border-radius:44px;padding:34px 30px 30px;color:#fff;box-shadow:0 30px 60px rgba(40,20,5,.28);transform:rotate(2deg)}
.lock .tm{text-align:center;font-size:120px;font-weight:600;letter-spacing:-.03em;line-height:1}
.lock .dt{text-align:center;font-size:28px;opacity:.75;margin:6px 0 22px}
.lock .nt{background:rgba(255,255,255,.14);border-radius:24px;padding:16px 20px;margin-top:12px;font-size:26px;line-height:1.25}
.lock .nt b{display:flex;justify-content:space-between;font-size:20px;font-weight:600;opacity:.75;margin-bottom:4px;text-transform:uppercase;letter-spacing:.04em}
.lock .more{text-align:center;font-size:24px;opacity:.65;margin-top:14px}
/* tempo de uso */
.st{background:#fff;border-radius:30px;padding:30px 34px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(-2deg)}
.st .h{font-size:22px;font-weight:700;color:#8e8e93;text-transform:uppercase;letter-spacing:.04em}
.st .big{font-size:76px;font-weight:800;letter-spacing:-.03em;margin:4px 0 14px}
.st .bars{display:flex;align-items:flex-end;gap:14px;height:170px;border-bottom:2px solid #eee;padding-bottom:4px}
.st .bars i{flex:1;border-radius:8px 8px 3px 3px;background:linear-gradient(180deg,#34C759,#25A244)}
.st .days{display:flex;gap:14px;font-size:18px;color:#8e8e93;margin-top:6px} .st .days span{flex:1;text-align:center}
.st .app{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:600;margin-top:18px}
.st .app i{width:46px;height:46px;border-radius:12px;background:#25D366}
.st .app.ig i{background:linear-gradient(135deg,#F58529,#DD2A7B,#8134AF)}
.st .app span{margin-left:auto;color:#8e8e93;font-weight:500}
/* mensagem automática */
.auto{background:#EFE7DE;border-radius:28px;padding:26px 24px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(-1.5deg)}
.auto .lb{font-size:20px;color:#667781;text-align:center;margin-bottom:14px}
.auto .m{background:#D9FDD3;border-radius:18px 0 18px 18px;padding:18px 22px 12px;font-size:32px;line-height:1.3;margin-left:40px}
.auto .m em{display:block;text-align:right;font-style:normal;font-size:18px;color:#53bdeb;margin-top:6px}
.hrs{font-family:"Space Mono",monospace;font-size:24px;font-weight:700;color:#140c06;opacity:.75}
"""


def line_svg():
    x0, x1 = X(ORANGE, 70), X(ORANGE, 1010)
    hx = lambda h: x0 + (x1 - x0) * h / 24
    blocks = [(7, 8.5), (10, 11.5), (12.5, 14), (15, 16), (17.5, 19.5), (20.5, 23)]   # 10h no WhatsApp
    f0, f1 = X(DARK, 60), X(DARK, 1020)
    br = [LY - 200, LY, LY + 200]
    endx = X(8, 900)
    d = f"M40,{LY} L{f0},{LY} "
    for y in br:
        d += f"M{f0},{LY} C{f0 + 80},{LY} {f0 + 80},{y} {f0 + 170},{y} L{f1 - 170},{y} C{f1 - 80},{y} {f1 - 80},{LY} {f1},{LY} "
    d += f"M{f1},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    segs = "".join(f'<line x1="{hx(a):.0f}" y1="{LY}" x2="{hx(b):.0f}" y2="{LY}" stroke="#140c06" stroke-width="54" stroke-linecap="round"/>' for a, b in blocks)
    ticks = "".join(f'<line x1="{hx(h):.0f}" y1="{LY + 40}" x2="{hx(h):.0f}" y2="{LY + 58}" stroke="#140c06" stroke-width="4"/>'
                    f'<text x="{hx(h):.0f}" y="{LY + 92}" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="24" fill="#140c06">{h}h</text>'
                    for h in (0, 6, 12, 18, 24))
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="10" stroke-linejoin="round" clip-path="url(#co)" opacity=".55"/>
{segs}{ticks}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def chrome(i):
    return B.chrome(i)


def slides():
    s = []
    # 1 capa
    s.append(("", chrome(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;font-size:56px;font-weight:700;letter-spacing:-.025em">Quem responde tudo na hora vira</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'do próprio celular. Parece premium, mas tem um {circ("custo", 1.7)} que ninguém calcula.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    # 2 tela de bloqueio
    s.append(("", chrome(2) +
        '<div class="a lab" style="left:80px;top:250px">O que o aluno aprende</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Que pode mandar <span class="r">a qualquer hora.</span></div>'
        f'<div class="a obj lock" style="left:90px;top:{LY + 45}px;width:640px">'
        '<div class="tm">23:58</div><div class="dt">domingo</div>'
        '<div class="nt"><b><span>WhatsApp</span><span>agora</span></b>Aluno: Fabricio, comi uma pizza, e agora?</div>'
        '<div class="nt"><b><span>WhatsApp</span><span>23:41</span></b>Aluna: posso treinar em jejum amanhã?</div>'
        '<div class="more">+ 43 mensagens</div></div>'
        '<div class="a hw" style="left:770px;top:860px;width:290px;font-size:60px;transform:rotate(-4deg)">domingo.<br>23h58.<br>e você<br>respondeu.</div>'
        + arrow(760, 1180, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    # 3 pergunta
    s.append(("", chrome(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:112px">Chuta: quanto do seu dia vai pro <span class="r">WhatsApp?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:600px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt"><i>A</i>2 horas</div><div class="opt"><i>B</i>5 horas</div><div class="opt"><i>C</i>10 horas</div></div>'
        '<div class="a hw" style="left:720px;top:900px;width:320px;font-size:58px;transform:rotate(-5deg)">comenta<br>seu chute<br>e arrasta</div>'
        + arrow(800, 1120, 120, 110)))
    # 4 laranja: régua do dia
    s.append(("orange", chrome(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo · 40 alunos</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">40 × 15 min <span style="color:#fff">por dia.</span></div>'
        f'<div class="a hrs" style="left:80px;top:{LY - 80}px">SEU DIA, EM PRETO O WHATSAPP</div>'
        f'<div class="a" style="left:80px;top:{LY + 150}px;width:920px">'
        '<div class="H" style="font-size:150px;color:#140c06">= 10 horas.</div>'
        '<div class="B" style="font-size:40px;color:#140c06;margin-top:10px">Picadas ao longo do dia. <b>Sem processo, o celular vira o seu limite de alunos.</b></div></div>'))
    # 5 resposta + tempo de uso
    s.append(("", chrome(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:400px;font-size:38px">E aposto que a sua tela de tempo de uso <b>confirma.</b></div>'
        '<div class="a obj st" style="left:490px;top:300px;width:540px">'
        '<div class="h">Tempo de uso · média diária</div><div class="big">' + circ("10h02", 2.4) + '</div>'
        '<div class="bars">' + "".join(f'<i style="height:{h}%"></i>' for h in (78, 92, 85, 100, 88, 54, 47)) + '</div>'
        '<div class="days"><span>S</span><span>T</span><span>Q</span><span>Q</span><span>S</span><span>S</span><span>D</span></div>'
        '<div class="app"><i></i>WhatsApp<span>9h41</span></div><div class="app ig"><i></i>Instagram<span>21min</span></div></div>'
        '<div class="a hw" style="left:100px;top:1010px;width:400px;font-size:60px;transform:rotate(-4deg)">e o resto da<br>sua agenda?</div>'
        + arrow(330, 1150, 200, 90)))
    # 6 escuro: 3 caminhos
    rows = [("1.", "Horário combinado na entrada", "O aluno já entra sabendo quando você responde."),
            ("2.", "Check-in com dia fixo", "Dúvida de rotina espera o check-in da semana."),
            ("3.", "Dúvida repetida vira material", "Respondeu 3 vezes? Vira material pronto.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 112}px;width:780px"><div class="H" style="font-size:48px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:4px">{b}</div></div>' for (n, h, b), y in zip(rows, [LY - 200, LY, LY + 200]))
    s.append(("dark", chrome(6) +
        '<div class="a lab" style="left:80px;top:122px">Como organizar</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px">Três <span class="r">combinados.</span></div>'
        + txt))
    # 7 mensagem automática
    s.append(("", chrome(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Premium é saber <span class="r">quando vem a resposta.</span></div>'
        f'<div class="a obj auto" style="left:90px;top:{LY + 60}px;width:690px">'
        '<div class="lb">Mensagem de boas-vindas · WhatsApp Business</div>'
        '<div class="m">Oi! Aqui eu respondo de segunda a sexta, das 9h às 11h e das 16h às 18h. Seu check-in é toda segunda. Combinado?<em>✓✓</em></div></div>'
        '<div class="a hw" style="left:800px;top:880px;width:260px;font-size:56px;transform:rotate(4deg)">copia e<br>adapta pro<br>seu horário</div>'
        '<div class="a hw" style="left:800px;top:1150px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>configurar<br>hoje ✓</div>'))
    # 8 CTA
    s.append(("", chrome(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Quanto do seu dia vai pro <span class="r">WhatsApp?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Responder na hora tem um custo, e quase ninguém faz essa conta.

Quem responde tudo na hora vira refém do celular. E o aluno aprende que pode mandar qualquer coisa, a qualquer hora.

Exemplo ilustrativo: 40 alunos × 15 minutos por dia = 10 horas no WhatsApp, picadas ao longo do dia.

Como organizar:
1. Horário de resposta combinado na entrada
2. Check-in com dia fixo na semana
3. Dúvida que se repete vira material pronto

Premium é o aluno saber exatamente quando vai ter resposta, e ela chegar sempre.

Quanto do seu dia vai pro WhatsApp hoje?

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

# "Agenda cheia" (c03 refeito no estilo LEVE) — base do reels das 12h (o carrossel original saiu 22/11).
# Linha: no laranja vira duas fileiras de pessoas (60 x 30); no escuro, 3 escolhas do dono.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c03-agenda-cheia-leve")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz"
GIANT = '<div class="giant" style="top:440px;font-size:250px">BAIXO<span class="r">.</span></div>'

CSS = Wh.CSS + """
.cal{background:#fff;border-radius:26px;box-shadow:0 24px 50px rgba(60,30,10,.16);padding:22px;transform:rotate(-2deg)}
.cal .t{font-size:26px;font-weight:800;margin-bottom:12px;display:flex;justify-content:space-between}
.cal .t span{color:#8e8e93;font-weight:600}
.cal .g{display:grid;grid-template-columns:60px repeat(5,1fr);gap:5px;font-size:17px}
.cal .g b{font-size:18px;color:#8e8e93;text-align:center;font-weight:700}
.cal .g s{text-decoration:none;color:#8e8e93;font-size:16px;align-self:center}
.cal .g i{height:30px;border-radius:6px;background:linear-gradient(135deg,#F2581F,#FF9A3A);opacity:.85}
.cal .g i.c{background:#4a90e2;opacity:.75}
.bill{background:#fff;border-radius:26px;box-shadow:0 24px 50px rgba(60,30,10,.16);padding:28px 30px;transform:rotate(2deg)}
.bill .h{font-size:22px;font-weight:700;color:#8e8e93;text-transform:uppercase;letter-spacing:.04em}
.bill .r{background:none;-webkit-text-fill-color:initial;color:inherit}
.bill .row{margin-top:18px}
.bill .row div{display:flex;justify-content:space-between;font-size:30px;font-weight:700}
.bill .row u{display:block;height:26px;border-radius:8px;margin-top:8px;text-decoration:none}
"""


def line_svg():
    endx = X(8, 900)
    f0, f1 = X(DARK, 60), X(DARK, 1020)
    br = [LY - 200, LY, LY + 200]
    d = f"M40,{LY} L{f0},{LY} "
    for y in br:
        d += f"M{f0},{LY} C{f0 + 80},{LY} {f0 + 80},{y} {f0 + 170},{y} L{f1 - 170},{y} C{f1 - 80},{y} {f1 - 80},{LY} {f1},{LY} "
    d += f"M{f1},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    # 60 pessoas (consulta avulsa) acima da linha, 30 (programa) abaixo, maiores
    def person(cx, cy, r, col):
        return f'<circle cx="{cx:.0f}" cy="{cy - r * 1.9:.0f}" r="{r * .62:.1f}" fill="{col}"/><path d="M{cx - r:.0f},{cy:.0f} a{r:.0f},{r:.0f} 0 0 1 {2 * r:.0f},0 Z" fill="{col}"/>'
    up = "".join(person(X(ORANGE, 110 + (k % 20) * 44), LY - 40 - (k // 20) * 62, 15, "#140c06") for k in range(60))
    dn = "".join(person(X(ORANGE, 120 + (k % 15) * 58), LY + 120 + (k // 15) * 92, 22, "#fff") for k in range(30))
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="10" clip-path="url(#co)"/>
{up}{dn}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def cal():
    import random
    rnd = random.Random(7)
    hrs = ["8h", "9h", "10h", "11h", "14h", "15h", "16h", "17h", "18h", "19h"]
    cells = "".join(f'<s>{h}</s>' + "".join(f'<i class="{"c" if rnd.random() < .15 else ""}"></i>' for _ in range(5)) for h in hrs)
    return ('<div class="t">Agenda da semana<span>60 consultas</span></div><div class="g"><span></span>'
            + "".join(f"<b>{d}</b>" for d in ("Seg", "Ter", "Qua", "Qui", "Sex")) + cells + "</div>")


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:52px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Agenda cheia pode ser sinal de preço</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Mais gente, mais cansaço e a {circ("mesma margem", 6.3)} no fim do mês.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">Parece sucesso</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Lotou e o dinheiro <span class="r">não acompanhou?</span></div>'
        f'<div class="a obj cal" style="left:80px;top:{LY + 50}px;width:700px">{cal()}</div>'
        '<div class="a hw" style="left:800px;top:840px;width:260px;font-size:58px;transform:rotate(-4deg)">cadê o<br>horário pra<br>pensar no<br>negócio?</div>'
        + arrow(780, 1120, 70, 60, flip=True)))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:120px">Chuta: qual fatura <span class="r">mais no mês?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:760px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt" style="font-size:50px;white-space:nowrap"><i>A</i>60 consultas de R$ 150</div><div class="opt" style="font-size:50px;white-space:nowrap"><i>B</i>30 programas de R$ 450</div></div>'
        '<div class="a hw" style="left:600px;top:1060px;width:440px;font-size:58px;transform:rotate(-4deg)">comenta seu chute<br>e arrasta →</div>'
        + ""))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:84px;color:#140c06;white-space:nowrap">60 × R$ 150 = <span style="color:#fff">R$ 9 mil</span></div>'
        '<div class="a H" style="left:80px;top:1130px;width:920px;font-size:84px;color:#140c06;white-space:nowrap">30 × R$ 450 = <span style="color:#fff">R$ 13,5 mil</span></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">B.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:400px;font-size:38px">Metade das pessoas, <b>mais faturamento</b> e tempo pra cada uma.</div>'
        '<div class="a obj bill" style="left:490px;top:330px;width:550px"><div class="h">Faturamento do mês · ilustrativo</div>'
        '<div class="row"><div><span>60 consultas</span><span>R$ 9 mil</span></div><u style="width:66%;background:#d9cfc4"></u></div>'
        '<div class="row"><div><span>30 programas</span><span>' + circ("R$ 13,5 mil", 7.1) + '</span></div><u style="width:100%;background:linear-gradient(90deg,#F2581F,#FF9A3A)"></u></div></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">e sobra tempo<br>pra acompanhar.</div>'
        + arrow(360, 1140, 200, 90)))
    rows = [("1.", "Pra quem você atende", "Quem tem perfil pro seu programa."),
            ("2.", "Quanto você cobra", "Preço calculado, com margem."),
            ("3.", "Quanto tempo dedica", "Acompanhar de perto vira indicação.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 112}px;width:780px"><div class="H" style="font-size:48px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:4px">{b}</div></div>' for (n, h, b), y in zip(rows, [LY - 200, LY, LY + 200]))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">O dono decide</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Crescer é <span class="r">escolher.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Quanto vale <span class="r">a sua hora?</span></div>'
        f'<div class="a obj notes" style="left:110px;top:{LY + 40}px;width:640px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">A conta da minha hora</div><div class="d">some tudo o que fez no mês</div>'
        '<div class="li"><i></i>Atendimentos<span>__h</span></div><div class="li"><i></i>Mensagens<span>__h</span></div>'
        '<div class="li"><i></i>Montar planos<span>__h</span></div><div class="li"><i></i>Ajustes<span>__h</span></div>'
        '<div class="li"><i></i>Faturamento ÷ horas<span>= ?</span></div></div>'
        '<div class="a hw" style="left:790px;top:880px;width:270px;font-size:56px;transform:rotate(4deg)">o número<br>costuma<br>assustar</div>'
        '<div class="a hw" style="left:790px;top:1150px;width:270px;font-size:46px;transform:rotate(-3deg)">salva e<br>faz hoje ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Sua agenda está cheia <span class="r">de quê?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Agenda cheia pode ser sinal de preço baixo.

Exemplo ilustrativo:
60 consultas de R$ 150 = R$ 9 mil
30 programas de R$ 450 = R$ 13,5 mil

Metade das pessoas, mais faturamento e tempo pra acompanhar cada uma direito. Resultado melhor vira indicação e renovação.

Crescer de verdade é escolher pra quem você atende, quanto cobra e quanto tempo dedica a cada um.

Sua agenda está cheia de quê?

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

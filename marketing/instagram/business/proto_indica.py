# "Indicação estruturada" (A conta que ninguém faz #5) no estilo LEVE + recursos disruptivos.
# Linha: no laranja vira 40 pontos (alunos) com 10 acesos (quem indica); no escuro, 3 caminhos.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c12-indicacao")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #5"
GIANT = '<div class="giant" style="top:430px;font-size:262px">PEDE<span class="r">.</span></div>'

CSS = Wh.CSS + """
.msg{background:#EFE7DE;border-radius:28px;padding:24px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(2deg)}
.msg .lb{font-size:20px;color:#667781;text-align:center;margin-bottom:12px}
.msg .m{background:#D9FDD3;border-radius:18px 0 18px 18px;padding:18px 22px 12px;font-size:31px;line-height:1.32;margin-left:30px}
.msg .m em{display:block;text-align:right;font-style:normal;font-size:18px;color:#53bdeb;margin-top:6px}
.sheet{background:#fff;border-radius:22px;box-shadow:0 24px 50px rgba(60,30,10,.16);overflow:hidden;transform:rotate(-1.5deg);font-size:30px}
.sheet .hd{background:#1d6f42;color:#fff;font-weight:700;padding:14px 22px;font-size:24px}
.sheet table{border-collapse:collapse;width:100%}
.sheet td,.sheet th{border:1px solid #e3e3e3;padding:12px 14px;text-align:left}
.sheet th{background:#f3f3f3;font-size:22px;color:#555}
.sheet .ok{color:#1d6f42;font-weight:800}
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
    dots = ""
    for k in range(40):
        cx = X(ORANGE, 100 + (k % 20) * 46)
        cy = LY - 70 if k < 20 else LY + 70
        on = k % 4 == 1
        dots += (f'<circle cx="{cx}" cy="{cy}" r="{19 if on else 13}" fill="{"#fff" if on else "#140c06"}" opacity="{1 if on else .55}"/>'
                 + (f'<line x1="{cx}" y1="{cy + (24 if k < 20 else -24)}" x2="{cx}" y2="{LY}" stroke="#fff" stroke-width="4"/>' if on else ""))
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#fff" stroke-width="12" clip-path="url(#co)"/>
{dots}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:54px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Aluno satisfeito indica. Mas só quando alguém</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:78px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Esperar indicação espontânea deixa o seu melhor canal {circ("parado", 8.2)}.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">O momento certo</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Ele passa <span class="r">rápido.</span></div>'
        f'<div class="a obj wa" style="left:70px;top:{LY + 50}px;width:700px">'
        '<div class="hd"><i></i><div>Aluna<small>online</small></div></div>'
        '<div class="bd"><div class="m">Fabricio!! fechei o mês com 6kg a menos<em>20:12</em></div>'
        '<div class="m">minha irmã viu a foto e ficou doida, perguntou o que eu tô fazendo<em>20:13</em></div></div></div>'
        '<div class="a hw" style="left:800px;top:850px;width:260px;font-size:58px;transform:rotate(-4deg)">aqui era<br>a hora de<br>pedir.</div>'
        + arrow(780, 1080, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:116px">Chuta: quando pedir <span class="r">indicação?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:700px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt" style="font-size:50px;white-space:nowrap"><i>A</i>No fim do plano</div>'
        '<div class="opt" style="font-size:50px;white-space:nowrap"><i>B</i>Quando ele comemora</div>'
        '<div class="opt" style="font-size:50px;white-space:nowrap"><i>C</i>Nunca, fica chato</div></div>'
        '<div class="a hw" style="left:520px;top:1150px;width:520px;font-size:58px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo · 1 pedido por ciclo</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">40 alunos. <span style="color:#fff">1 em 4 indica.</span></div>'
        '<div class="a" style="left:80px;top:900px;width:920px">'
        '<div class="H" style="font-size:118px;color:#140c06">= 10 conversas novas.</div>'
        '<div class="B" style="font-size:38px;color:#140c06;margin-top:8px">Por ciclo, <b>sem gastar com anúncio.</b> E chega gente que já confia em você.</div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">B.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:380px;font-size:38px">No pico da empolgação, <b>com uma mensagem pronta.</b></div>'
        '<div class="a obj msg" style="left:470px;top:300px;width:580px"><div class="lb">sua resposta, pronta pra copiar</div>'
        '<div class="m">Que demais! Esse resultado é seu. Tem alguém perto de você que eu poderia ajudar também? Se quiser, me passa o contato ou encaminha essa conversa.<em>✓✓</em></div></div>'
        '<div class="a hw" style="left:100px;top:1010px;width:420px;font-size:60px;transform:rotate(-4deg)">curta e<br>sem pressão.</div>'
        + arrow(330, 1150, 200, 90)))
    rows = [("1.", "Momento: depois de uma vitória", "Resultado novo, foto, elogio. É ali."),
            ("2.", "Mensagem pronta e curta", "Ninguém indica com texto de 5 parágrafos."),
            ("3.", "Registro de quem indicou", "Quem indicou, quem chegou, quem fechou.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 112}px;width:780px"><div class="H" style="font-size:46px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:4px">{b}</div></div>' for (n, h, b), y in zip(rows, [LY - 200, LY, LY + 200]))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">Como estruturar</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:96px;white-space:nowrap">Indicação <span class="r">com processo.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Começa a <span class="r">registrar.</span></div>'
        f'<div class="a obj sheet" style="left:90px;top:{LY + 50}px;width:690px"><div class="hd">indicacoes.xlsx</div><table>'
        '<tr><th>Aluno</th><th>Indicou</th><th>Fechou?</th></tr>'
        '<tr><td>Ana</td><td>Irmã</td><td class="ok">Sim</td></tr>'
        '<tr><td>Bruno</td><td>Colega</td><td>Conversa</td></tr>'
        '<tr><td>Carla</td><td>Marido</td><td class="ok">' + circ("Sim", 9.1) + '</td></tr></table></div>'
        '<div class="a hw" style="left:800px;top:860px;width:260px;font-size:54px;transform:rotate(4deg)">quem indica<br>merece um<br>mimo</div>'
        '<div class="a hw" style="left:800px;top:1150px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>montar<br>hoje ✓</div>'
        '<div class="a lab" style="left:90px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">nomes ilustrativos</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Quantos vieram <span class="r">por indicação?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Aluno satisfeito indica. Mas quase sempre só quando alguém pede.

Esperar indicação espontânea deixa o seu melhor canal de captação parado.

Como estruturar:
1. Peça no momento de vitória (o aluno comemorando um resultado)
2. Tenha uma mensagem pronta, curta e sem pressão
3. Registre quem indicou, quem chegou e quem fechou

Exemplo ilustrativo: 40 alunos, 1 pedido por ciclo, 1 em cada 4 indica = 10 conversas novas por ciclo, sem gastar com anúncio.

Quantos alunos chegaram por indicação no último mês?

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

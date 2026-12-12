# "Desconto pra fechar" (A conta que ninguém faz #8). Linha: no laranja despenca (lucro caindo); no escuro, espinha dos 5 passos.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c17-desconto")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #8"
GIANT = '<div class="giant" style="top:430px;font-size:262px">DESCONTO<span class="r">.</span></div>'
ROWS_Y = [380, 540, 700, 860, 1020]

CSS = Wh.CSS + """
.wa .m.o{align-self:flex-end;background:#D9FDD3;border-radius:18px 0 18px 18px}
.wa .sep{align-self:center;background:#E1F2FB;color:#54656f;font-size:20px;padding:6px 18px;border-radius:12px}
.calc{background:#fff;border-radius:30px;box-shadow:0 24px 50px rgba(60,30,10,.16);padding:26px 30px;transform:rotate(2deg)}
.calc .t{font-size:22px;font-weight:700;color:#8e8e93;text-transform:uppercase;letter-spacing:.04em;margin-bottom:8px}
.calc .row{padding:16px 0;border-top:2px solid #f0ebe3}
.calc .row span{display:block;font-size:30px;font-weight:600;color:#2a221c}
.calc .row b{display:block;font-family:Anton,sans-serif;font-size:76px;font-weight:400;line-height:1.05;color:#17110c}
.calc .row.g b{color:#1f8a4c}
.calc .row small{font-size:22px;color:#8e8e93;font-weight:500}
"""


def line_svg():
    endx = X(8, 900)
    o = lambda x: X(ORANGE, x)
    d_ = lambda x: X(DARK, x)
    yt, yb = 560, 880                      # lucro R$ 200 (topo) e R$ 120 (queda)
    d = f"M40,{LY} L{o(20)},{LY} C{o(80)},{LY} {o(80)},{yt} {o(160)},{yt} L{o(420)},{yt} "
    d += f"C{o(470)},{yt} {o(450)},{yb} {o(520)},{yb} L{o(680)},{yb} "
    d += f"C{o(760)},{yb} {o(780)},{yb - 30} {o(800)},{yb - 60} L{o(1040)},{yb - 60} C{o(1070)},{yb - 60} {o(1070)},{LY} {o(1080)},{LY} L{d_(140)},{LY} "
    d += f"M{d_(140)},{ROWS_Y[0]} L{d_(140)},{ROWS_Y[-1]} C{d_(140)},1110 {d_(180)},1110 {d_(260)},1110 "
    d += f"L{d_(990)},1110 C{d_(1050)},1110 {d_(1050)},{LY} {d_(1090)},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    lt = (f'<circle cx="{o(160)}" cy="{yt}" r="13" fill="#140c06"/>'
          f'<text x="{o(160)}" y="{yt - 28}" font-family="Anton" font-size="34" fill="#140c06">LUCRO R$ 200</text>'
          f'<circle cx="{o(520)}" cy="{yb}" r="13" fill="#fff"/>'
          f'<text x="{o(520)}" y="{yb + 52}" font-family="Anton" font-size="34" fill="#fff">LUCRO R$ 120</text>'
          f'<text x="{o(390)}" y="{(yt + yb) // 2 + 12}" text-anchor="end" font-family="Anton" font-size="56" fill="#fff">−40%</text>')
    lt += "".join(f'<circle cx="{d_(140)}" cy="{y}" r="15" fill="#FF9A3A"/>' for y in ROWS_Y)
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


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Ele disse “tá caro” e você baixou o preço na hora?</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Desconto pra fechar {circ("ensina&nbsp;", 9.6)} o aluno a esperar desconto.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    chat = ('<div class="hd"><i></i><div>Aluno<small>online</small></div></div><div class="bd" style="gap:8px;padding:14px 20px">'
            '<div class="m" style="font-size:26px">achei um pouco caro 😅<em>14:02</em></div>'
            '<div class="m o" style="font-size:26px">faço de R$ 400 por R$ 320 pra você<em>14:03</em></div>'
            '<div class="m" style="font-size:26px">fechado!<em>14:03</em></div>'
            '<div class="sep">3 meses depois</div>'
            '<div class="m" style="font-size:26px">e na renovação, tem desconto de novo?<em>09:41</em></div></div>')
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">A conversa de sempre</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Tá <span class="r">caro?</span></div>'
        f'<div class="a obj wa" style="left:70px;top:{LY + 35}px;width:720px">{chat}</div>'
        '<div class="a hw" style="left:800px;top:880px;width:240px;font-size:60px;transform:rotate(-4deg)">ele<br>aprendeu<br>o jogo.</div>'
        + arrow(790, 1130, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1300px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:104px">Chuta: 20% de desconto tira quanto <span class="r">do seu lucro?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 80}px;width:520px;display:flex;flex-direction:column;gap:18px">'
        '<div class="opt"><i>A</i>20%</div><div class="opt"><i>B</i>40%</div><div class="opt"><i>C</i>10%</div></div>'
        '<div class="a hw" style="left:640px;top:1130px;width:400px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:104px;color:#140c06">R$ 400 − custo R$ 200 <span style="color:#fff">= R$ 200.</span></div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        '<div class="H" style="font-size:96px;color:#140c06">Com desconto: R$ 120.</div>'
        '<div class="B" style="font-size:38px;color:#140c06;margin-top:26px"><b>20% no preço, 40% a menos no lucro.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">B.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">O custo não baixa junto. <b>O desconto sai inteiro do seu lucro.</b></div>'
        '<div class="a obj calc" style="left:490px;top:360px;width:520px"><div class="t">Lucro por mês</div>'
        '<div class="row"><span>3 alunos × R$ 200</span><b>= R$ 600</b></div>'
        '<div class="row g"><span>5 alunos × R$ 120</span><b>= R$ 600</b></div></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:480px;font-size:60px;transform:rotate(-4deg)">2 alunos a mais pra<br>lucrar o mesmo.</div>'
        + arrow(340, 1150, 200, 90)))
    rows6 = [("1.", "Pergunta", "“Caro comparado a quê?”"),
             ("2.", "Volta na meta", "A que ele mesmo te falou na call."),
             ("3.", "Ajusta o pacote", "Tira entrega, não preço."),
             ("4.", "Parcela", "Facilita o pagamento sem baixar o valor."),
             ("5.", "Bônus", "Se for dar algo, dá entrega, não desconto.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 44}px;width:800px"><div class="H" style="font-size:44px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:2px">{b}</div></div>' for (n, h, b), y in zip(rows6, ROWS_Y))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">No lugar do desconto</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Faz <span class="r">isso.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Cola do lado do WhatsApp</div>'
        '<div class="a H" style="left:80px;top:190px;width:960px;font-size:84px">Quando ouvir <span class="r">“tá caro”.</span></div>'
        f'<div class="a obj notes" style="left:90px;top:{LY - 20}px;width:680px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Resposta pro tá caro</div><div class="d">preço firme, conversa leve</div>'
        '<div class="li" style="font-size:31px"><i></i>Caro comparado a quê?</div>'
        '<div class="li" style="font-size:31px"><i></i>Lembra da meta que você me contou?</div>'
        '<div class="li" style="font-size:31px"><i></i>Posso montar um pacote menor</div>'
        '<div class="li" style="font-size:31px"><i></i>Dá pra parcelar no cartão</div></div>'
        '<div class="a hw" style="left:800px;top:820px;width:260px;font-size:54px;transform:rotate(4deg)">preço firme,<br>conversa<br>leve</div>'
        '<div class="a hw" style="left:800px;top:1120px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>usar ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:104px;line-height:1.22">Quanto você deu de desconto <span class="r">esse mês?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Ele disse "tá caro" e você baixou o preço na hora?

Desconto pra fechar ensina o aluno a esperar desconto. E custa mais do que parece.

Exemplo ilustrativo: plano de R$ 400, com R$ 200 de custo. Lucro de R$ 200.
Com 20% de desconto, o plano vai pra R$ 320 e o lucro cai pra R$ 120.

20% no preço, 40% a menos no lucro. Pra lucrar o mesmo que 3 alunos davam, você precisa de 5.

No lugar do desconto:

1. Pergunta: caro comparado a quê?
2. Volta na meta que ele mesmo te falou na call.
3. Ajusta o pacote: tira entrega, não preço.
4. Parcela: facilita o pagamento sem baixar o valor.
5. Se for dar algo, dá entrega, não desconto.

Quanto você deu de desconto esse mês?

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

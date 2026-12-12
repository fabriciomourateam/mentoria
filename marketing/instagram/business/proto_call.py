# "Call de avaliação" (A conta que ninguém faz #7) no estilo LEVE + recursos disruptivos.
# Linha: no laranja vira escada de 5 degraus; no escuro, espinha vertical dos 5 passos.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c14-call")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #7"
GIANT = '<div class="giant" style="top:430px;font-size:250px">ROTEIRO<span class="r">.</span></div>'
ROWS_Y = [380, 540, 700, 860, 1020]

CSS = Wh.CSS + """
.callc{background:#1c1c1e;border-radius:30px;box-shadow:0 24px 50px rgba(60,30,10,.22);padding:26px 30px;transform:rotate(-2deg);color:#fff}
.callc .t{display:flex;justify-content:space-between;font-size:24px;font-weight:600;color:#a1a1a6;margin-bottom:14px}
.callc .t b{color:#ff453a;font-family:"Space Mono",monospace}
.callc .r{display:block;margin:14px 0 0;background:none;-webkit-text-fill-color:initial;filter:none;color:#fff}
.callc .r .n{display:flex;justify-content:space-between;font-size:26px;font-weight:600;margin-bottom:8px}
.callc .bar{height:22px;border-radius:11px;background:#3a3a3c}
.callc .bar i{display:block;height:100%;border-radius:11px;background:linear-gradient(90deg,#F2581F,#FF9A3A)}
.callc .bar.g i{background:#8e8e93}
.ficha{background:#fffdf8;border:2px solid #e6ddd2;border-radius:18px;padding:26px 30px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(2deg);font-size:28px;color:#2a221c}
.ficha .h{font-family:Anton,sans-serif;font-size:44px;text-transform:uppercase;color:#17110c;margin-bottom:6px}
.ficha .q{padding:12px 0;border-bottom:2px dashed #d8cfc3;font-weight:600}
.ficha .q small{display:block;font-family:Caveat,cursive;font-size:34px;color:#E8511A;font-weight:700;margin-top:2px}
"""


def line_svg():
    endx = X(8, 900)
    o = lambda x: X(ORANGE, x)
    d_ = lambda x: X(DARK, x)
    ys = [930, 840, 750, 660, 570]
    x0 = o(90)
    d = f"M40,{LY} L{o(20)},{LY} C{o(60)},{LY} {o(50)},{ys[0]} {x0},{ys[0]} "
    for i, y in enumerate(ys):
        xa, xb = x0 + i * 180, x0 + (i + 1) * 180
        d += f"L{xb},{y} " + (f"L{xb},{ys[i + 1]} " if i < 4 else "")
    d += f"C{o(1040)},{ys[4]} {o(1040)},{LY} {o(1080)},{LY} L{d_(140)},{LY} "
    d += f"M{d_(140)},{ROWS_Y[0]} L{d_(140)},{ROWS_Y[-1]} C{d_(140)},1110 {d_(180)},1110 {d_(260)},1110 "
    d += f"L{d_(990)},1110 C{d_(1050)},1110 {d_(1050)},{LY} {d_(1090)},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    labs = ["CONEXÃO", "DIAGNÓSTICO", "META", "PROPOSTA", "DECISÃO"]
    lt = ""
    for i, (y, t) in enumerate(zip(ys, labs)):
        x = x0 + i * 180
        c = "#fff" if i == 4 else "#140c06"
        lt += (f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>'
               f'<text x="{x + 6}" y="{y - 28}" font-family="Anton" font-size="26" fill="{c}">{i + 1}. {t}</text>')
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
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Você explica tudo na call e no fim ouve “vou pensar”?</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Call que vira aluno tem {circ("roteiro", 9.6)}. E ele tem 5 passos.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    bars = [("Você explicando treino e dieta", "38 min", 81, ""), ("Ele contando o problema", "7 min", 15, "g"), ("Preço", "2 min", 5, "")]
    call = ('<div class="t"><span>Chamada de vídeo</span><b>● 47:12</b></div>' + "".join(
        f'<div class="r"><div class="n"><span>{a}</span><span>{b}</span></div><div class="bar {g}"><i style="width:{w}%"></i></div></div>'
        for a, b, w, g in bars))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">A call de sempre</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Consulta <span class="r">grátis?</span></div>'
        f'<div class="a obj callc" style="left:80px;top:{LY + 40}px;width:680px">{call}</div>'
        '<div class="a hw" style="left:790px;top:820px;width:270px;font-size:56px;transform:rotate(-4deg)">ele saiu<br>sabendo tudo.<br>e foi fazer<br>sozinho.</div>'
        + arrow(770, 1130, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1300px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:116px">Chuta: quem fala <span class="r">mais na call?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 50}px;width:920px;display:flex;flex-direction:column;gap:18px">'
        '<div class="opt" style="font-size:40px"><i>A</i>Você, explicando o seu método</div>'
        '<div class="opt" style="font-size:40px"><i>B</i>Ele, contando o problema dele</div>'
        '<div class="opt" style="font-size:40px"><i>C</i>Meio a meio</div></div>'
        '<div class="a hw" style="left:560px;top:1185px;width:480px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">A call em degraus</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">Cinco passos. <span style="color:#fff">Nessa ordem.</span></div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        '<div class="H" style="font-size:96px;color:#140c06">Preço só no passo 4.</div>'
        '<div class="B" style="font-size:38px;color:#140c06;margin-top:26px">Antes disso, <b>quem fala é ele.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">B.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">Quem fala, se convence. <b>Sua parte é perguntar.</b></div>'
        '<div class="a obj ficha" style="left:490px;top:300px;width:550px"><div class="h">Diagnóstico</div>'
        '<div class="q">O que você já tentou?<small>3 dietas, 2 personal</small></div>'
        '<div class="q">O que travou?<small>' + circ("constância&nbsp;", 10.8) + '</small></div>'
        '<div class="q">Onde quer estar em 3 meses?<small>−8 kg, roupa de volta</small></div></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">a resposta dele<br>vira a sua oferta.</div>'
        + arrow(340, 1140, 200, 90)))
    rows6 = [("1.", "Conexão", "Pergunta como ele chegou até você. E escuta."),
             ("2.", "Diagnóstico", "O que ele já tentou e onde travou."),
             ("3.", "Meta", "Onde quer estar em 3 meses, com número."),
             ("4.", "Proposta", "Só agora o seu plano, ligado à meta dele."),
             ("5.", "Decisão", "Pergunta direto: faz sentido começar?")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 44}px;width:800px"><div class="H" style="font-size:44px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:2px">{b}</div></div>' for (n, h, b), y in zip(rows6, ROWS_Y))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">O roteiro</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Passo a <span class="r">passo.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Usa na próxima call</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Cola do lado <span class="r">da tela.</span></div>'
        f'<div class="a obj notes" style="left:90px;top:{LY - 20}px;width:680px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Roteiro da call</div><div class="d">uma pergunta por passo</div>'
        '<div class="li" style="font-size:31px"><i></i>Como você chegou até mim?</div>'
        '<div class="li" style="font-size:31px"><i></i>O que já tentou e travou?</div>'
        '<div class="li" style="font-size:31px"><i></i>Onde quer estar em 3 meses?</div>'
        '<div class="li" style="font-size:31px"><i></i>Posso te mostrar como eu faria?</div>'
        '<div class="li" style="font-size:31px"><i></i>Faz sentido começar?</div></div>'
        '<div class="a hw" style="left:800px;top:820px;width:260px;font-size:54px;transform:rotate(4deg)">5 perguntas,<br>nessa<br>ordem</div>'
        '<div class="a hw" style="left:800px;top:1120px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>próxima<br>call ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:104px">Das suas últimas 10 calls, <span class="r">quantas viraram aluno?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Você explica tudo na call e no fim ouve "vou pensar"?

Call que vira aluno tem roteiro. E ele tem 5 passos, nessa ordem:

1. Conexão: pergunta como ele chegou até você. E escuta.
2. Diagnóstico: o que ele já tentou e onde travou.
3. Meta: onde ele quer estar em 3 meses, com número.
4. Proposta: só agora você mostra o seu plano, ligado à meta dele.
5. Decisão: pergunta direto se faz sentido começar.

Quem fala mais na call é ele. Quem fala, se convence. Sua parte é perguntar.

Salva e usa na sua próxima call.

Das suas últimas 10 calls, quantas viraram aluno?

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

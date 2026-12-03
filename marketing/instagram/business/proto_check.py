# "Check-in padrão" (A conta que ninguém faz #3) no estilo LEVE + recursos disruptivos.
# Linha: vira o gráfico de barras (30 min x 10 min) no slide laranja e uma régua com 4 marcos no escuro.
# Uso: python3 proto_check.py ; render: node <r1.cjs> c10-checkin ; reels (só 1 semana depois): REEL_MOD=proto_check python3 reel_hora.py
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c10-checkin")
ORANGE, DARK = 4, 6
SERIE = "A conta que ninguém faz #3"
GIANT = '<div class="giant" style="top:400px;font-size:250px">BAGUNÇA<span class="r">.</span></div>'

CSS = Wh.CSS + """
/* chat com formatos misturados */
.mix{background:#EFE7DE;border-radius:28px;padding:22px;box-shadow:0 24px 50px rgba(60,30,10,.18);transform:rotate(-2deg);display:flex;flex-direction:column;gap:12px}
.mix .m{align-self:flex-start;background:#fff;border-radius:0 18px 18px 18px;padding:14px 18px 10px;font-size:30px;line-height:1.25;max-width:90%;box-shadow:0 1px 1px rgba(0,0,0,.08)}
.mix .m em{display:block;text-align:right;font-style:normal;font-size:17px;color:#8696a0;margin-top:4px}
.mix .au{display:flex;align-items:center;gap:14px;min-width:420px}
.mix .au b{width:46px;height:46px;border-radius:50%;background:#25D366;display:grid;place-items:center;color:#fff;font-size:20px}
.mix .au i{flex:1;height:34px;background:repeating-linear-gradient(90deg,#8696a0 0 4px,transparent 4px 9px);-webkit-mask:linear-gradient(180deg,transparent 30%,#000 30% 70%,transparent 70%);opacity:.8}
.mix .ph{width:300px;height:170px;border-radius:12px;background:linear-gradient(135deg,#c9b8a6,#8d7a68);display:grid;place-items:center;color:#fff;font-size:24px;font-weight:600}
/* formulário */
.form{background:#fff;border-radius:28px;padding:30px 34px;box-shadow:0 24px 50px rgba(60,30,10,.16);border-top:14px solid #F2581F;transform:rotate(2deg)}
.form .t{font-size:40px;font-weight:800} .form .sub{font-size:22px;color:#8e8e93;margin-bottom:12px}
.form .f{margin-top:14px;font-size:24px;font-weight:600;color:#555}
.form .v{margin-top:6px;border-bottom:2px solid #eee;padding-bottom:6px;font-size:32px;font-weight:700;color:#17110c}
.form .ph3{display:flex;gap:10px;margin-top:8px} .form .ph3 i{flex:1;height:90px;border-radius:10px;background:linear-gradient(135deg,#e7ddd1,#c9b8a6);display:grid;place-items:center;font-style:normal;font-size:18px;color:#6b5b4b}
.form .dots{display:flex;gap:10px;margin-top:8px} .form .dots i{width:34px;height:34px;border-radius:50%;background:#F2581F} .form .dots i.o{background:#eee}
.mk{font-family:Anton,sans-serif;font-size:44px;line-height:1.05;text-transform:uppercase}
.mk span{display:block;font-family:Inter,sans-serif;text-transform:none;font-size:28px;font-weight:500;color:rgba(246,238,230,.75);margin-top:6px;line-height:1.25}
"""


def line_svg():
    b1, b2 = (X(ORANGE, 170), X(ORANGE, 400)), (X(ORANGE, 640), X(ORANGE, 870))
    h1, h2 = 300, 100
    endx = X(8, 900)
    d = (f"M40,{LY} L{b1[0]},{LY} L{b1[0]},{LY - h1} L{b1[1]},{LY - h1} L{b1[1]},{LY} "
         f"L{b2[0]},{LY} L{b2[0]},{LY - h2} L{b2[1]},{LY - h2} L{b2[1]},{LY} L{endx},{LY} L{endx},{LY + 95}")
    ox = X(ORANGE, 0)
    lbl = lambda x0, x1, y, t, c: f'<text x="{(x0 + x1) / 2:.0f}" y="{y}" text-anchor="middle" font-family="Anton" font-size="64" fill="{c}">{t}</text>'
    sub = lambda x0, x1, t: f'<text x="{(x0 + x1) / 2:.0f}" y="{LY + 50}" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="24" fill="#140c06">{t}</text>'
    bars = (lbl(*b1, LY - h1 + 90, "30 MIN", "#fff") + lbl(*b2, LY - h2 - 24, "10 MIN", "#140c06")
            + sub(*b1, "HOJE") + sub(*b2, "COM PADRÃO"))
    dots = "".join(f'<circle cx="{X(DARK, x)}" cy="{LY}" r="26" fill="#FFB050"/><text x="{X(DARK, x)}" y="{LY + 11}" text-anchor="middle" font-family="Anton" font-size="32" fill="#17110c">{n}</text>'
                   for n, x in zip("1234", (170, 400, 640, 870)))
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="16" stroke-linejoin="round" clip-path="url(#co)"/>
{bars}{dots}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;font-size:56px;font-weight:700;letter-spacing:-.025em">Cada aluno manda de um jeito?</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Parece atenção individual. Mas cobra caro no seu {circ("tempo", 2.9)}.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">Como chega hoje</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Áudio, foto solta, <span class="r">texto à meia-noite.</span></div>'
        f'<div class="a obj mix" style="left:80px;top:{LY + 50}px;width:660px">'
        '<div class="m au"><b>▶</b><i></i>4:12<em>18:03</em></div>'
        '<div class="m"><div class="ph">foto</div><em>21:40</em></div>'
        '<div class="m">segue meu peso, 82,4. ontem era 83 mas comi fora<em>00:14</em></div></div>'
        '<div class="a hw" style="left:770px;top:860px;width:290px;font-size:58px;transform:rotate(-4deg)">e você<br>caçando<br>o peso no<br>meio disso.</div>'
        + arrow(760, 1180, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:112px">Chuta: quanto leva <span class="r">cada check-in?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:600px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt"><i>A</i>10 min</div><div class="opt"><i>B</i>20 min</div><div class="opt"><i>C</i>30 min</div></div>'
        '<div class="a hw" style="left:720px;top:900px;width:320px;font-size:58px;transform:rotate(-5deg)">comenta<br>seu chute<br>e arrasta</div>'
        + arrow(800, 1120, 120, 110)))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo · 40 alunos</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06;white-space:nowrap">40 check-ins<span style="color:#fff">.</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 110}px;width:920px">'
        '<div class="H" style="font-size:132px;color:#140c06">= 13h a menos.</div>'
        '<div class="B" style="font-size:40px;color:#140c06;margin-top:10px">Por semana, só por padronizar o formato. <b>É tempo pra atender mais gente.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">Com um formulário padrão, <b>cai pra 10.</b></div>'
        '<div class="a obj form" style="left:490px;top:250px;width:540px">'
        '<div class="t">Check-in semanal</div><div class="sub">toda segunda · 2 minutos</div>'
        '<div class="f">Peso em jejum (kg)</div><div class="v">82,4</div>'
        '<div class="f">Cintura (cm)</div><div class="v">86</div>'
        '<div class="f">Fotos</div><div class="ph3"><i>frente</i><i>lado</i><i>costas</i></div>'
        '<div class="f">Como foi a semana?</div><div class="dots"><i></i><i></i><i></i><i></i><i class="o"></i></div>'
        '<div class="f">Maior dificuldade</div><div class="v">' + circ("fim de semana", 3.3) + '</div></div>'
        '<div class="a hw" style="left:90px;top:1000px;width:400px;font-size:60px;transform:rotate(-4deg)">mesmas perguntas,<br>todo aluno.</div>'
        + arrow(330, 1150, 200, 90)))
    marks = [("Dia fixo na semana", "Todo aluno manda no mesmo dia."), ("Mesmas perguntas", "Pra todos, sempre na mesma ordem."),
             ("Mesmo formato", "Peso, medidas e fotos do mesmo jeito."), ("Resposta com ajuste", "Você devolve o próximo passo.")]
    pos = [(80, LY - 250), (560, LY - 250), (80, LY + 70), (560, LY + 70)]
    txt = "".join(f'<div class="a mk" style="left:{x}px;top:{y}px;width:440px"><span style="display:inline;font-family:Anton;font-size:44px;color:#FFB050">{n}.</span> {t}<span>{b}</span></div>'
                  for n, ((t, b), (x, y)) in enumerate(zip(marks, pos), 1))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">O padrão</div>'
        '<div class="a H" style="left:80px;top:160px;width:920px;font-size:110px">Um check-in <span class="r">que escala.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px">Monta o seu <span class="r">formulário.</span></div>'
        f'<div class="a obj notes" style="left:110px;top:{LY + 40}px;width:640px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Modelo de check-in</div><div class="d">Google Forms, Typeform ou o seu app</div>'
        '<div class="li"><i></i>Peso em jejum</div><div class="li"><i></i>Cintura</div><div class="li"><i></i>3 fotos: frente, lado, costas</div>'
        '<div class="li"><i></i>Nota da semana (1 a 5)</div><div class="li"><i></i>Maior dificuldade</div></div>'
        '<div class="a hw" style="left:790px;top:880px;width:270px;font-size:56px;transform:rotate(4deg)">copia<br>esse<br>modelo</div>'
        '<div class="a hw" style="left:790px;top:1150px;width:270px;font-size:46px;transform:rotate(-3deg)">salva pra<br>montar<br>hoje ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Como chegam os <span class="r">check-ins hoje?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Feedback diferente pra cada aluno não escala.

Se cada check-in chega de um jeito (áudio, foto solta, texto à meia-noite), você gasta mais tempo procurando informação do que ajustando o plano.

Um check-in padrão tem:
1. Dia fixo na semana
2. As mesmas perguntas pra todos
3. Peso, medidas e fotos no mesmo formato
4. Uma resposta com o próximo ajuste

Exemplo ilustrativo: com 40 alunos, cair de 30 pra 10 minutos por check-in devolve mais de 13 horas por semana.

Como chegam os check-ins dos seus alunos hoje?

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

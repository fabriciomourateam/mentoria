# "A primeira contratação" no estilo LEVE + recursos disruptivos.
# Linha: no laranja vira escada de 5 degraus; no escuro, espinha vertical dos 5 passos.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c16-contratacao")
ORANGE, DARK = 4, 6
SERIE = "Mentalidade de empresário"
GIANT = '<div class="giant" style="top:480px;font-size:185px">ASSISTENTE<span class="r">.</span></div>'
ROWS_Y = [380, 540, 700, 860, 1020]

CSS = Wh.CSS + """
.agenda{background:#fffdf8;border:2px solid #e6ddd2;border-radius:24px;padding:22px 30px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(-1.5deg);color:#2a221c}
.agenda .t{display:flex;justify-content:space-between;font-family:"Space Mono",monospace;font-weight:700;font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:#E2601A;padding-bottom:10px;border-bottom:3px solid #17110c}
.agenda .q{display:flex;gap:22px;align-items:center;padding:13px 12px;border-bottom:2px dashed #d8cfc3;font-size:30px;font-weight:600}
.agenda .q b{font-family:"Space Mono",monospace;font-size:26px;color:#8a7f73;min-width:98px}
.agenda .q.k{background:linear-gradient(90deg,#F46A1E,#FF9A3A);color:#fff;border-radius:12px;border-bottom:none;margin:4px 0}
.agenda .q.k b{color:#fff}
.hoursc{background:#1c1c1e;border-radius:30px;box-shadow:0 24px 50px rgba(60,30,10,.22);padding:30px 34px;color:#fff;transform:rotate(1.5deg)}
.hoursc .t{font-size:24px;font-weight:600;color:#a1a1a6;margin-bottom:12px}
.hoursc .n{display:flex;justify-content:space-between;font-size:30px;font-weight:600;margin:16px 0 8px}
.hoursc .bar{height:30px;border-radius:15px;background:#3a3a3c}
.hoursc .bar i{display:block;height:100%;border-radius:15px;background:linear-gradient(90deg,#F2581F,#FF9A3A)}
.hoursc .bar.g i{background:#8e8e93}
"""


def line_svg():
    endx = X(8, 900)
    o = lambda x: X(ORANGE, x)
    d_ = lambda x: X(DARK, x)
    up, dn = 570, 830
    f0, f1 = o(70), o(1010)
    d = f"M40,{LY} L{f0},{LY} "
    d += f"C{f0 + 70},{LY} {f0 + 70},{up} {f0 + 150},{up} L{f1 - 150},{up} C{f1 - 70},{up} {f1 - 70},{LY} {f1},{LY} "
    d += f"M{f0},{LY} C{f0 + 70},{LY} {f0 + 70},{dn} {f0 + 150},{dn} L{f1 - 150},{dn} C{f1 - 70},{dn} {f1 - 70},{LY} {f1},{LY} "
    d += f"L{d_(140)},{LY} "
    d += f"M{d_(140)},{ROWS_Y[0]} L{d_(140)},{ROWS_Y[-1]} C{d_(140)},1110 {d_(180)},1110 {d_(260)},1110 "
    d += f"L{d_(990)},1110 C{d_(1050)},1110 {d_(1050)},{LY} {d_(1090)},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    lt = (f'<text x="{f0 + 150}" y="{up - 24}" font-family="Anton" font-size="38" letter-spacing="2" fill="#140c06">TÉCNICO</text>'
          f'<text x="{f0 + 150}" y="{dn + 62}" font-family="Anton" font-size="38" letter-spacing="2" fill="#140c06">OPERACIONAL</text>')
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
        '<div class="a" style="left:80px;top:210px;width:920px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Agenda lotada e você já pensa em contratar outro profissional?</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:920px;font-size:76px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'A primeira contratação tira de você o que {circ("não precisa&nbsp;", 9.6)} ser você.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    tasks = [("07:00", "responder dúvidas repetidas", 0), ("09:00", "montar 2 planos", 1), ("11:00", "cobrar quem venceu", 0),
             ("14:00", "marcar check-ins", 0), ("16:00", "ajustar 1 treino/dieta", 1), ("18:00", "mandar acesso pra aluno novo", 0)]
    ag = '<div class="t"><span>Seu dia</span><span>6 tarefas</span></div>' + "".join(
        f'<div class="q{" k" if k else ""}"><b>{h}</b><span>{t}</span></div>' for h, t, k in tasks)
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:150px">O seu dia hoje</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px;line-height:1.22">Tudo passa <span class="r">por você.</span></div>'
        f'<div class="a obj agenda" style="left:80px;top:480px;width:920px">{ag}</div>'
        '<div class="a hw" style="left:80px;top:1130px;width:900px;font-size:58px;transform:rotate(-2deg)">metade disso não precisa do seu registro.</div>'
        '<div class="a lab" style="left:80px;top:1270px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:150px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:170px;width:920px;font-size:96px;line-height:1.22">Chuta: quanto do seu dia <span class="r">só você pode fazer?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 50}px;width:920px;display:flex;flex-direction:column;gap:18px">'
        '<div class="opt" style="font-size:44px"><i>A</i>Mais de 80%</div>'
        '<div class="opt" style="font-size:44px"><i>B</i>Uns 50%</div>'
        '<div class="opt" style="font-size:44px"><i>C</i>Menos de 30%</div></div>'
        '<div class="a hw" style="left:560px;top:1215px;width:440px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:130px">Separa em dois</div>'
        '<div class="a H" style="left:80px;top:200px;width:920px;font-size:120px;line-height:1.2;color:#140c06">Técnico <span style="color:#fff">e operacional.</span></div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        '<div class="H" style="font-size:64px;color:#140c06">Só o técnico precisa de você.</div>'
        '<div class="B" style="font-size:40px;color:#140c06;margin-top:22px">O resto <b>se ensina.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Quase sempre <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:370px;width:920px;font-size:40px">No exemplo: 6 horas de trabalho, <b>só 2 são técnicas.</b></div>'
        '<div class="a obj hoursc" style="left:80px;top:540px;width:920px"><div class="t">Um dia de trabalho · 6h</div>'
        '<div class="n"><span>Técnico</span><span>2h</span></div><div class="bar"><i style="width:33%"></i></div>'
        '<div class="n"><span>Operacional</span><span>4h</span></div><div class="bar g"><i style="width:67%"></i></div></div>'
        '<div class="a hw" style="left:80px;top:1030px;width:520px;font-size:64px;transform:rotate(-3deg)">é aqui que a sua hora volta.</div>'
        + arrow(620, 1090, 200, 90)))
    rows6 = [("1.", "Dúvidas", "Responder as que se repetem, com o seu material."),
             ("2.", "Agenda", "Marcar check-ins e chamar quem sumiu."),
             ("3.", "Cobrança", "Lembrar vencimento e renovação."),
             ("4.", "Entrada", "Mandar acesso e instruções no mesmo dia."),
             ("5.", "Números", "Atualizar a planilha da semana.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 44}px;width:800px"><div class="H" style="font-size:44px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:2px">{b}</div></div>' for (n, h, b), y in zip(rows6, ROWS_Y))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">O que passar primeiro</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Começa <span class="r">por aqui.</span></div>' + txt))
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz essa semana</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Anota o seu <span class="r">dia inteiro.</span></div>'
        '<div class="a obj notes" style="left:90px;top:520px;width:680px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Lista da vaga</div><div class="d">faz o teste por 1 semana</div>'
        '<div class="li" style="font-size:31px"><i></i>Anota tudo que fez hoje</div>'
        '<div class="li" style="font-size:31px"><i></i>Marca T (técnico) ou O (operacional)</div>'
        '<div class="li" style="font-size:31px"><i></i>Soma as horas de O</div>'
        '<div class="li" style="font-size:31px"><i></i>Isso é a descrição da vaga</div></div>'
        '<div class="a hw" style="left:800px;top:820px;width:200px;font-size:50px;transform:rotate(4deg)">a vaga se escreve sozinha</div>'
        '<div class="a hw" style="left:800px;top:1100px;width:200px;font-size:46px;transform:rotate(-3deg)">salva pra<br>fazer ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:88px;line-height:1.24">Quantas horas por semana você gasta com o que <span class="r">não é técnico?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Agenda lotada e você já pensa em contratar outro profissional?

Antes disso, olha pro seu dia. A primeira contratação tira de você o que não precisa ser você.

Separa tudo em dois: técnico (montar e ajustar plano) e operacional (o resto). Só o técnico precisa do seu registro. O resto se ensina.

O que passar primeiro:

1. Dúvidas que se repetem, respondidas com o seu material.
2. Agenda: marcar check-ins e chamar quem sumiu.
3. Cobrança: lembrar vencimento e renovação.
4. Entrada: mandar acesso e instruções no mesmo dia.
5. Números: atualizar a planilha da semana.

Faz o teste essa semana: anota tudo que você faz, marca T ou O e soma as horas de O. Essa lista já é a descrição da vaga.

Quantas horas por semana você gasta com o que não é técnico?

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

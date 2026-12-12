# "Call de avaliação" (Estrutura da consultoria) no estilo LEVE + recursos disruptivos.
# Linha: no laranja vira um check (visto); no escuro, espinha vertical com 5 caixas de seleção.
import os
import proto_hora as B
import proto_whats as Wh
from proto_hora import X, circ, arrow, W, LY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "c15-regras")
ORANGE, DARK = 4, 6
SERIE = "Estrutura da consultoria"
GIANT = '<div class="giant" style="top:420px;font-size:300px">REGRAS<span class="r">.</span></div>'
ROWS_Y = [380, 540, 700, 860, 1020]

CSS = Wh.CSS + """
.termo{background:#fffdf8;border:2px solid #e6ddd2;border-radius:18px;padding:26px 28px;box-shadow:0 24px 50px rgba(60,30,10,.16);transform:rotate(2deg);font-size:27px;color:#2a221c;line-height:1.28}
.termo .h{font-family:Anton,sans-serif;font-size:40px;text-transform:uppercase;color:#17110c;margin-bottom:6px}
.termo .q{padding:14px 0;border-bottom:2px dashed #d8cfc3;font-weight:500} .termo .q b{font-weight:800}
.termo .ok{font-family:Caveat,cursive;font-size:48px;color:#E8511A;font-weight:700;padding-top:12px;transform:rotate(-3deg)}
"""


def line_svg():
    endx = X(8, 900)
    o = lambda x: X(ORANGE, x)
    d_ = lambda x: X(DARK, x)
    d = (f"M40,{LY} L{o(150)},{LY} L{o(150)},{LY} C{o(200)},{LY} {o(230)},{LY + 20} {o(300)},{LY + 130} "
         f"C{o(340)},{LY + 190} {o(370)},{LY + 190} {o(410)},{LY + 120} C{o(560)},{LY - 10} {o(650)},{LY - 110} {o(740)},{LY - 130} "
         f"C{o(830)},{LY - 150} {o(860)},{LY - 30} {o(930)},{LY} C{o(930)},{LY} {o(1000)},{LY} {o(1080)},{LY} ")
    d += f"L{d_(140)},{LY} "
    d += f"M{d_(140)},{ROWS_Y[0]} L{d_(140)},{ROWS_Y[-1]} C{d_(140)},1110 {d_(180)},1110 {d_(260)},1110 "
    d += f"L{d_(990)},1110 C{d_(1050)},1110 {d_(1050)},{LY} {d_(1090)},{LY} L{endx},{LY} L{endx},{LY + 95}"
    ox = X(ORANGE, 0)
    lt = "".join(f'<rect x="{d_(140) - 17}" y="{y - 17}" width="34" height="34" rx="8" fill="#17110c" stroke="#FF9A3A" stroke-width="6"/>' for y in ROWS_Y)
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" clip-path="url(#co)"/>
{lt}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def slides():
    ch = B.chrome
    s = []
    s.append(("", ch(1) +
        f'<div class="a lab" style="left:80px;top:170px">{SERIE}</div>'
        '<div class="a" style="left:80px;top:210px;width:960px;font-size:50px;line-height:1.12;font-weight:700;letter-spacing:-.025em">Aluno manda áudio domingo 23h e você responde?</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'Sem regra escrita, todo aluno vira {circ("exceção&nbsp;", 9.6)}.</div>'
        '<div class="a hw" style="left:80px;top:1160px;font-size:72px">arrasta e confere →</div>'))
    msgs = [("Dom 23:14", "posso trocar o arroz por pão?"), ("Seg 06:02", "pausa meu plano? vou viajar"), ("Ter 21:40", "devolve o mês que eu não usei?")]
    mh = "".join(f'<div class="m">{t}<em>{h}</em></div>' for h, t in msgs)
    s.append(("", ch(2) +
        '<div class="a lab" style="left:80px;top:250px">Sem regra</div>'
        '<div class="a H" style="left:80px;top:295px;width:920px;font-size:112px">Tudo vira <span class="r">exceção.</span></div>'
        f'<div class="a obj wa" style="left:80px;top:{LY + 60}px;width:680px">'
        f'<div class="hd"><i></i><div>Aluno<small>online</small></div></div><div class="bd" style="gap:14px">{mh}</div></div>'
        '<div class="a hw" style="left:790px;top:830px;width:250px;font-size:56px;transform:rotate(-4deg)">cada exceção abre a próxima.</div>'
        + arrow(770, 1150, 70, 60, flip=True)
        + '<div class="a lab" style="left:80px;top:1300px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    s.append(("", ch(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:116px">Chuta: qual regra evita <span class="r">mais briga?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 50}px;width:920px;display:flex;flex-direction:column;gap:18px">'
        '<div class="opt" style="font-size:40px"><i>A</i>Horário de resposta</div>'
        '<div class="opt" style="font-size:40px"><i>B</i>Prazo pra ajustar o plano</div>'
        '<div class="opt" style="font-size:40px"><i>C</i>Pausa e cancelamento</div></div>'
        '<div class="a hw" style="left:560px;top:1185px;width:480px;font-size:56px;transform:rotate(-4deg)">comenta seu chute ↑</div>'))
    s.append(("orange", ch(4) +
        '<div class="a lab" style="left:80px;top:150px">A regra</div>'
        '<div class="a H" style="left:80px;top:175px;width:920px;font-size:104px;line-height:1.2;color:#140c06">Combinado antes. <span style="color:#fff">Não discutido depois.</span></div>'
        '<div class="a" style="left:80px;top:1010px;width:920px">'
        '<div class="H" style="font-size:80px;color:#140c06">Regra protege a relação.</div>'
        '<div class="B" style="font-size:38px;color:#140c06;margin-top:26px">Você para de <b>negociar caso a caso.</b></div></div>'))
    s.append(("", ch(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:380px;font-size:36px">Pausa e cancelamento é onde nasce a briga. <b>Escreve antes do primeiro pagamento.</b></div>'
        '<div class="a obj termo" style="left:490px;top:330px;width:510px"><div class="h">Termo de acompanhamento</div>'
        '<div class="q"><b>Pausa:</b> até 15 dias por ciclo, avisando antes.</div>'
        '<div class="q"><b>Cancelamento:</b> como funciona e o que é devolvido.</div>'
        '<div class="q"><b>Respostas:</b> em até 24h úteis.</div>'
        '<div class="ok">✓ li e aceito</div></div>'
        '<div class="a hw" style="left:100px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">lido e aceito antes de começar.</div>'
        + arrow(400, 1160, 200, 90)))
    rows6 = [("1.", "Horário", "Mensagens respondidas em até 24h úteis."),
             ("2.", "Ajustes", "Plano revisado no check-in, não a cada mensagem."),
             ("3.", "Pausa", "Quantos dias por ciclo e com que aviso."),
             ("4.", "Cancelamento", "Como funciona e o que é devolvido."),
             ("5.", "Canal", "Dúvida no canal certo, não no seu direct pessoal.")]
    txt = "".join(f'<div class="a" style="left:230px;top:{y - 44}px;width:800px"><div class="H" style="font-size:44px"><span class="r">{n}</span> {h}</div>'
                  f'<div class="B" style="font-size:28px;margin-top:2px">{b}</div></div>' for (n, h, b), y in zip(rows6, ROWS_Y))
    s.append(("dark", ch(6) +
        '<div class="a lab" style="left:80px;top:122px">As 5 regras</div>'
        '<div class="a H" style="left:80px;top:185px;width:940px;font-size:104px;white-space:nowrap">Escreve <span class="r">essas.</span></div>' + txt))
    ck = "".join(f'<div class="li" style="font-size:31px"><i></i>{t}</div>' for t in ["Horário", "Ajustes", "Pausa", "Cancelamento", "Canal"])
    s.append(("", ch(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz agora</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:112px">Manda junto com <span class="r">as boas-vindas.</span></div>'
        f'<div class="a obj notes" style="left:90px;top:{LY + 20}px;width:680px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        f'<div class="t">Regras da consultoria</div><div class="d">uma página só</div>{ck}</div>'
        '<div class="a hw" style="left:800px;top:860px;width:240px;font-size:54px;transform:rotate(4deg)">uma página só.</div>'
        '<div class="a hw" style="left:800px;top:1120px;width:240px;font-size:46px;transform:rotate(-3deg)">salva pra<br>montar<br>a sua ✓</div>'))
    s.append(("", ch(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:104px">Qual regra você precisava ter escrito <span class="r">ontem?</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


CAPTION = """Aluno manda áudio domingo 23h e você responde?

Sem regra escrita, todo aluno vira exceção. E cada exceção abre a próxima.

As 5 regras que toda consultoria precisa ter escritas:

1. Horário: mensagens respondidas em até 24h úteis.
2. Ajustes: plano revisado no check-in, não a cada mensagem.
3. Pausa: quantos dias por ciclo e com que aviso.
4. Cancelamento: como funciona e o que é devolvido.
5. Canal: dúvida no canal certo, não no seu direct pessoal.

Combinado antes não é discutido depois. Regra escrita protege a relação, e você para de negociar caso a caso.

Manda numa página só, junto com as boas-vindas.

Qual regra você precisava ter escrito ontem?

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

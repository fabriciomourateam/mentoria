# Protótipo "Sua hora" no estilo LEVE + recursos disruptivos:
# texto atravessando a emenda, objetos reais (WhatsApp, cronômetro, cupom, Notas), anotações à mão,
# slide-pergunta e a linha que muda de forma (vira cronômetro, bifurca nas 2 saídas, vira seta no CTA).
# Uso: python3 proto_hora.py -> c04-hora-real-proto/index.html ; render com o mesmo script de 8 slides.
import os, math

HERE = os.path.dirname(os.path.abspath(__file__))
CAPA = os.environ.get("CAPA", "")
OUT = os.path.join(HERE, "c04-hora-real-proto" + ("-capa" + CAPA if CAPA else ""))
W, H, LY = 1080, 1350, 700  # LY = altura da linha
ORANGE, CREAM = 4, 6         # slides especiais (1-based)


def X(i, x):  # x local do slide i -> x no painel
    return (i - 1) * W + x


def scribble(w=200, h=100, turns=1.18, seed=1.0):
    """Elipse feita 'à mão' (preserveAspectRatio none + stroke que não escala)."""
    pts = []
    n = 70
    for k in range(n + 1):
        t = k / n * turns * 2 * math.pi - 0.5
        j = 1 + 0.045 * math.sin(3.1 * t + seed) + 0.03 * math.cos(5.3 * t + seed * 2)
        drift = (k / n) * 0.06
        pts.append((100 + 94 * j * math.cos(t) * (1 - drift), 50 + 44 * j * math.sin(t) * (1 + drift / 2)))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return (f'<svg class="hand" viewBox="0 0 200 100" preserveAspectRatio="none">'
            f'<path d="{d}" vector-effect="non-scaling-stroke"/></svg>')


def circ(txt, seed=1.0):
    return f'<span class="circ">{txt}{scribble(seed=seed)}</span>'


def arrow(x, y, w, h, flip=False, cls=""):
    """Seta à mão (curva + ponta), caixa em coordenadas absolutas do painel."""
    d = "M5,10 C 40,5 80,30 95,85" if not flip else "M95,10 C 60,5 20,30 5,85"
    tip = "M82,72 L95,88 L99,66" if not flip else "M18,72 L5,88 L1,66"
    return (f'<svg class="harrow {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" viewBox="0 0 100 100" preserveAspectRatio="none">'
            f'<path d="{d}" vector-effect="non-scaling-stroke"/><path d="{tip}" vector-effect="non-scaling-stroke"/></svg>')


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#999;font-family:Inter,sans-serif}
#pano{position:relative;width:8640px;height:1350px;overflow:hidden;background:#F7F2EB;color:#17110c}
.s{position:absolute;top:0;width:1080px;height:1350px;overflow:hidden;
 background:radial-gradient(60% 30% at 92% 104%,rgba(255,150,60,.14),transparent 70%),#F7F2EB}
.s.orange{background:radial-gradient(70% 50% at 80% 8%,rgba(255,220,160,.45),transparent 60%),linear-gradient(165deg,#FFA049 0%,#F46A1E 45%,#D9480F 100%)}
.s.dark{background:radial-gradient(70% 40% at 90% 105%,rgba(255,138,42,.25),transparent 65%),#17110c;color:#F6EEE6}
.a{position:absolute}
.chrome{top:58px;left:80px;right:80px;display:flex;justify-content:space-between;font-family:"Space Mono",monospace;font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:rgba(23,17,12,.42)}
.dark .chrome{color:rgba(246,238,230,.45)} .orange .chrome{color:rgba(20,12,6,.55)}
.H{font-family:Anton,sans-serif;text-transform:uppercase;line-height:1.04;letter-spacing:.005em}
.r{background:linear-gradient(90deg,#F2581F,#FF9A3A);-webkit-background-clip:text;background-clip:text;color:transparent}
.dark .r{background:linear-gradient(90deg,#FF7A1A,#FFC15A);-webkit-background-clip:text;background-clip:text}
.lab{font-family:"Space Mono",monospace;font-size:22px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#E2601A}
.dark .lab{color:#FFB050} .orange .lab{color:#140c06}
.B{font-size:46px;line-height:1.3;font-weight:500;color:rgba(23,17,12,.78)} .B b{color:#17110c;font-weight:800}
.dark .B{color:rgba(246,238,230,.8)} .dark .B b{color:#fff}
.hw{font-family:Caveat,cursive;font-weight:700;color:#E8511A;line-height:1.05}
.dark .hw{color:#FFB050}
.circ{position:relative;display:inline-block;white-space:nowrap}
.hand{position:absolute;left:-7%;top:-22%;width:114%;height:144%;overflow:visible;pointer-events:none}
.hand path,.harrow path{fill:none;stroke:#E8511A;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.dark .hand path,.harrow.lt path{stroke:#FFB050}
.harrow{position:absolute;overflow:visible;z-index:6}
.giant{position:absolute;left:58px;top:218px;font-family:Anton,sans-serif;font-size:515px;line-height:.9;white-space:nowrap;z-index:5;color:#17110c;letter-spacing:-.005em}
/* WhatsApp */
.wa{background:#EFE7DE;border-radius:28px;overflow:hidden;box-shadow:0 24px 50px rgba(60,30,10,.18),0 2px 0 rgba(255,255,255,.6) inset;transform:rotate(-2deg)}
.wa .hd{background:#1F2C33;color:#E9EDEF;display:flex;align-items:center;gap:16px;padding:16px 24px;font-size:30px;font-weight:600}
.wa .hd i{width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#9fb3bd,#6d8591)}
.wa .hd small{display:block;font-size:18px;font-weight:400;opacity:.7}
.wa .bd{padding:20px 22px;display:flex;flex-direction:column;gap:12px}
.wa .m{align-self:flex-start;background:#fff;border-radius:0 18px 18px 18px;padding:14px 20px 10px;font-size:34px;line-height:1.25;max-width:88%;box-shadow:0 1px 1px rgba(0,0,0,.08)}
.wa .m em{display:block;text-align:right;font-style:normal;font-size:17px;color:#8696a0;margin-top:4px}
/* quiz */
.opt{display:flex;align-items:center;gap:26px;background:#fff;border:2.5px solid rgba(23,17,12,.12);border-radius:22px;padding:20px 28px;font-family:Anton,sans-serif;font-size:72px;box-shadow:0 10px 24px rgba(60,30,10,.06)}
.opt i{font-style:normal;width:62px;height:62px;border-radius:50%;display:grid;place-items:center;font-family:"Space Mono",monospace;font-weight:700;font-size:30px;color:#fff;background:linear-gradient(135deg,#F2581F,#FF9A3A)}
/* cronômetro */
.digits{font-family:Anton,sans-serif;font-size:130px;color:#140c06;text-align:center;letter-spacing:.02em}
.part{font-family:Anton,sans-serif;font-size:76px;color:#140c06;line-height:1.05} .part span{display:block;font-family:"Space Mono",monospace;font-size:28px;font-weight:700;letter-spacing:.08em;opacity:.65}
/* cupom */
.rc{background:#FFFDF8;font-family:"Space Mono",monospace;font-size:32px;line-height:1.55;color:#2a221c;padding:46px 44px 70px;transform:rotate(3deg);
 box-shadow:0 30px 60px rgba(60,30,10,.20);
 clip-path:polygon(0 0,100% 0,100% calc(100% - 18px),95% 100%,90% calc(100% - 18px),85% 100%,80% calc(100% - 18px),75% 100%,70% calc(100% - 18px),65% 100%,60% calc(100% - 18px),55% 100%,50% calc(100% - 18px),45% 100%,40% calc(100% - 18px),35% 100%,30% calc(100% - 18px),25% 100%,20% calc(100% - 18px),15% 100%,10% calc(100% - 18px),5% 100%,0 calc(100% - 18px))}
.rc .c{text-align:center} .rc .row{display:flex;justify-content:space-between} .rc hr{border:none;border-top:3px dashed #b9ada0;margin:14px 0}
.rc .tot{font-weight:700;font-size:38px}
/* notas */
.notes{background:#FFFEFB;border-radius:30px;box-shadow:0 24px 50px rgba(60,30,10,.16);overflow:hidden;transform:rotate(-1.5deg)}
.notes .top{display:flex;justify-content:space-between;padding:22px 30px 6px;color:#E0A100;font-size:28px;font-weight:600}
.notes .t{padding:6px 30px 0;font-size:44px;font-weight:800}
.notes .d{padding:2px 30px 10px;font-size:20px;color:#999}
.notes .li{display:flex;align-items:center;gap:20px;padding:12px 30px;font-size:36px;border-top:1px solid #f0ebe3}
.notes .li i{width:34px;height:34px;border-radius:50%;border:2.5px solid #cfc6bb}
.notes .li span{margin-left:auto;font-family:Caveat,cursive;font-weight:700;font-size:40px;color:#E8511A}
/* CTA */
.box{background:linear-gradient(135deg,#F46A1E,#FF9A3A);border-radius:24px;padding:34px 40px;box-shadow:0 20px 44px rgba(242,88,31,.28);color:#fff}
.box .H{font-size:104px;line-height:1;white-space:nowrap}
.box .lab{color:rgba(255,255,255,.8)}
svg#line{position:absolute;left:0;top:0;z-index:3;pointer-events:none}
.obj{z-index:4}
"""


def line_svg():
    cx, cy, r = X(ORANGE, 540), LY, 205
    f0, f1 = X(CREAM, 60), X(CREAM, 1020)       # bifurcação
    up, dn = LY - 150, LY + 150
    endx = X(8, 900)
    d = (f"M40,{LY} L{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy} A{r},{r} 0 0 1 {cx - r},{cy} M{cx + r},{cy} "
         f"L{f0},{LY} C{f0 + 90},{LY} {f0 + 90},{up} {f0 + 190},{up} L{f1 - 190},{up} C{f1 - 90},{up} {f1 - 90},{LY} {f1},{LY} "
         f"M{f0},{LY} C{f0 + 90},{LY} {f0 + 90},{dn} {f0 + 190},{dn} L{f1 - 190},{dn} C{f1 - 90},{dn} {f1 - 90},{LY} {f1},{LY} "
         f"L{endx},{LY} L{endx},{LY + 95}")
    ox = X(ORANGE, 0)
    ticks = "".join(
        f'<line x1="{cx + (r - 34) * math.cos(a):.1f}" y1="{cy + (r - 34) * math.sin(a):.1f}" x2="{cx + (r - 14) * math.cos(a):.1f}" y2="{cy + (r - 14) * math.sin(a):.1f}" stroke="#140c06" stroke-width="{6 if k % 3 == 0 else 3}" stroke-linecap="round"/>'
        for k in range(12) for a in [k * math.pi / 6])
    crown = (f'<rect x="{cx - 26}" y="{cy - r - 62}" width="52" height="34" rx="8" fill="#140c06"/>'
             f'<rect x="{cx - 10}" y="{cy - r - 30}" width="20" height="26" fill="#140c06"/>'
             f'<rect x="{cx + r * 0.62}" y="{cy - r * 0.92}" width="34" height="22" rx="6" fill="#140c06" transform="rotate(42 {cx + r * 0.62} {cy - r * 0.92})"/>')
    hand = ""
    return f"""<svg id="line" width="8640" height="1350" viewBox="0 0 8640 1350">
<defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8640" y2="0"><stop offset="0" stop-color="#F2581F"/><stop offset=".55" stop-color="#FF8A2A"/><stop offset="1" stop-color="#FFB050"/></linearGradient>
<clipPath id="co"><rect x="{ox}" y="0" width="{W}" height="1350"/></clipPath>
<clipPath id="nco"><rect x="0" y="0" width="{ox}" height="1350"/><rect x="{ox + W}" y="0" width="8640" height="1350"/></clipPath>
<filter id="gw" x="-2%" y="-300%" width="104%" height="700%"><feGaussianBlur stdDeviation="10"/></filter></defs>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#nco)">
 <path d="{d}" stroke="url(#lg)" stroke-width="34" opacity=".16" filter="url(#gw)"/>
 <path d="{d}" stroke="url(#lg)" stroke-width="16"/></g>
<path d="{d}" fill="none" stroke="#140c06" stroke-width="16" stroke-linejoin="round" clip-path="url(#co)"/>
{ticks}{crown}{hand}
<path d="M{endx - 34},{LY + 90} L{endx + 34},{LY + 90} L{endx},{LY + 132} Z" fill="#FF9A3A"/>
</svg>"""


def chrome(i, extra=""):
    return f'<div class="a chrome"><span>Fabricio Moura</span><span>{i:02d}/08</span></div>{extra}'


def slides():
    s = []
    # 1 — capa: "SUA HORA" atravessa pro slide 2
    s.append(("", chrome(1) +
        '<div class="a lab" style="left:80px;top:112px">A conta que ninguém faz #1</div>'
        '<div class="a" style="left:80px;top:150px;font-size:46px;font-weight:700;letter-spacing:-.02em">Sua consulta custa R$ 200.</div>'
        f'<div class="a" style="left:80px;top:{LY + 55}px;width:940px;font-size:86px;line-height:1.1;font-weight:800;letter-spacing:-.035em">'
        f'provavelmente vale {circ("menos da metade", 1.3)} disso.</div>'
        '<div class="a hw" style="left:80px;top:1150px;font-size:72px">arrasta e confere →</div>'))
    # 2 — "RA" + a consulta não acaba + print de WhatsApp
    s.append(("", chrome(2) +
        f'<div class="a H" style="left:80px;top:{LY + 38}px;width:920px;font-size:86px">A consulta não acaba <span class="r">na chamada.</span></div>'
        '<div class="a obj wa" style="left:70px;top:945px;width:690px">'
        '<div class="hd"><i></i><div>Aluno<small>online</small></div></div>'
        '<div class="bd"><div class="m">Fabricio, posso trocar o arroz da janta por batata?<em>23:47</em></div>'
        '<div class="m">e amanhã é perna mesmo?<em>23:48</em></div></div></div>'
        '<div class="a hw" style="left:790px;top:990px;width:270px;font-size:58px;transform:rotate(-4deg)">23h47.<br>Ninguém<br>paga por<br>isso.</div>'
        + arrow(770, 1225, 70, 60, flip=True)
        + '<div class="a lab" style="left:790px;top:1290px;color:rgba(23,17,12,.35);font-size:16px">exemplo ilustrativo</div>'))
    # 3 — slide-pergunta
    s.append(("", chrome(3) +
        '<div class="a lab" style="left:80px;top:300px">Antes de arrastar</div>'
        '<div class="a H" style="left:80px;top:350px;width:920px;font-size:128px">Chuta: quanto vale <span class="r">a sua hora?</span></div>'
        f'<div class="a" style="left:80px;top:{LY + 60}px;width:600px;display:flex;flex-direction:column;gap:22px">'
        '<div class="opt"><i>A</i>R$ 200</div><div class="opt"><i>B</i>R$ 100</div><div class="opt"><i>C</i>R$ 50</div></div>'
        '<div class="a hw" style="left:720px;top:900px;width:320px;font-size:58px;transform:rotate(-5deg)">comenta<br>seu chute<br>e arrasta</div>'
        + arrow(800, 1120, 120, 110)))
    # 4 — laranja: a linha vira cronômetro
    s.append(("orange", chrome(4) +
        '<div class="a lab" style="left:80px;top:150px">Exemplo ilustrativo</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:120px;color:#140c06">4 horas <span style="color:#fff">por aluno.</span></div>'
        f'<div class="a digits" style="left:0;width:1080px;top:{LY - 62}px">4H00</div>'
        '<div class="a" style="left:80px;top:960px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:26px 40px">'
        '<div class="part"><span>Consulta</span>1h</div><div class="part"><span>Montando o plano</span>1h</div>'
        '<div class="part"><span>Mensagens no mês</span>1h30</div><div class="part"><span>Ajustes</span>30min</div></div>'))
    # 5 — resposta com cupom fiscal
    s.append(("", chrome(5) +
        '<div class="a lab" style="left:80px;top:150px">Resposta</div>'
        '<div class="a H" style="left:80px;top:190px;white-space:nowrap;font-size:132px">Letra <span class="r">C.</span></div>'
        '<div class="a B" style="left:80px;top:380px;width:390px;font-size:38px">E depois de imposto, plataforma e ferramentas, <b>cai ainda mais.</b></div>'
        '<div class="a obj rc" style="left:500px;top:300px;width:540px">'
        '<div class="c"><b>CONSULTORIA ONLINE</b><br>exemplo ilustrativo</div><hr>'
        '<div class="row"><span>Consulta</span><span>200,00</span></div>'
        '<div class="row"><span>Tempo/aluno</span><span>4h00</span></div><hr>'
        '<div class="row"><span>Valor/hora</span><span>50,00</span></div>'
        '<div class="row"><span>Imposto e</span><span></span></div><div class="row"><span>ferramentas</span><span>-10,00</span></div><hr>'
        f'<div class="row tot"><span>SUA HORA</span>{circ("R$ 40", 2.2)}</div>'
        '<hr><div class="c" style="font-size:20px">*** obrigado pela preferência ***</div></div>'
        '<div class="a hw" style="left:110px;top:1000px;width:420px;font-size:60px;transform:rotate(-4deg)">e a consulta<br>era de R$ 200...</div>'
        + arrow(330, 1150, 200, 90)))
    # 6 — escuro: a linha bifurca nas duas saídas
    s.append(("dark", chrome(6) +
        '<div class="a lab" style="left:80px;top:150px">A virada</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:128px">Duas <span class="r">saídas.</span></div>'
        f'<div class="a" style="left:230px;top:{LY - 150 - 120}px;width:760px"><div class="H" style="font-size:52px"><span class="r">1.</span> Precifique o pacote inteiro</div>'
        '<div class="B" style="font-size:32px;margin-top:6px">Some o tempo de 3 meses e cobre com margem.</div></div>'
        f'<div class="a" style="left:230px;top:{LY + 150 + 22}px;width:760px"><div class="H" style="font-size:52px"><span class="r">2.</span> Menos tempo, mesmo cuidado</div>'
        '<div class="B" style="font-size:32px;margin-top:6px">Material pronto, check-in por formulário e horário fixo pras mensagens.</div></div>'
        f'<div class="a hw" style="left:0;width:1080px;text-align:center;top:{LY - 62}px;font-size:110px">ou</div>'
        '<div class="a hw" style="left:620px;top:1150px;width:420px;font-size:56px;transform:rotate(-4deg)">ou as duas juntas ;)</div>'))
    # 7 — desafio no formato Notas
    s.append(("", chrome(7) +
        '<div class="a lab" style="left:80px;top:150px">Faz agora</div>'
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:128px">Cronometra <span class="r">uma semana.</span></div>'
        f'<div class="a obj notes" style="left:120px;top:{LY + 50}px;width:640px">'
        '<div class="top"><span>‹ Notas</span><span>OK</span></div>'
        '<div class="t">Tempo fora da consulta</div><div class="d">anota cada minuto, por aluno</div>'
        '<div class="li"><i></i>Segunda<span>45 min</span></div><div class="li"><i></i>Terça<span>1h10</span></div>'
        '<div class="li"><i></i>Quarta<span>?</span></div><div class="li"><i></i>Quinta</div><div class="li"><i></i>Sexta</div></div>'
        '<div class="a hw" style="left:790px;top:900px;width:270px;font-size:52px;transform:rotate(4deg)">na sexta<br>você sabe<br>quanto vale<br>a sua hora</div>'
        '<div class="a hw" style="left:800px;top:1170px;width:260px;font-size:46px;transform:rotate(-3deg)">salva pra<br>começar<br>segunda ✓</div>'))
    # 8 — CTA (a linha desce em seta até a caixa)
    s.append(("", chrome(8) +
        '<div class="a H" style="left:80px;top:190px;width:920px;font-size:128px">Me conta o seu <span class="r">resultado.</span></div>'
        f'<div class="a obj box" style="left:80px;top:{LY + 140}px;width:920px"><div class="lab">Quer aplicar isso no seu negócio?</div><div class="H">Comenta MENTORIA</div></div>'
        '<div class="a" style="left:80px;top:1085px;width:170px;height:170px;border-radius:50%;background:url(../fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 6px #fff,0 0 0 9px #FF9A3A"></div>'
        '<div class="a B" style="left:290px;top:1090px;width:730px;font-size:38px">Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário. Ou toca no link da bio.</div>'))
    return s


def build():
    os.makedirs(OUT, exist_ok=True)
    sl = slides()
    if CAPA:
        sl[0] = (CAPA, sl[0][1])
    secs = "".join(f'<section class="s {cls}" style="left:{(i) * W}px">{html}</section>' for i, (cls, html) in enumerate(sl))
    c1 = "#F6EEE6" if CAPA == "dark" else "#17110c"
    giant = (f'<div class="giant" style="color:{c1};clip-path:inset(-50px calc(100% - 1022px) -50px -50px)">SUA H<span class="r">ORA</span></div>'
             '<div class="giant" style="clip-path:inset(-50px -50px -50px 1022px)">SUA H<span class="r">ORA</span></div>')
    doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
           '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
           f'<style>{CSS}</style></head><body><div id="pano">{secs}{line_svg()}{giant}</div>'
           '<script>document.fonts.ready.then(()=>{document.body.dataset.ready="1"})</script></body></html>')
    open(os.path.join(OUT, "index.html"), "w").write(doc)
    print("ok", OUT)


if __name__ == "__main__":
    build()

# Reels de teste (motion graphics, 1080x1920) dos carrosséis c18/c19/c20: 5 variantes por tema (gancho, capa e layout diferentes).
# Uso: python3 gen_reels_teste.py  -> ../reels/testes/<tema>-vN/reel.html ; render: node render-reel-teste.cjs <pasta>
import os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "reels", "testes")
TOTAL = 22.4
SC = [(0, 5.0), (5.0, 9.8), (9.8, 14.4), (14.4, 18.8), (18.8, 22.4)]

def em(s):  # [[laranja]]
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="r">\1</span>', html.escape(s, quote=False))

TOPICS = {
"c18-preco": dict(
  ctx_l="A conversa de sempre", ctx_h="Barato chama [[muita cobrança.]]",
  chat=[("l", "quanto custa o acompanhamento?"), ("m", "R$ 150 por mês"), ("l", "barato! fechado"), ("l", "dá pra você me responder o dia todo?")],
  cnt=("R$ ", 6000, ""), cnt_l="40 alunos × R$ 150", res="= o mesmo que 20 alunos × R$ 300.", res2="Mesmo faturamento. Metade do trabalho.",
  st_h="Antes de subir o preço, confere:", steps=["O que ele recebe de verdade", "Quanto do seu tempo ele consome", "Qual resultado ele leva pra casa"],
  cta="Quanto vale o resultado que você entrega?", tag="Preço",
  body="Preço baixo atrai quem compara só o valor e some no primeiro obstáculo. Exemplo ilustrativo: 40 alunos a R$ 150 faturam R$ 6.000. 20 alunos a R$ 300 faturam o mesmo, com metade dos alunos pra acompanhar.\n\nAntes de mexer no preço, confere o que ele recebe de verdade, quanto do seu tempo ele consome e qual resultado ele leva pra casa.",
  hooks=[
   dict(t="Seu aluno paga R$ 150 e você atende como se fosse R$ 1.500?", s="big"),
   dict(t="40 alunos a R$ 150 ou 20 a R$ 300? Quem fatura mais?", s="quiz", opts=["Os 40", "Os 20", "Dá igual"]),
   dict(t="Preço baixo é o jeito mais caro de ter aluno.", s="num", num="R$ 150", numl="é o preço que mais custa"),
   dict(t="Ele achou barato. Dois meses depois, te chama às 23h.", s="chat", msgs=["quanto custa?", "R$ 150 por mês", "barato! fechado", "dá pra responder agora? 23:48"]),
   dict(t="Você cobra pouco e trabalha muito. A conta não fecha.", s="notes", ttl="A conta do preço"),
  ]),
"c19-lista-espera": dict(
  ctx_l="A conversa que perde venda", ctx_h="O não custou [[um aluno.]]",
  chat=[("l", "oi, quero entrar na consultoria"), ("m", "no momento estou sem vaga 😕"), ("l", "tudo bem, obrigado"), ("l", "acabei fechando com outro profissional")],
  cnt=("", 10, ""), cnt_l="pessoas na fila por mês", res="= 3 a 5 alunos no próximo ciclo.", res2="Sem gastar um real com captação.",
  st_h="Monta a sua fila:", steps=["Pede nome e WhatsApp antes do não", "Diz o prazo de abertura", "Avisa quando abrir a vaga"],
  cta="Quantas pessoas você já deixou escapar?", tag="Lista de espera",
  body="Um não esfria o interessado. Uma lista de espera faz ele voltar quando você chama. Exemplo ilustrativo: 10 pessoas na fila por mês podem virar 3 a 5 alunos no próximo ciclo, sem gastar com captação.\n\nComo montar: pede nome e WhatsApp antes do não, diz o prazo de abertura e avisa quando abrir a vaga.",
  hooks=[
   dict(t="Agenda cheia e você respondeu “não tenho vaga”?", s="big"),
   dict(t="Cada “sem vaga” pode ser um aluno que fechou com outro.", s="quiz", opts=["Quase todos voltam", "Metade volta", "Quase ninguém volta"]),
   dict(t="Você perdeu 10 vendas esse mês e nem percebeu.", s="num", num="10", numl="vendas que saíram pela porta"),
   dict(t="Ele quis entrar. Você disse não. Ele fechou com outro.", s="chat", msgs=["oi, quero entrar", "no momento sem vaga 😕", "tudo bem, obrigado", "fechei com outro profissional"]),
   dict(t="Sem vaga? Então manda isso.", s="notes", ttl="Resposta pra sem vaga"),
  ]),
"c20-prova": dict(
  ctx_l="A conversa de sempre", ctx_h="Sem registro, [[sem venda.]]",
  chat=[("l", "você tem resultado de alunos?"), ("m", "tenho vários!"), ("l", "pode me mandar?"), ("m", "vou achar e já te envio…")],
  cnt=("", 30, ""), cnt_l="alunos ativos", res="= 30 histórias, se você registrou.", res2="Cada mês sem registro é uma prova a menos.",
  st_h="Registra assim:", steps=["Foto e medidas no dia 1", "Check-in no mesmo padrão todo mês", "Depoimento pedido no auge do resultado"],
  cta="Quantos alunos têm antes e depois?", tag="Prova de resultado",
  body="Resultado sem registro vira só memória, e memória não vende pra quem ainda não te conhece. Exemplo ilustrativo: 30 alunos ativos são 30 histórias, se você registrou desde o dia 1.\n\nComo registrar: foto e medidas no dia 1, check-in no mesmo padrão todo mês e depoimento pedido no auge do resultado (e sempre com autorização).",
  hooks=[
   dict(t="Seu aluno emagreceu e você não tem prova nenhuma?", s="big"),
   dict(t="Depoimento: pedir no fim do plano ou no auge do resultado?", s="quiz", opts=["No fim do plano", "No auge", "Se ele pedir"]),
   dict(t="30 alunos, 30 histórias. Você guardou quantas?", s="num", num="30", numl="histórias. Quantas você guardou?"),
   dict(t="Te pediram resultado e você ficou procurando print.", s="chat", msgs=["você tem resultado de alunos?", "tenho vários!", "pode mandar?", "vou achar e já te envio…"]),
   dict(t="Resultado sem registro vira só memória.", s="notes", ttl="Check-in do mês"),
  ]),
}

# cada variante: tema visual (th) + estilo do gancho vem do hook.s
THEMES = ["claro", "escuro", "laranja", "creme", "notas"]

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:Inter,sans-serif}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;color:var(--ink);background:var(--bg)}
.claro{--bg:#F7F2EB;--ink:#17110c;--mut:rgba(23,17,12,.6);--ac:#F2581F;--card:#fff;--cardink:#17110c}
.creme{--bg:#EFE7DE;--ink:#17110c;--mut:rgba(23,17,12,.6);--ac:#E8511A;--card:#fff;--cardink:#17110c}
.escuro{--bg:#111113;--ink:#F4EFE8;--mut:rgba(244,239,232,.62);--ac:#FF8A2A;--card:rgba(255,255,255,.07);--cardink:#F4EFE8}
.notas{--bg:#17110c;--ink:#F6EEE6;--mut:rgba(246,238,230,.62);--ac:#FFB050;--card:#FFFEFB;--cardink:#17110c}
.laranja{--bg:#F46A1E;--ink:#140c06;--mut:rgba(20,12,6,.7);--ac:#fff;--card:#fff;--cardink:#140c06}
.escuro #stage,.notas #stage{background:radial-gradient(90% 50% at 100% 100%,rgba(242,88,31,.32),transparent 60%),var(--bg)}
.laranja #stage{background:linear-gradient(165deg,#FFA049 0%,#F46A1E 45%,#D9480F 100%)}
.claro #stage,.creme #stage{background:radial-gradient(60% 30% at 92% 104%,rgba(255,150,60,.2),transparent 70%),var(--bg)}
.sc{position:absolute;inset:0;padding:150px 80px 190px;opacity:0;display:flex;flex-direction:column;justify-content:center;gap:34px}
.H{font-family:Anton,sans-serif;text-transform:uppercase;line-height:1.06;letter-spacing:.005em}
.r{color:var(--ac)}
.laranja .r{color:#fff}
.lab{font-family:"Space Mono",monospace;font-weight:700;font-size:30px;letter-spacing:.08em;text-transform:uppercase;color:var(--ac)}
.laranja .lab{color:#140c06}
.B{font-size:52px;line-height:1.28;font-weight:600;color:var(--mut)}
.it{opacity:0}
.brand{position:absolute;top:70px;left:80px;right:80px;display:flex;justify-content:space-between;font-family:"Space Mono",monospace;font-size:28px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);z-index:5}
.bar{position:absolute;left:80px;right:80px;bottom:120px;height:8px;border-radius:4px;background:rgba(127,127,127,.25);z-index:5}
.bar i{display:block;height:100%;width:0;border-radius:4px;background:var(--ac)}
.laranja .bar i{background:#140c06}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,138,42,.28),transparent 65%);z-index:0;pointer-events:none}
.sc{z-index:2}
.hook .H{font-size:128px}
.hook.sm .H{font-size:104px}
.word{display:inline-block;opacity:0}
/* quiz */
.opt{display:flex;align-items:center;gap:26px;background:var(--card);color:var(--cardink);border:2.5px solid rgba(127,127,127,.2);border-radius:26px;padding:26px 34px;font-family:Anton,sans-serif;font-size:76px;box-shadow:0 14px 30px rgba(0,0,0,.12)}
.opt i{font-style:normal;width:72px;height:72px;border-radius:50%;display:grid;place-items:center;font-family:"Space Mono",monospace;font-weight:700;font-size:34px;color:#fff;background:linear-gradient(135deg,#F2581F,#FF9A3A);flex:none}
/* num */
.bignum{font-family:Anton,sans-serif;font-size:340px;line-height:1;color:var(--ac);letter-spacing:-.01em}
/* chat */
.phone{background:#EFE7DE;border-radius:38px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.25)}
.phone .hd{background:#1F2C33;color:#E9EDEF;display:flex;align-items:center;gap:20px;padding:22px 30px;font-size:36px;font-weight:600}
.phone .hd i{width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#9fb3bd,#6d8591)}
.phone .bd{padding:28px 26px;display:flex;flex-direction:column;gap:16px;min-height:520px}
.bub{align-self:flex-start;background:#fff;color:#111;border-radius:0 22px 22px 22px;padding:20px 28px;font-size:44px;line-height:1.25;max-width:86%;box-shadow:0 1px 1px rgba(0,0,0,.08)}
.bub.m{align-self:flex-end;background:#D9FDD3;border-radius:22px 0 22px 22px}
.dots{align-self:flex-start;background:#fff;border-radius:0 22px 22px 22px;padding:22px 30px;display:flex;gap:10px}
.dots b{width:16px;height:16px;border-radius:50%;background:#9aa6ac}
/* notes */
.note{background:var(--card);color:var(--cardink);border-radius:36px;box-shadow:0 30px 70px rgba(0,0,0,.28);overflow:hidden}
.note .tp{display:flex;justify-content:space-between;padding:28px 36px 6px;color:#E0A100;font-size:34px;font-weight:600}
.note .tt{padding:10px 36px 14px;font-size:62px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.note .li{display:flex;align-items:center;gap:26px;padding:22px 36px;font-size:44px;font-weight:600;border-top:1.5px solid #eee6dc}
.note .li i{width:44px;height:44px;border-radius:50%;border:3px solid #cfc6bb;flex:none;position:relative}
.note .li.ok i{background:#F2581F;border-color:#F2581F}
.note .li.ok i::after{content:"";position:absolute;left:12px;top:5px;width:11px;height:20px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg)}
/* contas */
.row{display:flex;align-items:baseline;gap:24px}
.cnt{white-space:nowrap;font-family:Anton,sans-serif;font-size:260px;line-height:1;color:var(--ac)}
.eq{font-family:Anton,sans-serif;font-size:96px;text-transform:uppercase;line-height:1.08}
/* steps */
.step{display:flex;align-items:center;gap:30px;background:var(--card);color:var(--cardink);border-radius:28px;padding:30px 36px;font-size:56px;font-weight:800;letter-spacing:-.02em;line-height:1.12;box-shadow:0 14px 34px rgba(0,0,0,.12)}
.step i{font-style:normal;width:84px;height:84px;border-radius:50%;display:grid;place-items:center;font-family:Anton,sans-serif;font-weight:400;font-size:52px;color:#fff;background:linear-gradient(135deg,#F2581F,#FF9A3A);flex:none}
/* cta */
.cbox{background:linear-gradient(135deg,#F46A1E,#FF9A3A);border-radius:32px;padding:48px 52px;color:#fff;box-shadow:0 26px 60px rgba(242,88,31,.35)}
.laranja .cbox{background:#140c06}
.cbox .lab{color:rgba(255,255,255,.85)}
.cbox .H{font-size:112px;line-height:1;margin-top:10px;white-space:nowrap}
.me{width:200px;height:200px;border-radius:50%;background:url(../../../business/fotos/retrato.jpg) 43% 25%/240% auto;box-shadow:0 0 0 7px #fff,0 0 0 11px #FF9A3A;flex:none}
"""

JS = r"""
const TOTAL=%(total)s, SC=%(sc)s;
const E=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const B=x=>{x=Math.max(0,Math.min(1,x));const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const scs=[...document.querySelectorAll('.sc')];
const bar=document.querySelector('.bar i'), glow=document.querySelector('.glow');
window.setT=function(t){
  scs.forEach((s,i)=>{const [a,b]=SC[i]; const inn=E((t-a)/.35), out=i<4?E((b-t)/.3):1;
    const o=(t>=a&&t<b)?Math.min(inn,out):0; s.style.opacity=o; s.style.visibility=o>0?'visible':'hidden';
    const p=Math.max(0,Math.min(1,(t-a)/(b-a))); s.style.transform=`scale(${1+0.025*p}) translateY(${(1-inn)*30}px)`;
    s.querySelectorAll('.it').forEach(el=>{const d=parseFloat(el.dataset.d||0), q=B((t-a-d)/.55), q2=E((t-a-d)/.4), k=el.dataset.a||'up';
      el.style.opacity=q2;
      el.style.transform= k==='pop'?`scale(${0.7+0.3*q})`: k==='left'?`translateX(${(1-q)*-80}px)`: k==='right'?`translateX(${(1-q)*80}px)`:`translateY(${(1-q)*50}px)`;});
    s.querySelectorAll('.cn').forEach(el=>{const d=parseFloat(el.dataset.d||0), q=E((t-a-d)/1.4), to=+el.dataset.to; el.textContent=el.dataset.pre+Math.round(to*q).toLocaleString('pt-BR')+el.dataset.suf;});
    s.querySelectorAll('.dots').forEach(el=>{const d=parseFloat(el.dataset.d||0), dd=parseFloat(el.dataset.u||1);
      const on=(t-a)>=d&&(t-a)<d+dd; el.style.display=on?'flex':'none'; [...el.children].forEach((c,k)=>c.style.opacity=.35+.65*Math.abs(Math.sin((t*5)-k*.8)));});
  });
  bar.style.width=(t/TOTAL*100)+'%%'; glow.style.transform=`translate(${Math.sin(t*.5)*80}px,${Math.cos(t*.4)*90}px)`;
};
window.COVER_T=%(cover)s; window.TOTAL=TOTAL; document.fonts.ready.then(()=>{setT(0);document.body.dataset.ready='1'});
"""

def it(inner, d, a="up", cls="", tag="div"):
    return f'<{tag} class="it {cls}" data-d="{d}" data-a="{a}">{inner}</{tag}>'

def words(text, d0=0.15, step=0.11):
    parts = re.split(r"(\[\[.+?\]\])", text)
    out, k = [], 0
    for p in parts:
        cls = ""
        if p.startswith("[["):
            p = p[2:-2]; cls = " r"
        for w in p.split():
            out.append(f'<span class="it word{cls}" data-d="{d0 + k * step:.2f}" data-a="up">{html.escape(w, quote=False)}</span>')
            k += 1
    return " ".join(out)

def hook_scene(T, h):
    s = h["s"]; t = h["t"]
    big = len(t) > 55
    lab = it(f'<div class="lab">{T["tag"]}</div>', 0, "left")
    if s == "big":
        body = lab + f'<div class="H" style="font-size:{108 if big else 128}px">{words(t)}</div>' + it('<div class="B" style="font-size:46px">arrasta pra ver a conta →</div>', 1.6)
    elif s == "quiz":
        opts = "".join(it(f'<div class="opt"><i>{l}</i>{html.escape(o)}</div>', 1.3 + k * 0.35, "right") for k, (l, o) in enumerate(zip("ABC", h["opts"])))
        body = it('<div class="lab">Chuta aí</div>', 0, "left") + f'<div class="H" style="font-size:96px">{words(t, .1, .08)}</div>' + f'<div style="display:flex;flex-direction:column;gap:22px;margin-top:10px">{opts}</div>'
    elif s == "num":
        body = lab + it(f'<div class="bignum cn" data-pre="" data-suf="" data-to="{re.sub(chr(82)+chr(36)+chr(32), "", h["num"]).replace(".", "") if h["num"][0].isdigit() else re.sub(r"[^0-9]", "", h["num"])}" data-d=".2">0</div>', 0.1, "pop") \
            + f'<div class="H" style="font-size:92px">{words(t, 1.3, .09)}</div>'
        # prefixo R$ se houver
        if h["num"].startswith("R$"):
            body = body.replace('data-pre=""', 'data-pre="R$ "')
    elif s == "chat":
        bs = ""; d = 0.5
        for k, m in enumerate(h["msgs"]):
            side = "m" if k % 2 == 1 and k < 3 else ""
            if k == 3: side = ""
            bs += f'<div class="dots it" data-d="{d - 0.4:.2f}" data-u="0.4" data-a="up"><b></b><b></b><b></b></div>' if False else ""
            bs += it(f'<div class="bub {side}">{html.escape(m)}</div>', d, "up", "", "div")
            d += 0.55
        body = f'<div class="phone"><div class="hd"><i></i><div>Aluno</div></div><div class="bd">{bs}</div></div>' + f'<div class="H" style="font-size:{92 if big else 104}px;margin-top:20px">{words(t, 2.9, .08)}</div>'
    else:  # notes
        lis = "".join(f'<div class="li it {"ok" if k < 1 else ""}" data-d="{0.7 + k * .4:.2f}" data-a="left"><i></i>{html.escape(x)}</div>' for k, x in enumerate(T["steps"]))
        body = f'<div class="H" style="font-size:{104 if len(t) < 40 else 90}px">{words(t, .1, .09)}</div>' + it(f'<div class="note"><div class="tp"><span>‹ Notas</span><span>OK</span></div><div class="tt">{html.escape(h["ttl"])}</div>{lis}</div>', 0.6, "up")
    return f'<div class="sc hook">{body}</div>'

def build_topic(slug, T):
    for v, h in enumerate(T["hooks"], 1):
        th = THEMES[v - 1]
        chat = ""
        for k, (side, m) in enumerate(T["chat"]):
            chat += it(f'<div class="bub {"m" if side == "m" else ""}">{html.escape(m)}</div>', 0.9 + k * 0.7, "up")
        s2 = f'<div class="sc">{it(f"<div class=lab>{T[chr(99)+chr(116)+chr(120)+chr(95)+chr(108)]}</div>", 0, "left")}' \
             f'<div class="H it" data-d="0.15" data-a="up" style="font-size:112px">{em(T["ctx_h"])}</div>' \
             f'<div class="phone it" data-d="0.5" data-a="up"><div class="hd"><i></i><div>Contato</div></div><div class="bd">{chat}</div></div>' \
             f'{it("<div class=B style=font-size:34px>exemplo ilustrativo</div>", 3.6)}</div>'
        pre, num, suf = T["cnt"]
        s3 = f'<div class="sc">{it("<div class=lab>A conta que ninguém faz</div>", 0, "left")}' \
             f'<div class="row it" data-d="0.2" data-a="pop"><div class="cn cnt" data-pre="{pre}" data-suf="{suf}" data-to="{num}" data-d="0.4">0</div></div>' \
             f'{it(f"<div class=H style=font-size:70px>{html.escape(T[chr(99)+chr(110)+chr(116)+chr(95)+chr(108)])}</div>", 1.1)}' \
             f'{it(f"<div class=eq>{em(T[chr(114)+chr(101)+chr(115)])}</div>", 2.0, "pop")}' \
             f'{it(f"<div class=B>{html.escape(T[chr(114)+chr(101)+chr(115)+chr(50)])}</div>", 3.0)}</div>'
        stp = "".join(it(f'<div class="step"><i>{k}</i><span>{html.escape(x)}</span></div>', 0.9 + (k - 1) * 0.8, "left") for k, x in enumerate(T["steps"], 1))
        s4 = f'<div class="sc">{it("<div class=lab>Faz agora</div>", 0, "left")}<div class="H it" data-d="0.15" style="font-size:96px">{html.escape(T["st_h"])}</div><div style="display:flex;flex-direction:column;gap:26px">{stp}</div></div>'
        s5 = f'<div class="sc">{it(f"<div class=H style=font-size:104px;line-height:1.15>{em(T[chr(99)+chr(116)+chr(97)])}</div>", 0.1)}' \
             f'{it("<div class=cbox><div class=lab>Quer aplicar isso no seu negócio?</div><div class=H>Comenta MENTORIA</div></div>", 0.9, "pop")}' \
             f'{it("<div style=display:flex;align-items:center;gap:34px><div class=me></div><div class=B style=font-size:44px;color:var(--ink)>Eu te chamo no direct pra uma <b>avaliação gratuita</b> do seu cenário.</div></div>", 1.7)}</div>'
        doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body class="{th}"><div id="stage"><div class="glow" style="left:-200px;top:300px"></div>
<div class="brand"><span>Fabricio Moura · Mentoria</span><span>{v}/5</span></div>
{hook_scene(T, h)}{s2}{s3}{s4}{s5}<div class="bar"><i></i></div></div>
<script>{JS % dict(total=TOTAL, sc=json.dumps(SC), cover={"big":2.6,"quiz":3.6,"num":3.4,"chat":4.4,"notes":3.4}[h["s"]])}</script></body></html>"""
        d = os.path.join(OUT, f"{slug}-v{v}")
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "reel.html"), "w").write(doc)
        cap = f'{h["t"]}\n\n{T["body"]}\n\nComenta MENTORIA que eu te chamo pra uma avaliação gratuita do seu cenário. Ou toca no link da bio.\n\n#consultoriaonline #nutricionista #personaltrainer #mentoria #empreendedorismodigital'
        open(os.path.join(d, "legenda.txt"), "w").write(cap)
        print("ok", d)

if __name__ == "__main__":
    for k, T in TOPICS.items():
        build_topic(k, T)

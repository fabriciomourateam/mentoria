# Destaques (highlights) do @fabriciomoura.mentoria: capas + stories 1080x1920 no estilo glassflow.
# Uso: python3 destaques.py  -> destaques/index.html (todas as telas lado a lado); render com render-destaques.cjs
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "destaques")

# ícones (traço) para as capas, viewBox 0 0 100 100
ICON = {
    "sobre": '<circle cx="50" cy="36" r="16"/><path d="M18 86c4-18 17-26 32-26s28 8 32 26"/>',
    "metodo": '<path d="M50 12 88 32 50 52 12 32Z"/><path d="M12 50l38 20 38-20"/><path d="M12 68l38 20 38-20"/>',
    "praquem": '<circle cx="50" cy="50" r="36"/><circle cx="50" cy="50" r="20"/><circle cx="50" cy="50" r="5" fill="currentColor"/>',
    "funciona": '<rect x="18" y="14" width="64" height="76" rx="8"/><path d="M32 38l6 6 12-12M32 64l6 6 12-12M58 40h12M58 66h12"/>',
    "duvidas": '<circle cx="50" cy="50" r="38"/><path d="M38 40c0-8 6-13 12-13s12 5 12 12c0 9-12 10-12 19"/><circle cx="50" cy="72" r="3.5" fill="currentColor"/>',
    "avaliacao": '<path d="M16 22h68v46H46L28 84V68H16Z"/><path d="M32 40h36M32 52h24"/>',
}

# Cada destaque: nome (aparece no Instagram), ícone, telas.
# Markup: **negrito**, [[laranja]]. Tipos: hero (título grande + texto), list (título + itens), cta.
D = [
  ("SOBRE", "sobre", [
    dict(k="hero", photo="policial.jpg", lab="Antes de tudo", h="Eu era [[policial militar]]",
         b="Farda, escala e salário certo todo mês. **O tipo de estabilidade que muita gente passa a vida tentando conquistar.**"),
    dict(k="hero", lab="Em paralelo", h="Eu tinha uma [[consultoria online]]",
         b="Atendia nas horas vagas, entre um plantão e outro. **Era ali que eu queria crescer.**"),
    dict(k="hero", lab="O problema", h="Bati no [[teto]]",
         b="Mais aluno era mais hora. A agenda enchia e o negócio não andava junto. **Eu era o gargalo da minha própria consultoria.**"),
    dict(k="hero", lab="A virada", h="Mudei a [[forma de vender]]",
         b="Saí da consulta avulsa e passei a vender acompanhamento. **Processo na entrada, na entrega e na renovação.** Aplicado todo dia, sem pular etapa."),
    dict(k="hero", lab="O que aconteceu", h="Em [[15 dias]] o jogo virou",
         b="O resultado apareceu já nas primeiras semanas. Depois veio o time, os números olhados toda semana e eu **saindo do operacional.**"),
    dict(k="hero", photo="palco-tijolo.jpg", lab="Hoje", h="[[+200]] alunos ativos",
         b="Mais de **2 mil transformações** na consultoria online. Com time, processo e sem eu precisar estar em todo atendimento."),
    dict(k="cta", photo="trofeus-edit.jpg", lab="Agora é a sua vez", h="Eu te entrego o [[caminho]]",
         b="Pra você que já atende e quer crescer sem viver na agenda. **Me manda no direct:**"),
  ]),
  ("MÉTODO", "metodo", [
    dict(k="hero", lab="Imagina", h="Sua consultoria rodando [[sem depender de você]]",
         b="Aluno novo entrando toda semana. Renovação planejada. **Números na mão e o seu tempo de volta.**"),
    dict(k="ab", lab="O que muda", h="Antes e [[depois]]", items=[
        ("Agenda cheia e caixa apertado", "Programa com preço calculado e margem"),
        ("Depender de indicação", "Captação com conteúdo, indicação e tráfego"),
        ("Aluno que some no 2º mês", "Jornada e renovação planejadas"),
        ("Decidir no achismo", "Indicadores toda semana"),
        ("Você fazendo tudo", "Processos que você delega")]),
    dict(k="hero", lab="O caminho", h="Método<br>[[C.E.O.]]",
         b="**Clareza** do cenário. **Estrutura** do negócio. **Operação** escalável. A mesma ordem que eu segui pra sair do teto."),
    dict(k="val", lab="C · Clareza", h="Pare de [[adivinhar]]", items=[
        ("Raio-X completo", "Ticket, renovação e conversão do seu negócio na mesa"),
        ("Origem de cada aluno", "Você descobre o que realmente traz gente"),
        ("Gargalo número 1", "Onde mexer primeiro pra ter mais resultado"),
        ("Plano de 90 dias", "O que fazer e em que ordem")]),
    dict(k="val", lab="E · Estrutura", h="Cada aluno [[vale mais]]", items=[
        ("Programa de 3, 6 ou 12 meses", "No lugar da consulta avulsa"),
        ("Preço calculado", "Com margem, sem chute"),
        ("Jornada do aluno", "Renovação pensada desde o primeiro dia"),
        ("Script de WhatsApp e call", "Com quebra de objeções e follow-up")]),
    dict(k="val", lab="O · Operação", h="Cresça [[sem mais horas]]", items=[
        ("Captação previsível", "Conteúdo, indicação e tráfego"),
        ("Indicadores semanais", "Você sabe o que está funcionando"),
        ("Pró-labore, preço mínimo e DRE", "O seu dinheiro separado do da empresa"),
        ("O que delegar e como", "Pra você sair do operacional")]),
    dict(k="cta", lab="Quer isso no seu negócio?", h="Bora montar o [[seu]]",
         b="Me manda **MENTORIA** no direct que eu te chamo pra uma avaliação gratuita do seu cenário."),
  ]),
  ("COMO FUNCIONA", "funciona", [
    dict(k="list", lab="É pra você se", h="Você já [[atende]]", ok=True,
         items=["Já atende e entrega resultado pro aluno", "Sente que mais aluno virou mais hora", "Quer depender menos de indicação",
                "Quer crescer sem aumentar a agenda"],
         b="**Ainda não é o momento** se você não atende nenhum aluno ou procura fórmula mágica."),
    dict(k="val", lab="Começa por você", h="Diagnóstico [[individual]]", items=[
        ("Eu leio os seus números", "Faturamento, ticket, renovação, conversão e origem dos alunos"),
        ("Diagnóstico escrito por mim", "Onde está o seu gargalo e o que ele está te custando"),
        ("Plano de 90 dias", "Personalizado, com o que fazer em cada semana")]),
    dict(k="val", lab="Ferramentas prontas", h="Elas [[calculam]] por você", items=[
        ("Calculadora de preço", "Quanto cobrar pra ter margem de verdade"),
        ("LTV e ponto de equilíbrio", "Quanto vale cada aluno e quanto você precisa vender"),
        ("Funil e tráfego", "Quantos contatos viram aluno e quanto investir"),
        ("Planilha de indicadores e DRE", "A saúde do negócio numa tela só")]),
    dict(k="val", lab="Pronto pra usar", h="Copia e [[aplica]]", items=[
        ("Scripts de WhatsApp", "Do primeiro contato ao fechamento"),
        ("Roteiro de call de avaliação", "Com as objeções mais comuns e como responder"),
        ("Modelos de oferta e precificação", "Programas montados pra você adaptar"),
        ("Follow-up e renovação", "Mensagens pra cada momento da jornada")]),
    dict(k="val", lab="Acompanhamento", h="Você não fica [[sozinho]]", items=[
        ("Calls ao vivo em grupo", "Todo mês comigo, e ficam gravadas"),
        ("Revisão das suas entregas", "Eu olho sua oferta, seu script e seu plano"),
        ("Check-in semanal", "Seus números com gráfico, semana a semana"),
        ("Grupo da turma", "Troca com quem está no mesmo caminho")]),
    dict(k="steps", lab="Depois da avaliação", h="Seus [[primeiros]] passos",
         items=[("01", "Confirma sua vaga"), ("02", "Recebe acesso à plataforma e ao grupo"),
                ("03", "Preenche o diagnóstico com os números do seu negócio"),
                ("04", "Recebe o diagnóstico e o plano de 90 dias"), ("05", "Executa com check-in semanal e call mensal")],
         b="E você entra com **garantia incondicional de 7 dias.**"),
    dict(k="cta", lab="Avaliação gratuita", h="Vamos olhar o seu [[cenário]]?",
         b="Me manda **MENTORIA** no direct que eu te chamo pra uma avaliação gratuita do seu negócio."),
  ]),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:Inter,sans-serif;color:#F6EEE6;display:flex;flex-wrap:wrap;gap:0;width:%(W)dpx}
.st{position:relative;width:1080px;height:1920px;overflow:hidden;
 background:radial-gradient(80%% 45%% at 85%% 104%%,rgba(255,138,42,.42),transparent 65%%),radial-gradient(60%% 35%% at 0%% 100%%,rgba(255,120,30,.18),transparent 60%%),linear-gradient(180deg,#0d0a08,#140d08)}
.st::before{content:"";position:absolute;inset:0;z-index:0;opacity:.07;mix-blend-mode:overlay;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%%' height='100%%' filter='url(%%23n)'/></svg>")}
.st>*{position:absolute;z-index:1}
.photo{inset:0 0 auto 0;height:1150px;background-size:cover;background-position:center 30%%;filter:sepia(.25) saturate(1.1)}
.photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%%,rgba(0,0,0,.35) 40%%,rgba(13,10,8,.92) 75%%,#0d0a08 92%%)}
.chrome{top:150px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center;font-family:"Space Mono",monospace;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:rgba(246,238,230,.55)}
.chrome .brand{display:flex;align-items:center;gap:16px}
.chrome .brand b{font-family:Anton,sans-serif;font-weight:400;font-size:24px;letter-spacing:.02em;width:48px;height:48px;border-radius:50%%;display:grid;place-items:center;background:linear-gradient(135deg,#FFC15A,#FF7A1A);color:#120c07;box-shadow:0 0 24px rgba(255,138,42,.6)}
.body{left:90px;right:90px;top:330px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:40px}
.has-photo .body{top:860px;justify-content:flex-start}
.has-photo .cta{font-size:80px;padding:30px}
.lab{display:flex;align-items:center;gap:16px;font-family:"Space Mono",monospace;font-size:28px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#FFB050}
.lab::before{content:"";width:40px;height:3px;background:currentColor;border-radius:3px}
.H{font-family:Anton,sans-serif;font-weight:400;text-transform:uppercase;font-size:150px;line-height:1.06;letter-spacing:.005em;color:#F6EEE6}
.r{background:linear-gradient(90deg,#FF7A1A,#FFC15A);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(255,138,42,.35))}
.B{font-size:54px;line-height:1.32;font-weight:500;color:rgba(246,238,230,.86)} .B b{font-weight:800;color:#fff}
.glass{background:linear-gradient(180deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border:1.5px solid rgba(255,170,90,.28);border-radius:28px;
 box-shadow:0 1px 0 rgba(255,255,255,.12) inset,0 18px 50px rgba(0,0,0,.45),0 0 40px rgba(255,138,42,.10)}
.items{display:flex;flex-direction:column;gap:20px}
.it{display:flex;gap:26px;align-items:center;padding:24px 30px;font-size:44px;line-height:1.2;font-weight:700;letter-spacing:-.01em}
.it i{font-style:normal;flex:0 0 52px;height:52px;border-radius:50%%;display:grid;place-items:center;font-family:Anton,sans-serif;font-size:26px;color:#120c07;background:linear-gradient(135deg,#FFC15A,#FF7A1A);box-shadow:0 0 22px rgba(255,138,42,.55)}
.no .it i{background:rgba(246,238,230,.14);color:#F6EEE6;box-shadow:none}
.no .it{color:rgba(246,238,230,.75)}
.sp{display:flex;flex-direction:column;gap:8px;padding:26px 32px}
.sp .t{font-family:"Space Mono",monospace;font-size:28px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#FFB050}
.sp .d{font-size:44px;line-height:1.22;font-weight:700}
.qa{padding:40px 44px;display:flex;flex-direction:column;gap:18px}
.qa .q{font-family:Anton,sans-serif;text-transform:uppercase;font-size:68px;line-height:1.08}
.qa .a{font-size:46px;line-height:1.3;font-weight:500;color:rgba(246,238,230,.86)} .qa .a b{color:#fff;font-weight:800}
.vl{display:flex;flex-direction:column;gap:6px;padding:26px 34px}
.vl .t{font-size:46px;line-height:1.15;font-weight:800;color:#fff;letter-spacing:-.01em}
.vl .d{font-size:36px;line-height:1.3;font-weight:500;color:rgba(246,238,230,.72)}
.abr{display:flex;flex-direction:column;gap:6px;padding:22px 32px}
.abr .x{font-size:34px;font-weight:600;color:rgba(246,238,230,.5);text-decoration:line-through;text-decoration-thickness:2px}
.abr .ok{font-size:42px;font-weight:800;color:#fff;line-height:1.2} .abr .ok::before{content:"→ ";color:#FFB050}
.B.sm{font-size:44px}
.cta{padding:44px;text-align:center;font-family:Anton,sans-serif;font-size:96px;text-transform:uppercase;background:linear-gradient(180deg,rgba(255,150,60,.25),rgba(255,120,30,.08));border-color:rgba(255,180,100,.6)}
.foot{bottom:230px;left:90px;right:90px;display:flex;gap:10px}
.foot i{flex:1;height:5px;border-radius:5px;background:rgba(246,238,230,.15)} .foot i.on{background:linear-gradient(90deg,#FF7A1A,#FFC15A);box-shadow:0 0 10px rgba(255,138,42,.7)}
.waves{left:0;right:0;bottom:0;height:600px;pointer-events:none;z-index:0}
/* capa de destaque: o Instagram mostra só o círculo central */
.cover{display:grid;place-items:center}
.cover .ring{position:static;width:760px;height:760px;border-radius:50%%;display:grid;place-items:center;
 background:radial-gradient(circle at 50%% 40%%,rgba(255,150,60,.22),rgba(255,120,30,.04) 70%%);border:3px solid rgba(255,176,80,.55);box-shadow:0 0 120px rgba(255,138,42,.35),inset 0 0 80px rgba(255,138,42,.18)}
.cover svg.ic{width:380px;height:380px;fill:none;stroke:#FFB050;stroke-width:5.5;stroke-linecap:round;stroke-linejoin:round;color:#FFB050;filter:drop-shadow(0 0 22px rgba(255,138,42,.7))}
.cover .nm{position:absolute;bottom:420px;left:0;right:0;text-align:center;font-family:"Space Mono",monospace;font-size:34px;letter-spacing:.2em;color:rgba(246,238,230,.5)}
"""

WAVES = ('<svg class="waves" viewBox="0 0 1080 600" preserveAspectRatio="none"><defs><filter id="gl"><feGaussianBlur stdDeviation="4"/></filter>'
         '<linearGradient id="wg" x1="0" x2="1"><stop offset="0" stop-color="#FF7A1A" stop-opacity="0"/><stop offset=".5" stop-color="#FFB050"/><stop offset="1" stop-color="#FF7A1A" stop-opacity=".2"/></linearGradient></defs>'
         '<g fill="none" stroke="url(#wg)"><path d="M-20 500 C 260 380, 520 600, 1100 340" stroke-width="3" filter="url(#gl)"/><path d="M-20 500 C 260 380, 520 600, 1100 340" stroke-width="1.5"/>'
         '<path d="M-20 545 C 300 450, 600 620, 1100 410" stroke-width="1" opacity=".6"/></g></svg>')

FIT = """<script>
document.fonts.ready.then(()=>{
 document.querySelectorAll('.H,.qa .q,.cta').forEach(t=>{let g=80;while(t.scrollWidth>t.clientWidth+1&&g--)t.style.fontSize=(parseFloat(getComputedStyle(t).fontSize)*0.96)+'px'});
 document.querySelectorAll('.body').forEach(b=>{let g=80;while(b.scrollHeight>b.clientHeight+1&&g--)b.querySelectorAll('.H,.B,.it,.sp .d,.qa .q,.qa .a').forEach(t=>t.style.fontSize=(parseFloat(getComputedStyle(t).fontSize)*0.96)+'px')});
 document.body.dataset.ready='1';
});</script>"""


def md(s):
    s = html.escape(s, quote=False).replace("&lt;br&gt;", "<br>")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="r">\1</span>', s)


def screen(s, i, n):
    ph = s.get("photo")
    cls = "st has-photo" if ph else "st"
    out = [f'<section class="{cls}">', WAVES]
    if ph:
        out.append(f'<div class="photo" style="background-image:url(../fotos/{ph})"></div>')
    out.append('<div class="chrome"><span class="brand"><b>FM</b>Fabricio Moura · Mentoria</span>'
               f'<span>{i:02d} / {n:02d}</span></div>')
    k = s["k"]
    body = [f'<div class="lab">{md(s["lab"])}</div>']
    if s.get("h"):
        body.append(f'<div class="H">{md(s["h"])}</div>')
    if k in ("hero", "cta") and s.get("b"):
        body.append(f'<div class="B">{md(s["b"])}</div>')
    if k == "val":
        body.append('<div class="items">' + "".join(
            f'<div class="vl glass"><span class="t">{md(t)}</span><span class="d">{md(d)}</span></div>'
            for t, d in s["items"]) + "</div>")
    if k == "ab":
        body.append('<div class="items">' + "".join(
            f'<div class="abr glass"><span class="x">{md(x)}</span><span class="ok">{md(o)}</span></div>'
            for x, o in s["items"]) + "</div>")
    if k == "list":
        sym = "✕" if s.get("no") else "✓" if s.get("ok") else None
        its = "".join(f'<div class="it glass"><i>{sym or j}</i><span>{md(t)}</span></div>'
                      for j, t in enumerate(s["items"], 1))
        body.append(f'<div class="items{" no" if s.get("no") else ""}">{its}</div>')
    if k == "steps":
        body.append('<div class="items">' + "".join(
            f'<div class="sp glass"><span class="t">{md(t)}</span><span class="d">{md(d)}</span></div>'
            for t, d in s["items"]) + "</div>")
    if k == "qa":
        body.append('<div class="items">' + "".join(
            f'<div class="qa glass"><span class="q">{md(q)}</span><span class="a">{md(a)}</span></div>'
            for q, a in s["items"]) + "</div>")
    if k in ("list", "steps") and s.get("b"):
        body.append(f'<div class="B sm">{md(s["b"])}</div>')
    if k == "cta":
        body.append('<div class="cta glass"><span class="r">MENTORIA</span></div>')
    out.append(f'<div class="body">{"".join(body)}</div>')
    out.append('<div class="foot">' + "".join(f'<i class="{"on" if j <= i else ""}"></i>' for j in range(1, n + 1)) + "</div>")
    out.append("</section>")
    return "".join(out)


def cover(name, icon):
    return (f'<section class="st cover">{WAVES}<div class="ring"><svg class="ic" viewBox="0 0 100 100">{ICON[icon]}</svg></div>'
            f'<div class="nm">{html.escape(name)}</div></section>')


def main():
    os.makedirs(OUT, exist_ok=True)
    secs, names = [], []
    for hi, (name, icon, screens) in enumerate(D, 1):
        secs.append(cover(name, icon)); names.append(f"{hi}-{icon}-capa")
        for i, s in enumerate(screens, 1):
            secs.append(screen(s, i, len(screens))); names.append(f"{hi}-{icon}-{i:02d}")
    W = 1080 * len(secs)
    page = ('<!doctype html><html><head><meta charset="utf-8">'
            '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
            f'<style>{CSS % {"W": W}}</style></head><body>{"".join(secs)}{FIT}</body></html>')
    open(os.path.join(OUT, "index.html"), "w").write(page)
    open(os.path.join(OUT, "names.txt"), "w").write("\n".join(names))
    print(len(secs), "telas")


if __name__ == "__main__":
    main()

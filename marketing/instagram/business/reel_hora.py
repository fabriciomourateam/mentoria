# Reels animado (1080x1920) a partir do protótipo "Sua hora" (proto_hora.py).
# Câmera passa slide a slide; linha se desenha; elementos entram em sequência; cronômetro conta; rabiscos se desenham.
# Uso: python3 reel_hora.py && node render-reel.cjs c04-hora-real-proto  -> reel.mp4 (sem áudio: música entra no app)
import os, json
import importlib
P = importlib.import_module(os.environ.get('REEL_MOD', 'proto_hora'))

DUR = [3.2, 3.6, 3.6, 3.6, 3.8, 3.6, 3.6, 4.4]   # segundos por slide (o último segura o CTA)
BAND = 285                                          # faixa acima/abaixo do slide (1350 + 2*285 = 1920)

JS = r"""
const DUR=%s, PAN=0.7, W=1080;
const T=[0]; DUR.forEach(d=>T.push(T[T.length-1]+d)); const TOTAL=T[T.length-1];
const ease=x=>x<=0?0:x>=1?1:1-Math.pow(1-x,3);
const inout=x=>x<=0?0:x>=1?1:(x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2);
const pano=document.getElementById('pano'), secs=[...document.querySelectorAll('#pano > section')];
const COLS=secs.map(s=>s.classList.contains('orange')?[244,106,30]:s.classList.contains('dark')?[23,17,12]:[247,242,235]);
// itens animados por slide
const items=secs.map((s,i)=>{const els=[...s.querySelectorAll(':scope > .a:not(.chrome), :scope > .harrow')];
  els.sort((a,b)=>(parseFloat(a.style.top)||0)-(parseFloat(b.style.top)||0));
  return els.map((el,k)=>({el,k,kids:[...el.querySelectorAll('.opt,.part,.li,.m,.row,.box .H')]}));});
const giants=[...document.querySelectorAll('.giant')];
// a linha: revela da esquerda pra direita
const svg=document.getElementById('line'), NS='http://www.w3.org/2000/svg';
const cp=document.createElementNS(NS,'clipPath'); cp.id='reveal'; const rr=document.createElementNS(NS,'rect');
rr.setAttribute('x',0);rr.setAttribute('y',0);rr.setAttribute('height',1350);rr.setAttribute('width',0);cp.appendChild(rr);svg.querySelector('defs').appendChild(cp);
const g=document.createElementNS(NS,'g'); g.setAttribute('clip-path','url(#reveal)');
[...svg.childNodes].filter(n=>n.nodeName!=='defs').forEach(n=>g.appendChild(n)); svg.appendChild(g);
const drawPaths=[...document.querySelectorAll('.hand path,.harrow path')]; drawPaths.forEach(p=>{p.setAttribute('pathLength',1);p.style.strokeDasharray=1;});
const digits=document.querySelector('.digits');
const bands=[...document.querySelectorAll('.band')], lab=document.getElementById('blab'), bars=[...document.querySelectorAll('#prog i')];
function cur(t){let i=0;while(i<7&&t>=T[i+1])i++;return i;}
window.setT=function(t){
  const i=cur(t), ts=T[i];
  // câmera
  const p=i===0?1:inout((t-ts)/PAN), cam=((i-1)+p)*W*(i===0?0:1)+(i===0?0:0);
  const camX=i===0?0:((i-1)*W+p*W);
  pano.style.transform=`translateX(${-camX}px)`;
  // cor das faixas acompanha o slide
  const a=Math.floor(camX/W), f=camX/W-a, c0=COLS[a], c1=COLS[Math.min(7,a+1)];
  const col=c0.map((v,k)=>Math.round(v+(c1[k]-v)*f)); bands.forEach(b=>b.style.background=`rgb(${col})`);
  const dark=(col[0]*.3+col[1]*.6+col[2]*.1)<160; lab.style.color=dark?'rgba(246,238,230,.75)':'rgba(23,17,12,.55)';
  bars.forEach((b,k)=>{b.style.background=k<=i?(dark?'#FFD27A':'#F2581F'):(dark?'rgba(246,238,230,.25)':'rgba(23,17,12,.15)')});
  // linha: desenha o slide atual durante a entrada dele
  const lx=(i)*W + ease((t-ts-(i===0?0.35:PAN))/1.1)*W; rr.setAttribute('width',Math.max(0,lx));
  // gigante da capa
  giants.forEach(gd=>{const q=ease((t-0.15)/0.7); gd.style.opacity=q; gd.style.transform=`translateY(${(1-q)*60}px) scale(${1.06-0.06*q})`; gd.style.transformOrigin='0 100%%';});
  // itens
  items.forEach((list,si)=>{const base=T[si]+(si===0?0.55:PAN+0.15);
    list.forEach(({el,k,kids})=>{const st=base+k*0.22, q=ease((t-st)/0.55);
      el.style.opacity=si>i?0:q; el.style.translate=`0 ${(1-q)*40}px`;
      kids.forEach((kd,j)=>{const qq=ease((t-st-0.15-j*0.16)/0.45); kd.style.opacity=si>i?0:qq; kd.style.translate=`0 ${(1-qq)*26}px`;});
      el.querySelectorAll?.('.hand path').forEach(pth=>{pth.style.strokeDashoffset=1-ease((t-st-0.45)/0.6);});
      if(el.matches('.harrow')) el.querySelectorAll('path').forEach(pth=>{pth.style.strokeDashoffset=1-ease((t-st-0.1)/0.5);});
    });});
  // cronômetro conta até 4H00
  if(digits){const q=Math.max(0,Math.min(1,(t-T[3]-PAN-0.1)/1.6)), mins=Math.round(q*240);
    digits.textContent=Math.floor(mins/60)+'H'+String(mins%%60).padStart(2,'0');}
};
window.TOTAL=TOTAL; document.fonts.ready.then(()=>{setT(0);document.body.dataset.ready='1'});
"""

REEL_CSS = """
html,body{margin:0;background:#F7F2EB;overflow:hidden}
#reel{position:relative;width:1080px;height:1920px;overflow:hidden}
.band{position:absolute;left:0;width:1080px;height:%dpx}
#vp{position:absolute;left:0;top:%dpx;width:1080px;height:1350px;overflow:hidden}
#pano{will-change:transform}
#blab{position:absolute;left:0;right:0;top:150px;text-align:center;font-family:"Space Mono",monospace;font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase}
#prog{position:absolute;left:80px;right:80px;top:%dpx;display:flex;gap:10px}
#prog i{flex:1;height:6px;border-radius:6px}
""" % (BAND, BAND, BAND + 1350 + 60)


def build():
    out = P.OUT
    os.makedirs(out, exist_ok=True)
    sl = P.slides()
    # Variante de gancho (reels de teste): VARIANT=arquivo.json com {"name": "reel-teste", "pairs": [[velho, novo], ...]}
    # troca textos só na capa (slide 1) e no texto gigante, sem mexer no resto.
    var = json.load(open(os.environ["VARIANT"])) if os.environ.get("VARIANT") else None
    secs = "".join(f'<section class="s {cls}" style="left:{i * P.W}px">{h}</section>' for i, (cls, h) in enumerate(sl))
    giant = getattr(P, "GIANT", '<div class="giant">SUA <span class="r">HORA</span></div>')
    if var:
        c, h = sl[0]
        for a, b in var["pairs"]:
            if a in h: h = h.replace(a, b)
            elif a in giant: giant = giant.replace(a, b)
            else: raise SystemExit(f"variante: texto não encontrado: {a}")
        sl[0] = (c, h)
        secs = "".join(f'<section class="s {cls}" style="left:{i * P.W}px">{h}</section>' for i, (cls, h) in enumerate(sl))
    doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
           '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
           f'<style>{P.CSS}{REEL_CSS}</style></head><body><div id="reel">'
           f'<div class="band" style="top:0"></div><div class="band" style="top:{BAND + 1350}px"></div>'
           f'<div id="blab">{getattr(P, "SERIE", "A conta que ninguém faz #1")}</div>'
           f'<div id="vp"><div id="pano">{secs}{P.line_svg()}{giant}</div></div>'
           '<div id="prog">' + "<i></i>" * 8 + '</div>'
           f'</div><script>{JS % (DUR,)}</script></body></html>')
    name = (var or {}).get("name", "reel")
    open(os.path.join(out, name + ".html"), "w").write(doc)
    print("ok", os.path.join(out, "reel.html"), "dur", sum(DUR))


if __name__ == "__main__":
    build()

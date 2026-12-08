# Booking Page Christmas reel (1080x1920). Usage: python3 gen_xmas.py en|es
import os,sys
LANG=sys.argv[1]
ROOT=f'/home/user/miel.ai/videos/xmas-{LANG}'
D=ROOT+'/compositions/frames'
FONT='assets/fonts/captured-UcC73FwrK3iLTeHuS_nVMrMxCp50SjIa1ZL7W0Q5nw.woff2'
G1,G2='#0CB484','#1E8466'   # reference greens
GOLD='#C9A45C'
def STAR(sz): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" style="display:inline-block;vertical-align:middle"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0Z" fill="{GOLD}"/></svg>'
BOW='<svg width="150" height="110" viewBox="0 0 150 110"><ellipse cx="42" cy="45" rx="40" ry="26" transform="rotate(-18 42 45)" fill="none" stroke="#C9A45C" stroke-width="14"/><ellipse cx="108" cy="45" rx="40" ry="26" transform="rotate(18 108 45)" fill="none" stroke="#C9A45C" stroke-width="14"/><path d="M66 58 L44 106 M84 58 L106 106" stroke="#C9A45C" stroke-width="14" stroke-linecap="round"/><circle cx="75" cy="52" r="16" fill="#B08A43"/></svg>'
T={
'en':dict(h1a='High season.',h1b='Fully booked.',h2a='Dec 24 → 31.',h2b='Booked direct.',h3a='No platform',h3b='in between.',
  by='by WD Studio',f=['Your photos.','Your rates.','Two languages.','Paid to your Stripe.'],fg=['photos.','rates.','languages.','your Stripe.'],
  m1='Do the',m1g='maths.',rate='YOUR NIGHTLY RATE',nights='NIGHTS A MONTH',nn=' nights',comm='PLATFORM COMMISSION',out='GOES ON COMMISSION EACH YEAR',
  m2a='Platforms take',m2b='≈ $3,695 a year.',foot='* With a $154 rate, 10 nights a month and 20% commission.',
  g1='New year.',g1g='New rule.',g2='3 months free.',g3='Annual plan · first properties',mo=['J','F','M','A','M','J','J','A','S','O','N','D'],
  c1='Direct bookings,',c1g='solved.',hol='Happy holidays'),
'es':dict(h1a='Temporada alta.',h1b='Casa llena.',h2a='24 → 31 dic.',h2b='Reserva directa.',h3a='Sin plataforma',h3b='de por medio.',
  by='por WD Studio',f=['Tus fotos.','Tus tarifas.','Dos idiomas.','Directo a tu Stripe.'],fg=['fotos.','tarifas.','idiomas.','tu Stripe.'],
  m1='Haz las',m1g='cuentas.',rate='TU TARIFA POR NOCHE',nights='NOCHES AL MES',nn=' noches',comm='COMISIÓN DE LA PLATAFORMA',out='SE VA EN COMISIÓN CADA AÑO',
  m2a='Las plataformas se llevan',m2b='≈ $3,695 al año.',foot='* Con tarifa de $154, 10 noches al mes y 20% de comisión.',
  g1='Año nuevo.',g1g='Regla nueva.',g2='3 meses gratis.',g3='Plan anual · primeras propiedades',mo=['E','F','M','A','M','J','J','A','S','O','N','D'],
  c1='Reservas directas,',c1g='resueltas.',hol='Felices fiestas'),
}[LANG]
def g(txt): return f'<span class="gr">{txt}</span>'
def two(a,b): # headline with the trailing words in green
    return a.replace(b,g(b)) if b in a else a
def snow(p,dur,n=26,seed=7):
    s=seed;out=[];js=''
    for i in range(n):
        s=(s*1103515245+12345)&0x7fffffff;x=s%1080
        s=(s*1103515245+12345)&0x7fffffff;y0=-(s%1920)
        s=(s*1103515245+12345)&0x7fffffff;r=4+s%9
        s=(s*1103515245+12345)&0x7fffffff;col=[G1,'#7ED2C6',GOLD][s%3]
        s=(s*1103515245+12345)&0x7fffffff;sp=380+s%520
        op=0.35 if r<8 else 0.55
        out.append(f'<i id="{p}-sn{i}" class="sn" style="left:{x}px;top:{y0}px;width:{r}px;height:{r}px;background:{col};opacity:{op}"></i>')
        js+=f'tl.fromTo("#{p}-sn{i}",{{y:0,x:0}},{{y:{int(sp*dur)+1920},x:{(i%5-2)*18},duration:{dur},ease:"none"}},0);\n'
    return ''.join(out),js
def frame(fid,dur,css,html,js,bg='#FFFFFF',flakes=True):
    p='f'+fid.replace('-','')
    sh,sj=snow(p,dur,seed=len(fid)*31) if flakes else ('','')
    return f'''<template>
<div id="root" data-composition-id="{fid}" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<style>
@font-face{{font-family:'Inter';font-style:normal;font-weight:100 900;src:url("{FONT}") format('woff2');}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter',sans-serif;color:#141412}}
.{p}-bg{{position:absolute;inset:0;background:{bg}}}
.{p}-glow{{position:absolute;right:-260px;top:-260px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(126,210,198,.35),rgba(126,210,198,0) 70%)}}
#root .sn{{position:absolute;border-radius:50%;display:block}}
#root .gr{{background:linear-gradient(90deg,{G1},{G2});-webkit-background-clip:text;background-clip:text;color:transparent}}
#root .hd{{position:absolute;left:60px;right:60px;top:200px;text-align:center;font-size:84px;font-weight:600;letter-spacing:-2.5px;line-height:1.1}}
#root .phone{{position:absolute;left:230px;top:560px;width:620px;height:1344px;border-radius:84px;background:#111;padding:18px;box-shadow:0 60px 140px rgba(20,40,35,.22)}}
#root .phone .scr{{position:relative;width:100%;height:100%;border-radius:68px;overflow:hidden;background:#fff}}
#root .phone img{{position:absolute;left:0;top:0;width:100%;height:auto}}
{css}
</style>
<div id="{p}-ground" class="clip {p}-bg" data-start="0" data-duration="{dur}" data-track-index="0"><div class="{p}-glow"></div>{sh}</div>
<div id="{p}-content" class="clip" data-start="0" data-duration="{dur}" data-track-index="1" style="position:absolute;inset:0">
{html}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
(function(){{
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{sj}{js}
window.__timelines["{fid}"]=tl;
}})();
</script>
</div>
</template>
'''
def pop(sel,t,d=0.55,y=30): return f'tl.fromTo("{sel}",{{opacity:0,y:{y},scale:0.96}},{{opacity:1,y:0,scale:1,duration:{d},ease:"power3.out"}},{t});\n'
def phone(pid,src): return f'<div class="phone" id="{pid}"><div class="scr"><img src="assets/screens/{src}.png"></div></div>'
F={}
F['01-high']=(2.8,'',f'<div class="hd" id="a-h"><div id="a-1">{T["h1a"]}</div><div id="a-2">{g(T["h1b"])}</div></div>{phone("a-ph","s2-cal")}',
  pop('#a-1',0.05)+pop('#a-2',0.45)+'tl.fromTo("#a-ph",{y:520,rotation:-4},{y:0,rotation:0,duration:0.9,ease:"power3.out"},0.15);\ntl.fromTo("#a-ph",{scale:1},{scale:1.03,duration:1.7,ease:"none",immediateRender:false},1.05);\n')
F['02-dates']=(2.6,'#b-hl{position:absolute;left:18px;top:18px;width:584px;height:120px;border-radius:24px;border:4px solid '+G1+';opacity:0}',
  f'<div class="hd"><div id="b-1">{T["h2a"]}</div><div id="b-2">{g(T["h2b"])}</div></div>{phone("b-ph","s4-range")}',
  pop('#b-1',0.0,0.4)+pop('#b-2',0.3,0.45)+'tl.fromTo("#b-ph",{scale:1.03},{scale:1.12,y:-60,duration:2.6,ease:"power1.inOut",transformOrigin:"50% 30%"},0);\n')
F['03-total']=(2.6,'',f'<div class="hd"><div id="c-1">{T["h3a"]}</div><div id="c-2">{g(T["h3b"])}</div></div>{phone("c-ph","s5-total")}',
  pop('#c-1',0.0,0.4)+pop('#c-2',0.3,0.45)+'tl.fromTo("#c-ph",{y:80,scale:1},{y:0,scale:1.06,duration:2.6,ease:"power2.out"},0);\n')
F['04-brand']=(2.4,'''
#d-c1{position:absolute;left:90px;top:1060px;width:900px;height:900px;border-radius:50%;background:#7ED2C6}
#d-c2{position:absolute;left:190px;top:1160px;width:700px;height:700px;border-radius:50%;background:linear-gradient(160deg,#3CC0A2,#1E8466)}
#d-t{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:132px;font-weight:600;letter-spacing:-4px}
#d-by{position:absolute;left:0;right:0;top:810px;text-align:center;font-size:34px;color:#4F4C47;font-weight:500}
.d-sp{position:absolute;color:'''+GOLD+''';font-size:54px}
''',f'<div id="d-c1"></div><div id="d-c2"></div><div id="d-t">Booking {g("Page")}</div><div id="d-by">{T["by"]}</div><div class="d-sp" id="d-s1" style="left:860px;top:600px">{STAR(60)}</div><div class="d-sp" id="d-s2" style="left:170px;top:780px">{STAR(38)}</div>',
  'tl.fromTo("#d-c1",{scale:0,transformOrigin:"50% 50%"},{scale:1,duration:0.7,ease:"back.out(1.4)"},0);tl.fromTo("#d-c2",{scale:0,transformOrigin:"50% 50%"},{scale:1,duration:0.7,ease:"back.out(1.4)"},0.12);\n'
  +pop('#d-t',0.25,0.55,40)+pop('#d-by',0.6,0.5,12)+'tl.fromTo("#d-s1",{scale:0,rotation:-90},{scale:1,rotation:0,duration:0.6,ease:"back.out(2)"},0.8);tl.fromTo("#d-s2",{scale:0,rotation:90},{scale:1,rotation:0,duration:0.6,ease:"back.out(2)"},1.0);\n')
fh=''.join(f'<div class="hd e-h" id="e-h{i}">{two(t,T["fg"][i])}</div>' for i,t in enumerate(T['f']))
F['05-features']=(4.0,'#root .e-h{opacity:0}',fh+f'<div class="phone" id="e-ph"><div class="scr"><img id="e-i1" src="assets/screens/s1-hero.png"><img id="e-i2" src="assets/screens/s2-cal.png"><img id="e-i3" src="assets/screens/s1-alt.png"><img id="e-i4" src="assets/screens/s6-details.png"></div></div>',
  ''.join(f'tl.fromTo("#e-h{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{i*1.0:.2f});'+(f'tl.to("#e-h{i}",{{opacity:0,y:-18,duration:0.2,ease:"power2.in"}},{i*1.0+0.8:.2f});' if i<3 else '')+'\n' for i in range(4))
  +''.join(f'tl.fromTo("#e-i{i+1}",{{opacity:0}},{{opacity:1,duration:0.15}},{i*1.0:.2f});\n' for i in range(1,4))
  +'tl.fromTo("#e-ph",{y:40},{y:0,duration:0.6,ease:"power3.out"},0);tl.fromTo("#e-i3",{scale:1},{scale:1.25,duration:1,ease:"power1.out",transformOrigin:"20% 30%",immediateRender:false},2.0);\n')
F['06-maths']=(5.6,'''
#f-card{position:absolute;left:110px;right:110px;top:520px;background:#fff;border-radius:40px;box-shadow:0 40px 120px rgba(20,40,35,.13);padding:56px 56px 50px}
.f-r{margin-bottom:44px}.f-top{display:flex;justify-content:space-between;font-size:22px;letter-spacing:4px;color:#75736E;font-weight:500}
.f-v{font-size:34px;letter-spacing:0;color:#141412;font-weight:600}
.f-tr{position:relative;height:6px;border-radius:3px;background:#E9EEEC;margin-top:24px}
.f-fi{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:3px;background:#141412;transform-origin:left center}
.f-k{position:absolute;top:-14px;left:-17px;width:34px;height:34px;border-radius:50%;background:#141412}
.f-ch{display:flex;gap:14px;margin-top:22px}.f-c{position:relative;flex:1;text-align:center;padding:16px 0;border-radius:14px;border:2px solid #E4E1DB;font-size:28px;font-weight:500;color:#4F4C47}
#f-sel{position:absolute;inset:-2px;border-radius:14px;background:#141412}#f-c20 span{position:relative}
#f-o{font-size:22px;letter-spacing:4px;color:#75736E;font-weight:500;margin-top:10px}
#f-tot{font-size:120px;font-weight:300;letter-spacing:-4px;margin-top:10px;color:#141412}
#f-foot{position:absolute;left:110px;right:110px;top:1560px;text-align:center;font-size:24px;color:#75736E}
#f-h2{opacity:0;font-size:70px}
''',f'''<div class="hd" id="f-h1"><div>{T["m1"]} {g(T["m1g"])}</div></div><div class="hd" id="f-h2"><div>{T["m2a"]}</div><div>{g(T["m2b"])}</div></div>
<div id="f-card">
<div class="f-r"><div class="f-top"><span>{T["rate"]}</span><span class="f-v" id="f-rate">$0</span></div><div class="f-tr"><div class="f-fi" id="f-f1"></div><div class="f-k" id="f-k1"></div></div></div>
<div class="f-r"><div class="f-top"><span>{T["nights"]}</span><span class="f-v" id="f-n">0{T["nn"]}</span></div><div class="f-tr"><div class="f-fi" id="f-f2"></div><div class="f-k" id="f-k2"></div></div></div>
<div class="f-r"><div class="f-top"><span>{T["comm"]}</span></div><div class="f-ch"><div class="f-c">15%</div><div class="f-c">18%</div><div class="f-c" id="f-c20"><div id="f-sel"></div><span id="f-t20">20%</span></div></div></div>
<div id="f-o">{T["out"]}</div><div id="f-tot">≈ $0</div></div>
<div id="f-foot">{T["foot"]}</div>''',
  pop('#f-h1',0,0.45)+'tl.fromTo("#f-card",{opacity:0,y:60},{opacity:1,y:0,duration:0.6,ease:"power3.out"},0.15);\n'
  'tl.fromTo("#f-f1",{scaleX:0},{scaleX:0.3,duration:0.8,ease:"power2.inOut"},0.6);tl.fromTo("#f-k1",{x:0},{x:0.3*748,duration:0.8,ease:"power2.inOut"},0.6);\n'
  'const r1={v:0};tl.fromTo(r1,{v:0},{v:154,duration:0.8,ease:"power2.inOut",onUpdate:()=>{document.querySelector("#f-rate").textContent="$"+Math.round(r1.v)}},0.6);\n'
  'tl.fromTo("#f-f2",{scaleX:0},{scaleX:0.33,duration:0.7,ease:"power2.inOut",immediateRender:false},1.4);tl.fromTo("#f-k2",{x:0},{x:0.33*748,duration:0.7,ease:"power2.inOut",immediateRender:false},1.4);\n'
  f'const r2={{v:0}};tl.fromTo(r2,{{v:0}},{{v:10,duration:0.7,ease:"power2.inOut",onUpdate:()=>{{document.querySelector("#f-n").textContent=Math.round(r2.v)+"{T["nn"]}"}}}},1.4);\n'
  'tl.fromTo("#f-sel",{opacity:0,scale:0.9},{opacity:1,scale:1,duration:0.3,ease:"power2.out"},2.2);tl.fromTo("#f-t20",{color:"#4F4C47"},{color:"#FFFFFF",duration:0.25},2.2);\n'
  'const r3={v:0};tl.fromTo(r3,{v:0},{v:3695,duration:1.4,ease:"power2.out",onUpdate:()=>{document.querySelector("#f-tot").textContent="≈ $"+Math.round(r3.v).toLocaleString("en-US")}},2.5);\n'
  'tl.fromTo("#f-tot",{color:"#141412"},{color:"'+G2+'",duration:0.4},3.9);\n'
  'tl.to("#f-h1",{opacity:0,y:-18,duration:0.2},3.85);tl.fromTo("#f-h2",{opacity:0,y:24},{opacity:1,y:0,duration:0.4,ease:"power3.out"},4.0);tl.fromTo("#f-foot",{opacity:0},{opacity:1,duration:0.5},4.3);\n')
mo=''.join(f'<div class="g-m" id="g-m{i}"><div class="g-f" id="g-f{i}"></div><span id="g-s{i}">{m}</span></div>' for i,m in enumerate(T['mo']))
F['07-gift']=(4.4,'''
#g-grid{position:absolute;left:110px;right:110px;top:640px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.g-m{position:relative;height:150px;border-radius:26px;background:#F2F4F3;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:600;color:#75736E;overflow:hidden}
.g-f{position:absolute;inset:0;background:linear-gradient(160deg,#3CC0A2,#1E8466);opacity:0}.g-m span{position:relative}
#g-rib1{position:absolute;left:110px;width:526px;top:648px;height:14px;background:'''+GOLD+''';transform-origin:left center}
#g-bow{position:absolute;left:298px;top:578px;line-height:0}
#g-y{position:absolute;left:0;right:0;top:560px;text-align:center;font-size:30px;letter-spacing:10px;color:#75736E;font-weight:600}
#g-o{position:absolute;left:60px;right:60px;top:1210px;text-align:center;font-size:110px;font-weight:600;letter-spacing:-3.5px}
#g-n{position:absolute;left:60px;right:60px;top:1360px;text-align:center;font-size:30px;color:#4F4C47}
''',f'<div class="hd" id="g-h"><div>{T["g1"]} {g(T["g1g"])}</div></div><div id="g-y">2027</div><div id="g-grid">{mo}</div><div id="g-rib1"></div><div id="g-bow">{BOW}</div><div id="g-o">{g(T["g2"])}</div><div id="g-n">{T["g3"]}</div>',
  pop('#g-h',0,0.45)+'tl.fromTo("#g-y",{opacity:0},{opacity:1,duration:0.3},0.2);\n'+''.join(f'tl.fromTo("#g-m{i}",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(1.6)"}},{0.25+i*0.035:.3f});\n' for i in range(12))
  +'tl.fromTo("#g-rib1",{scaleX:0},{scaleX:1,duration:0.5,ease:"power2.out"},0.9);tl.fromTo("#g-bow",{scale:0,rotation:-30},{scale:1,rotation:0,duration:0.5,ease:"back.out(2)"},1.2);\n'
  'tl.to("#g-bow",{scale:0,rotation:40,opacity:0,duration:0.35,ease:"power2.in"},2.0);tl.to("#g-rib1",{scaleX:0,transformOrigin:"right center",duration:0.35,ease:"power2.in"},2.05);\n'
  +''.join(f'tl.fromTo("#g-f{i}",{{opacity:0}},{{opacity:1,duration:0.25}},{2.3+k*0.15:.2f});tl.fromTo("#g-s{i}",{{color:"#75736E"}},{{color:"#FFFFFF",duration:0.25}},{2.3+k*0.15:.2f});\n' for k,i in enumerate([0,1,2]))
  +pop('#g-o',2.6,0.5,40)+'tl.fromTo("#g-n",{opacity:0},{opacity:1,duration:0.4},3.1);\n')
F['08-cta']=(3.0,'''
#h-t{position:absolute;left:0;right:0;top:700px;text-align:center;font-size:132px;font-weight:600;letter-spacing:-4px}
#h-s{position:absolute;left:0;right:0;top:870px;text-align:center;font-size:40px;color:#4F4C47}
#h-p{position:absolute;left:310px;width:460px;top:970px;height:92px;border-radius:46px;background:linear-gradient(90deg,#1E8466,#0CB484);color:#fff;font-size:36px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(12,180,132,.3)}
#h-hol{position:absolute;left:0;right:0;top:1170px;text-align:center;font-size:32px;color:'''+GOLD+''';letter-spacing:6px;font-weight:600;text-transform:uppercase}
''',f'<div id="h-t">Booking {g("Page")}</div><div id="h-s">{T["c1"]} {g(T["c1g"])}</div><div id="h-p">wdstudio.agency ↗</div><div id="h-hol">{STAR(30)}&nbsp;&nbsp;{T["hol"]}&nbsp;&nbsp;{STAR(30)}</div>',
  pop('#h-t',0,0.5,30)+pop('#h-s',0.35,0.45,14)+'tl.fromTo("#h-p",{opacity:0,scale:0.7},{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"},0.7);\n'+pop('#h-hol',1.3,0.6,10))
F['09-logo']=(3.0,'#i-end{position:absolute;left:-180px;top:555px;width:1440px;height:810px}',
  '<video id="i-video" data-frame-video="approved" src="assets/logo-anim.mp4" muted playsinline data-start="0" data-duration="1.23" data-track-index="3" data-frame-video-x="-180" data-frame-video-y="555" data-frame-video-width="1440" data-frame-video-height="810" data-frame-video-fit="cover"></video>\n<img id="i-end" class="clip" src="assets/logo-end.png" data-start="1.2" data-duration="1.8" data-track-index="2" alt="WD Studio">',
  'tl.set("#i-end",{opacity:1},0);\n')
for fid,(dur,css,html,js) in F.items():
    open(os.path.join(D,fid+'.html'),'w').write(frame(fid,dur,css,html,js,flakes=fid not in('09-logo',)))
tr={'04-brand':'crossfade 0.25s','09-logo':'crossfade 0.4s'}
sb=['---','format: 1080x1920','duration: 30.4s','message: "Christmas high season: your own booking page, zero commission, 3 months free"','audience: Villa owners and hospitality businesses','mode: collaborative','music: none','---','']
for i,(fid,(dur,*_)) in enumerate(F.items(),1):
    sb+=[f'## Frame {i} — {fid}','',f'- duration: {dur}s',f'- transition_in: {tr.get(fid,"cut")}','- status: animated',f'- src: compositions/frames/{fid}.html','- asset_candidates:','']
open(ROOT+'/STORYBOARD.md','w').write('\n'.join(sb))
print('ok',LANG,round(sum(v[0] for v in F.values()),2))

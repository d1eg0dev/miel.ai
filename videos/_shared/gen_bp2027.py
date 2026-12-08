# Booking Page "2027" reel generator (1080x1920). Usage: python3 gen_bp2027.py en|es
import os,sys
LANG=sys.argv[1]
ROOT=f'/home/user/miel.ai/videos/bp2027-{LANG}'
D=ROOT+'/compositions/frames'
FONT='assets/fonts/captured-UcC73FwrK3iLTeHuS_nVMrMxCp50SjIa1ZL7W0Q5nw.woff2'
T={
'en':dict(a1='Every January,',a2='the same resolution.',b1='Keep more of what',b2='your house earns.',
  rate='Your nightly rate',nights='Nights a month',comm='Platform commission',nn='10 nights',
  lost='Goes on commission each year',bp='Booking Page, one year',keep='You keep',
  d1='Your page.',d2='Your guests.',d3='Zero commission.',e1='Live',e2='the same day.',
  f0='2027',f1='Start the year with',f2='3 months free.',f3='Annual plan · first properties',
  mo=['J','F','M','A','M','J','J','A','S','O','N','D'],url='wdstudio.agency',cta='Your booking page'),
'es':dict(a1='Cada enero,',a2='el mismo propósito.',b1='Quedarte con más de',b2='lo que gana tu casa.',
  rate='Tu tarifa por noche',nights='Noches al mes',comm='Comisión de la plataforma',nn='10 noches',
  lost='Se va en comisión cada año',bp='Booking Page, un año',keep='Te quedas con',
  d1='Tu página.',d2='Tus huéspedes.',d3='Cero comisión.',e1='En línea',e2='el mismo día.',
  f0='2027',f1='Empieza el año con',f2='3 meses gratis.',f3='Plan anual · primeras propiedades',
  mo=['E','F','M','A','M','J','J','A','S','O','N','D'],url='wdstudio.agency',cta='Tu página de reservas'),
}[LANG]
def frame(fid,dur,css,html,js,bg='#FBFAF8'):
    p='f'+fid.replace('-','')
    return f'''<template>
<div id="root" data-composition-id="{fid}" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<style>
@font-face{{font-family:'Inter';font-style:normal;font-weight:100 900;src:url("{FONT}") format('woff2');}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter',sans-serif;color:#141412}}
.{p}-bg{{position:absolute;inset:0;background:{bg}}}
.{p}-lab{{font-size:22px;letter-spacing:6px;text-transform:uppercase;color:#8A7040;font-weight:500}}
.{p}-hair{{height:2px;background:#B69455;transform-origin:left center}}
.{p}-l{{font-weight:200}} .{p}-b{{font-weight:600}}
{css}
</style>
<div id="{p}-ground" class="clip {p}-bg" data-start="0" data-duration="{dur}" data-track-index="0"></div>
<div id="{p}-content" class="clip" data-start="0" data-duration="{dur}" data-track-index="1" style="position:absolute;inset:0">
{html}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
(function(){{
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{js}
window.__timelines["{fid}"]=tl;
}})();
</script>
</div>
</template>
'''
def rise(sel,t,d=1.1,y=24): return f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power3.out"}},{t});\n'
def count(var,sel,to,t,d,fmt='"$"+Math.round(c.v).toLocaleString("en-US")'):
    return f'const {var}={{v:0}};tl.fromTo({var},{{v:0}},{{v:{to},duration:{d},ease:"power2.out",onUpdate:()=>{{const c={var};document.querySelector("{sel}").textContent={fmt}}}}},{t});\n'
F={}
F['01-january']=(3,'''
#a-wrap{position:absolute;left:100px;right:100px;top:820px}
.a-t{font-size:88px;letter-spacing:-2.5px;line-height:1.12}
''',f'''<div id="a-wrap"><div id="a-hair" class="f01january-hair" style="width:110px;margin-bottom:44px"></div>
<div class="a-t f01january-l" id="a-1">{T["a1"]}</div><div class="a-t f01january-b" id="a-2">{T["a2"]}</div></div>''',
'tl.fromTo("#a-hair",{scaleX:0},{scaleX:1,duration:0.8,ease:"power2.inOut"},0.05);\n'+rise('#a-1',0.3)+rise('#a-2',1.2))
F['02-keep']=(3,'''
#b-wrap{position:absolute;left:100px;right:100px;top:820px}
.b-t{font-size:88px;letter-spacing:-2.5px;line-height:1.12}
''',f'''<div id="b-wrap"><div class="f02keep-hair" style="width:110px;margin-bottom:44px"></div>
<div class="b-t f02keep-l" id="b-1">{T["b1"]}</div><div class="b-t f02keep-b" id="b-2">{T["b2"]}</div></div>''',
rise('#b-1',0.1)+rise('#b-2',0.9))
# calculator
F['03-calc']=(8,'''
#c-card{position:absolute;left:70px;right:70px;top:400px;background:#fff;border-radius:44px;box-shadow:0 50px 120px rgba(20,20,18,.10);padding:64px 64px 56px}
.c-row{margin-bottom:46px}
.c-top{display:flex;justify-content:space-between;align-items:baseline;font-size:30px;color:#4F4C47;font-weight:400}
.c-val{font-size:44px;color:#141412;font-weight:600;letter-spacing:-1px}
.c-track{position:relative;height:6px;border-radius:3px;background:#ECE9E3;margin-top:26px}
.c-fill{position:absolute;left:0;top:0;bottom:0;border-radius:3px;background:#141412;transform-origin:left center}
.c-knob{position:absolute;top:-15px;left:-18px;width:36px;height:36px;border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.18),0 0 0 1px rgba(0,0,0,.05)}
.c-chips{display:flex;gap:18px;margin-top:24px}
.c-chip{flex:1;text-align:center;padding:20px 0;border-radius:22px;background:#F1EEE8;font-size:32px;font-weight:500;color:#4F4C47}
#c-chip15{position:relative}
#c-sel{position:absolute;inset:0;border-radius:22px;background:#141412}
#c-chip15 span{position:relative}
.c-sep{height:1px;background:#E4E1DB;margin:8px 0 40px}
.c-out{display:flex;justify-content:space-between;align-items:baseline}
.c-ol{font-size:30px;color:#4F4C47;max-width:520px;line-height:1.3}
#c-lost{font-size:68px;font-weight:300;letter-spacing:-3px;color:#141412}
#c-bpv{font-size:44px;font-weight:500;color:#141412}
#c-keepbox{margin-top:36px;padding:38px 40px;border-radius:30px;background:#EDF1EF}
#c-keep{font-size:110px;font-weight:300;letter-spacing:-4px;color:#2D5F56;line-height:1}
#c-usd{font-size:40px;color:#2D5F56;font-weight:400;letter-spacing:1px}
#c-keepl{font-size:28px;letter-spacing:5px;text-transform:uppercase;color:#2D5F56;font-weight:500;margin-bottom:14px}
''',f'''<div id="c-card">
<div class="c-row"><div class="c-top"><span>{T["rate"]}</span><span class="c-val" id="c-rate">$0</span></div><div class="c-track"><div class="c-fill" id="c-f1" style="width:100%"></div><div class="c-knob" id="c-k1"></div></div></div>
<div class="c-row"><div class="c-top"><span>{T["nights"]}</span><span class="c-val" id="c-n">0</span></div><div class="c-track"><div class="c-fill" id="c-f2" style="width:100%"></div><div class="c-knob" id="c-k2"></div></div></div>
<div class="c-row"><div class="c-top"><span>{T["comm"]}</span></div><div class="c-chips"><div class="c-chip" id="c-chip15"><div id="c-sel"></div><span id="c-t15">15%</span></div><div class="c-chip">18%</div><div class="c-chip">20%</div></div></div>
<div class="c-sep"></div>
<div class="c-out" id="c-o1"><div class="c-ol">{T["lost"]}</div><div id="c-lost">$0</div></div>
<div class="c-out" id="c-o2" style="margin-top:24px"><div class="c-ol">{T["bp"]}</div><div id="c-bpv">$795 USD</div></div>
<div id="c-keepbox"><div id="c-keepl">{T["keep"]}</div><div><span id="c-keep">$0</span><span id="c-usd"> USD</span></div></div>
</div>''',
'tl.fromTo("#c-card",{opacity:0,y:40},{opacity:1,y:0,duration:0.9,ease:"power3.out"},0);\n'
'tl.fromTo("#c-f1",{scaleX:0},{scaleX:0.4,duration:1.1,ease:"power2.inOut"},0.6);tl.fromTo("#c-k1",{x:0},{x:3.6*86,duration:1.1,ease:"power2.inOut"},0.6);\n'
+count('r1','#c-rate',200,0.6,1.1)+
'tl.fromTo("#c-f2",{scaleX:0},{scaleX:0.33,duration:1.0,ease:"power2.inOut"},1.6);tl.fromTo("#c-k2",{x:0},{x:0.33*812,duration:1.0,ease:"power2.inOut"},1.6);\n'
+count('r2','#c-n',10,1.6,1.0,'Math.round(c.v)')+
'tl.fromTo("#c-sel",{opacity:0,scale:0.9},{opacity:1,scale:1,duration:0.35,ease:"power2.out"},2.7);tl.fromTo("#c-t15",{color:"#4F4C47"},{color:"#FFFFFF",duration:0.3},2.7);\n'
'tl.fromTo("#c-o1",{opacity:0},{opacity:1,duration:0.5},3.1);\n'+count('r3','#c-lost',3600,3.2,1.5,'"$"+Math.round(c.v).toLocaleString("en-US")+" USD"')+
'tl.fromTo("#c-o2",{opacity:0,y:12},{opacity:1,y:0,duration:0.6,ease:"power2.out"},4.9);\n'
'tl.fromTo("#c-keepbox",{opacity:0,y:20},{opacity:1,y:0,duration:0.7,ease:"power3.out"},5.6);\n'+count('r4','#c-keep',2805,5.8,1.4,'"$"+Math.round(c.v).toLocaleString("en-US")')+
'tl.fromTo("#c-card",{scale:1},{scale:1.015,duration:8,ease:"none",immediateRender:false},0);\n')
# fix knob travel: track width = 1080-140-128 = 812
F['03-calc']=(8,F['03-calc'][1],F['03-calc'][2],F['03-calc'][3].replace('x:3.6*86','x:0.4*812'))
F['04-yours']=(4,'''
#d-wrap{position:absolute;left:100px;right:100px;top:760px}
.d-t{font-size:104px;letter-spacing:-3px;line-height:1.14}
''',f'''<div id="d-wrap"><div class="d-t f04yours-l" id="d-1">{T["d1"]}</div><div class="d-t f04yours-l" id="d-2">{T["d2"]}</div><div class="d-t f04yours-b" id="d-3">{T["d3"]}</div></div>''',
rise('#d-1',0.1)+rise('#d-2',0.8)+rise('#d-3',1.6))
F['05-live']=(3,'''
#e-wrap{position:absolute;left:100px;right:100px;top:830px}
.e-t{font-size:104px;letter-spacing:-3px;line-height:1.12}
#e-dot{display:inline-block;width:28px;height:28px;border-radius:50%;background:#2D5F56;margin-right:26px;vertical-align:middle;position:relative;top:-8px}
''',f'''<div id="e-wrap"><div class="e-t f05live-b" id="e-1"><span id="e-dot"></span>{T["e1"]}</div><div class="e-t f05live-l" id="e-2">{T["e2"]}</div></div>''',
'tl.fromTo("#e-dot",{scale:0},{scale:1,duration:0.5,ease:"back.out(2)"},0.15);'+rise('#e-1',0.1)+rise('#e-2',0.8))
months=''.join(f'<div class="g-m" id="g-m{i}"><div class="g-fill" id="g-f{i}"></div><span>{m}</span></div>' for i,m in enumerate(T['mo']))
F['06-free']=(4.5,'''
#g-wrap{position:absolute;left:100px;right:100px;top:560px}
#g-year{font-size:30px;letter-spacing:8px;color:#8A7040;font-weight:500}
#g-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:36px 0 70px}
.g-m{position:relative;height:120px;border-radius:24px;background:#F1EEE8;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:500;color:#4F4C47;overflow:hidden}
.g-fill{position:absolute;inset:0;background:#B69455;opacity:0}
.g-m span{position:relative}
.g-t{font-size:84px;letter-spacing:-2.5px;line-height:1.12}
#g-note{font-size:28px;color:#75736E;margin-top:30px}
''',f'''<div id="g-wrap"><div id="g-year">{T["f0"]}</div><div id="g-grid">{months}</div>
<div class="g-t f06free-l" id="g-1">{T["f1"]}</div><div class="g-t f06free-b" id="g-2">{T["f2"]}</div><div id="g-note">{T["f3"]}</div></div>''',
'tl.fromTo("#g-year",{opacity:0},{opacity:1,duration:0.5},0);\n'+''.join(f'tl.fromTo("#g-m{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.4,ease:"power2.out"}},{0.1+i*0.04:.2f});\n' for i in range(12))+
''.join(f'tl.fromTo("#g-f{i}",{{opacity:0}},{{opacity:1,duration:0.35}},{1.3+k*0.3:.2f});tl.fromTo("#g-m{i} span",{{color:"#4F4C47"}},{{color:"#FFFFFF",duration:0.3}},{1.3+k*0.3:.2f});\n' for k,i in enumerate([0,1,2]))+
rise('#g-1',2.3)+rise('#g-2',2.9)+'tl.fromTo("#g-note",{opacity:0},{opacity:1,duration:0.7},3.5);\n')
F['07-cta']=(2.5,'''
#h-wrap{position:absolute;left:60px;right:60px;top:860px;text-align:center}
#h-cta{font-size:44px;font-weight:300;color:#4F4C47}
#h-url{font-size:76px;font-weight:600;letter-spacing:-2px;margin-top:20px}
#h-hair{width:110px;margin:0 auto 46px;transform-origin:center}
''',f'''<div id="h-wrap"><div class="f07cta-hair" id="h-hair"></div><div id="h-cta">{T["cta"]}</div><div id="h-url">{T["url"]}</div></div>''',
'tl.fromTo("#h-hair",{scaleX:0},{scaleX:1,duration:0.7,ease:"power2.inOut"},0);'+rise('#h-cta',0.2)+rise('#h-url',0.6))
F['08-logo']=(3,'''
#i-end{position:absolute;left:-180px;top:555px;width:1440px;height:810px}
''','''<video id="i-video" data-frame-video="approved" src="assets/logo-anim.mp4" muted playsinline data-start="0" data-duration="1.23" data-track-index="3" data-frame-video-x="-180" data-frame-video-y="555" data-frame-video-width="1440" data-frame-video-height="810" data-frame-video-fit="cover"></video>
<img id="i-end" class="clip" src="assets/logo-end.png" data-start="1.2" data-duration="1.8" data-track-index="2" alt="WD Studio">''',
'tl.set("#i-end",{opacity:1},0);\n')
for fid,(dur,css,html,js) in F.items():
    open(os.path.join(D,fid+'.html'),'w').write(frame(fid,dur,css,html,js,'#FFFFFF' if fid=='08-logo' else '#FBFAF8'))
sb=['---','format: 1080x1920',f'duration: 31s','message: "Start 2027 without commission: your own booking page, 3 months free"','audience: Villa owners and hospitality businesses','mode: collaborative','music: none','---','']
tr={'01-january':'crossfade','02-keep':'crossfade','03-calc':'crossfade','04-yours':'crossfade','05-live':'crossfade','06-free':'crossfade','07-cta':'crossfade','08-logo':'crossfade'}
for i,(fid,(dur,*_)) in enumerate(F.items(),1):
    sb+= [f'## Frame {i} — {fid}','',f'- duration: {dur}s',f'- transition_in: {tr[fid]}','- status: animated',f'- src: compositions/frames/{fid}.html','- asset_candidates:','']
open(ROOT+'/STORYBOARD.md','w').write('\n'.join(sb))
print('ok',LANG,sum(v[0] for v in F.values()))

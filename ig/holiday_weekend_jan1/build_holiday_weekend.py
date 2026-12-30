import html
NAVY="#0E1C40"; GOLD="#D4B26A"; RED="#B0413E"; PINE="#3E6B57"
LIGHTS="Holiday Light Spectacular|"
FRI=[("10:45 AM","First Day Hike|Free ranger walk. 10 AM ferry, ages 7+","Angel Island")]
SAT=[("6:15 AM","New Year's Sunrise Hike|Moved to today. Register first","San Rafael"),
("9 AM–noon","Kids Craft Workshop|Free at Home Depot. Register first","San Rafael"),
("10 AM","Music with Megan|Free sing-along at Milkweed, ages 0–5","Mill Valley"),
("10 AM–3 PM","Lego Saturday|Free drop-in play at Northgate Library","San Rafael"),
("10:30 AM","Book Passage Storytime|Free stories at the bookstore","Corte Madera"),
("11 AM–2 PM","Second Day Bike|Guided ride. Bring bikes, RSVP first","Angel Island"),
("Noon–3 PM","Nike Missile Site|Free open house in the Headlands","Sausalito"),
("1 PM","Read to a Dog|Free. Call the library for a spot","Novato"),
("3 PM","Nausicaä at The Lark|Studio Ghibli, for older kids","Larkspur")]
SUN=[("6:30 AM","Cars and Coffee|Classic cars at Vintage Oaks, free","Novato"),
("9–11 AM","Open Gym at The Cave|Gymnastics gym, ages 6 and up","2 locations"),
("10 AM–2 PM","Redwoods and Salmon|Free naturalist walk. Register first","San Geronimo"),
("10 AM, 5:10 PM","Nausicaä at The Lark|Studio Ghibli, for older kids","Larkspur"),
("5–9 PM",LIGHTS+"Last night! Free light show","San Rafael")]
def flake(x,y,s,c,o=1,w=2):
    arms="".join(f'<g transform="rotate({a})"><line x1="0" y1="0" x2="0" y2="-{s}"/><line x1="0" y1="-{s*.55}" x2="-{s*.22}" y2="-{s*.75}"/><line x1="0" y1="-{s*.55}" x2="{s*.22}" y2="-{s*.75}"/></g>' for a in range(0,360,60))
    return f'<g transform="translate({x},{y})" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none" opacity="{o}">{arms}</g>'
def garland(width,dark):
    # string of lights along the top
    pts=[]; n=13
    path=f'<path d="M -10 18 Q {width*0.25} 70 {width*0.5} 30 T {width+10} 22" stroke="{ "#5A6A8C" if dark else "#9AA6BF"}" stroke-width="3.5" fill="none"/>'
    cols=[GOLD,RED,PINE,GOLD,"#7FA6C9"]
    bulbs=""
    import math
    for i in range(n):
        t=(i+0.5)/n; x=t*width
        # approximate the curve y
        if t<0.5: y=18+ (1-(2*t-1)**2)*40 if False else 18+52*math.sin(math.pi*t*2)*0.9
        else: y=30+ -8*math.sin(math.pi*(t-0.5)*2)
        c=cols[i%len(cols)]
        bulbs+=f'<g transform="translate({x:.0f},{y+6:.0f}) rotate({(i%3-1)*12})"><rect x="-8" y="-9" width="16" height="13" rx="3" fill="#8892A8"/><ellipse cx="0" cy="19" rx="14.5" ry="21" fill="{c}"/></g>'
    return f'<svg class="garland" width="{width}" height="140" viewBox="0 0 {width} 140">{path}{bulbs}</svg>'
def confetti(width,height=120,seed=7,cols=None,dark=False):
    # New Year's confetti and curly streamers along the top (replaces the holiday lights, 2026-12-30)
    import random
    r=random.Random(seed); cols=cols or [GOLD,NAVY,"#7383AD","#B8C0D2",GOLD]
    g=""
    for i in range(46):
        x=r.uniform(10,width-10); y=r.uniform(8,height-12); c=r.choice(cols); a=r.uniform(0,180)
        k=r.random()
        if k<.5: g+=f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(9,15):.0f}" height="{r.uniform(5,8):.0f}" rx="1.5" fill="{c}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
        elif k<.8: g+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3.5,6):.1f}" fill="{c}"/>'
        else: g+=f'<path d="M{x-9:.0f} {y:.0f} l4.5 -7 l4.5 7 l4.5 -7 l4.5 7" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
    for x0,c in [(width*.16,GOLD),(width*.47,"#7383AD"),(width*.80,GOLD)]:
        g+=f'<path d="M{x0:.0f} -5 c 30 18 -28 34 2 52 c 30 18 -28 34 2 52" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/>'
    return f'<svg class="garland" width="{width}" height="{height+10}" viewBox="0 0 {width} {height+10}">{g}</svg>'
def sparkle(x,y,s,c):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0 -20 C2 -6 6 -2 20 0 C6 2 2 6 0 20 C-2 6 -6 2 -20 0 C-6 -2 -2 -6 0 -20 Z" fill="{c}"/>'
def tree(x,y,s,c,o,sw=3):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-width="{sw/s:.2f}" stroke-linejoin="round" opacity="{o}"><path d="M0 -120 L45 -60 L22 -60 L60 -10 L30 -10 L70 40 L-70 40 L-30 -10 L-60 -10 L-22 -60 L-45 -60 Z"/><line x1="0" y1="40" x2="0" y2="62"/><path d="M0 -138 l5 11 12 1 -9 8 3 12 -11 -7 -11 7 3 -12 -9 -8 12 -1z" fill="url(#silver)" stroke="#FFFFFF" stroke-width="{0.8/s:.2f}"/><g stroke="#FFFFFF" stroke-linecap="round" stroke-width="{1.4/s:.2f}" opacity=".9"><line x1="18" y1="-146" x2="18" y2="-134"/><line x1="12" y1="-140" x2="24" y2="-140"/><line x1="-20" y1="-150" x2="-20" y2="-142"/><line x1="-24" y1="-146" x2="-16" y2="-146"/><line x1="-16" y1="-118" x2="-16" y2="-112"/><line x1="-19" y1="-115" x2="-13" y2="-115"/><line x1="22" y1="-120" x2="22" y2="-114"/><line x1="19" y1="-117" x2="25" y2="-117"/></g></g>'
CSS=f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#555;font-family:'Jost',sans-serif}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:20px}}
.dark{{background:{NAVY};color:#F4F1EA}}
.light{{background:#FFFFFF;color:{NAVY}}}
.brand{{font-family:'Playfair Display',serif;font-weight:700;font-size:40px}}
.brand small{{font-size:24px;letter-spacing:1px}}
.kicker{{letter-spacing:5px;text-transform:uppercase;font-size:27px}}
.cover h1{{font-family:'Playfair Display',serif;font-weight:700;font-size:118px;line-height:1.06}}
.cover .kicker{{font-size:33px}}
.cover .sub{{font-size:50px;line-height:1.4}}
.cover .brand{{font-size:46px}}
.cover .brand small{{font-size:28px}}
.cover .page{{font-size:30px}}
.cover h1 i{{font-weight:600}}
.rule{{width:130px;height:3px;background:#F4F1EA;margin:40px 0}}
.sub{{font-size:36px;font-weight:300;line-height:1.55}}
.page{{position:absolute;right:78px;bottom:34px;font-size:26px;letter-spacing:4px;opacity:.75}}
.garland{{position:absolute;top:0;left:0}}
.dayhead{{display:flex;gap:44px;align-items:flex-end;margin:34px 0 22px}}
.badge{{width:156px;height:152px;background:{NAVY};color:#fff;border-radius:18px;transform:rotate(-3deg);display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}}
.badge b{{font-size:27px;letter-spacing:4px;font-weight:600}}
.badge span{{font-family:'Playfair Display',serif;font-size:64px;line-height:1}}
.badge .bow{{position:absolute;top:-34px;right:-30px}}
.dayname{{font-family:'Playfair Display',serif;font-style:italic;font-size:110px;line-height:.95}}
.meta{{letter-spacing:5px;font-size:27px;margin-bottom:12px;color:#334}}
table{{width:100%;border-collapse:collapse;background:#E5E8F0;border-radius:22px;overflow:hidden}}
td{{padding:0 0;line-height:1.2;font-size:calc(var(--fs) - 2px);border-top:1px solid #C9CFDC;height:var(--rh)}}
tr:first-child td{{border-top:none}}
td.t{{padding-left:38px;width:262px;color:#2C3A5E;font-weight:500;white-space:nowrap;padding-right:22px}}
td.n{{font-weight:500;font-size:var(--fs);padding-right:14px}}
tr.dh td{{height:50px;background:#CFD6E6;padding-left:38px;font-size:25px;letter-spacing:4px;font-weight:600;color:#0E1C40}}
.what{{display:block;font-size:calc(var(--fs) - 8px);font-weight:400;color:#5A6580;margin-top:3px}}
td.w{{text-align:right;padding-right:36px;color:#1F2B4D;font-weight:400;white-space:nowrap}}
.cta{{margin-top:28px;border:3px dashed {NAVY};border-radius:20px;padding:26px 36px;display:flex;justify-content:space-between;font-size:30px}}
.cta b{{letter-spacing:5px;font-weight:600}}
"""
def dayslide(abbr,num,name,rows,label,page,total,cont="",rh=None,fs=None):
    rh_auto=86 if len(rows)<=7 else (57 if len(rows)<=13 else (53 if len(rows)<=14 else (43 if len(rows)<=18 else (41 if len(rows)<=19 else (39 if len(rows)<=21 else 37)))))
    fs_auto=31 if len(rows)<=9 else (29 if len(rows)<=13 else 25)
    # 2026-12-02 (Alexandra): short lists can pass rh/fs to fill the slide instead of
    # leaving space at the bottom; the table is sized to match the fullest slide (22 x 37 px).
    rh=rh or rh_auto; fs=fs or fs_auto
    head=lambda x:f'<tr class="dh"><td colspan="3">{html.escape(x)}</td></tr>'
    trs="".join(head(r[1]) if r[0]=="HEAD" else f'<tr><td class="t">{html.escape(t)}</td><td class="n">{html.escape(n.split("|")[0])}<span class="what">{html.escape(n.split("|")[1]) if "|" in n else ""}</span></td><td class="w">{html.escape(w)}</td></tr>' for r in rows for t,n,w in [r])
    bow=f'<svg class="bow" width="96" height="76" viewBox="0 0 96 76">{sparkle(56,36,1.5,GOLD)}{sparkle(24,14,.6,"#7383AD")}{sparkle(86,66,.5,GOLD)}</svg>'
    deco=f'<svg style="position:absolute;right:30px;top:190px" width="190" height="210">{burst(112,66,58,GOLD,12,3.5)}{burst(40,160,30,"#7383AD",10,3)}{sparkle(170,150,.55,GOLD)}</svg>'
    return f'''<div class="slide light" style="--rh:{rh}px;--fs:{fs}px;padding:118px 70px 0">{confetti(1080)}{deco}
<div style="display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Holiday weekend</div></div>
<div class="dayhead"><div class="badge">{bow}<b>{abbr}</b><span>{num}</span></div><div><div class="meta">JAN {num} · {label}</div><div class="dayname">{name}{cont}</div></div></div>
<table>{trs}</table>
<div class="cta"><span>+ Costs, ages &amp; addresses</span><b>IN THE WEB APP →</b></div></div>'''
T=4
import math
def burst(x,y,r,c,n=12,w=5):
    g=""
    for i in range(n):
        a=2*math.pi*i/n; k=1 if i%2==0 else .72
        g+=f'<line x1="{x+r*.28*math.cos(a):.1f}" y1="{y+r*.28*math.sin(a):.1f}" x2="{x+r*.8*k*math.cos(a):.1f}" y2="{y+r*.8*k*math.sin(a):.1f}"/><circle cx="{x+r*k*math.cos(a):.1f}" cy="{y+r*k*math.sin(a):.1f}" r="{w*.9:.1f}" fill="{c}" stroke="none"/>'
    return f'<g stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none">{g}</g>'
fireworks=burst(800,330,190,"#D9DEE7",16,6)+burst(985,560,85,"#7383AD",12,5)+burst(610,530,70,"#7383AD",12,4.5)+burst(985,120,60,"#7383AD",10,4)
snow="".join(flake(x,y,s,"#F4F1EA",o,w) for x,y,s,o,w in [(880,120,44,.85,5),(990,300,26,.75,4.5),(780,330,18,.7,4),(960,520,34,.8,5),(700,190,15,.65,3.5),(1010,80,17,.65,3.5),(640,420,23,.6,4)])
cover=f'''<div class="slide dark cover" style="padding:90px 76px">
<svg style="position:absolute;inset:0" width="1080" height="1350"><defs><linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#D9DEE7"/><stop offset=".6" stop-color="#9EA7B6"/><stop offset=".8" stop-color="#E9EDF3"/><stop offset="1" stop-color="#B7BFCC"/></linearGradient></defs>{fireworks}</svg>
<div style="position:relative" class="brand">Out <small>AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:76px;top:330px;font-size:46px;line-height:1.45;letter-spacing:6px;opacity:.92">Holiday<br>weekend #5<br>in Marin</div>
<div style="position:absolute;left:76px;right:50px;top:612px">
<h1>New year.<br><i>One last sparkle.</i></h1>
<div class="rule"></div>
<div class="sub">The last night of the light show, a sunrise hike, storytime, Lego and Studio Ghibli.</div>
<div class="kicker" style="margin-top:44px;opacity:.85">Fri 1 to Sun 3 January</div></div>
<div class="page">1 / {T}</div></div>'''
brand2='<span>Out <small>AND</small> About Marin</span>'
endfx=f'<svg style="position:absolute;inset:0" width="1080" height="1350">{burst(905,150,95,GOLD,14,5)}{burst(1010,330,45,"#7383AD",10,4)}{burst(720,250,40,"#D9DEE7",10,3.5)}{sparkle(770,60,.8,GOLD)}{sparkle(600,250,.55,"#D9DEE7")}{sparkle(560,1150,.7,GOLD)}{sparkle(470,1190,.45,"#D9DEE7")}{burst(150,1150,40,"#7383AD",10,3.5)}{sparkle(250,1110,.5,GOLD)}</svg>'
end=f'''<div class="slide dark" style="text-align:left">{endfx}
<div style="position:absolute;right:-10px;top:300px;width:430px;height:950px;transform:rotate(8deg);border:14px solid #05080F;border-radius:62px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 3px #3A4A72;background:#fff"><img src="app_home.png" style="width:100%;display:block"></div>
<div style="position:absolute;left:76px;top:80px;display:flex;align-items:center;gap:26px"><img src="logo_white.png" style="width:96px"><div class="brand" style="font-size:58px">{brand2}</div></div>
<div style="position:absolute;left:76px;top:300px;width:540px">
<div style="font-family:'Playfair Display',serif;font-size:66px;line-height:1.2">Your resource for family fun and local things to do with kids!</div>
<div style="font-size:36px;line-height:1.45;color:#C9CEDB;margin-top:36px">Filter by town, ages, day and cost.</div>
<div style="background:#fff;color:{NAVY};font-weight:600;font-size:50px;letter-spacing:3px;border-radius:80px;padding:30px 0;text-align:center;margin-top:60px;width:500px">COMMENT &ldquo;OUT&rdquo;</div>
<div style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.3;margin-top:40px">and we'll send you the link to the web app!</div></div>
<div style="position:absolute;bottom:62px;left:76px;font-size:40px;font-weight:600;letter-spacing:1px">www.outandaboutmarin.com</div></div>'''
slides=[cover,
 dayslide("FRI","1","Fri + Sat",[("HEAD","FRIDAY, JAN 1 · NEW YEAR'S DAY","")]+FRI+[("HEAD","SATURDAY, JAN 2","")]+SAT,f"{len(FRI+SAT)} EVENTS",2,T,rh=73,fs=30).replace("<b>FRI</b><span>1</span>",'<b>JAN</b><span style="font-size:52px">1–2</span>').replace(">JAN 1 ·",">JAN 1 AND 2 ·"),
 dayslide("SUN","3","Sunday",SUN,f"{len(SUN)} EVENTS",3,T,rh=151,fs=33),
 end]
open("deck.html","w",encoding="utf-8").write(f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>''')

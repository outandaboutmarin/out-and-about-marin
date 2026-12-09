import html
NAVY="#0E1C40"; GOLD="#D4B26A"; RED="#B0413E"; PINE="#3E6B57"
FRI=[("1:30–2:30 PM","Violin & Cello Winter Concert","San Anselmo"),
("2 & 5 PM","How to Warm a Dragon","Ross"),
("2–8 PM","Elevated Holiday Sip & Shop","Tiburon"),
("3–8 PM","Santa Photos & Dog Parade","Mill Valley"),
("3:15–4:30 PM","Gingerbread Person Party","Mill Valley"),
("4:30–6:30 PM","Elf Pajama Party","Tiburon"),
("5–8 PM","Bloom After Dark","Ross"),
("5–8 PM","Night Lights at Piper Park","Larkspur"),
("5–9 PM","Bolinas Winter Faire","Bolinas"),
("6:30 PM","The Muppet Christmas Carol","Larkspur")]
SAT1=[("8 AM","Pancake Breakfast with Santa","San Anselmo"),
("9 AM–12 PM","Breakfast with Santa","Tam Valley"),
("9:30 AM","Gingerbread Builds","Novato"),
("10 AM–1 PM","Photos with Santa at the Mart","Larkspur"),
("10 AM–1 PM","Battle of the Bells with Santa","Novato"),
("10 AM, 2 & 5 PM","How to Warm a Dragon","Ross"),
("10 AM–4 PM","Sausalito Winter Market","Sausalito"),
("10 AM–4 PM","Free Day @ Discovery Museum","Sausalito"),
("11 AM–3 PM","Winter Petting Zoo","Larkspur"),
("11 AM–4 PM","Gift Wrapping & Santa","Corte Madera"),
("11 AM–5 PM","Winter Makers Market & Santa","Mill Valley")]
SAT2=[("11 AM–7 PM","Elevated Holiday Pop-Up","Tiburon"),
("12–3 PM","Santa Saturdays at Bon Air","Greenbrae"),
("12–6 PM","Bolinas Winter Faire","Bolinas"),
("1–4 PM","Carol-oke in the Plaza","San Rafael"),
("4 PM","Not So Silent Night","Novato"),
("4–8 PM","Tour de Lights Bike Ride","Novato"),
("5 PM","Caroling Downtown","San Rafael"),
("5–8 PM","Bloom After Dark","Ross"),
("5–9 PM","Fairfax Winter Market","Fairfax"),
("6 PM","Boat Parade & Fireworks","Sausalito")]
SUN1=[("8:30 AM","Jingle Bell 5K & Kids Fun Run","Sausalito"),
("10 AM–1 PM","Holiday Magic Treasure Workshop","San Rafael"),
("10 AM & 2 PM","How to Warm a Dragon","Ross"),
("10 AM–4 PM","Sausalito Winter Market","Sausalito"),
("10 AM–4 PM","Craft Faire & Wreathmaking","Fairfax"),
("10:30–12:30 PM","Gingerbread House Decorating","Ross"),
("11 AM–3 PM","Tam High Holiday Faire & Santa","Mill Valley"),
("11 AM–4 PM","Gift Wrapping & Santa","Corte Madera")]
SUN2=[("11 AM–5 PM","Elevated Holiday Pop-Up","Tiburon"),
("12–6 PM","Bolinas Winter Faire","Bolinas"),
("1–4 PM","49ers Watch Party & Holiday Shop","Tiburon"),
("3:45 PM","It's a Wonderful Life","Larkspur"),
("4–6 PM","Holidays at West End Nursery","San Rafael"),
("5 PM","Christmas Caroling","Mill Valley"),
("5 PM","Grinchmas Party","Point Reyes"),
("5–8 PM","Bloom After Dark","Ross")]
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
td.t{{padding-left:38px;width:255px;color:#2C3A5E;font-weight:500;white-space:nowrap;padding-right:22px}}
td.n{{font-weight:500;font-size:var(--fs);padding-right:14px}}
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
    trs="".join(f'<tr><td class="t">{html.escape(t)}</td><td class="n">{html.escape(n)}</td><td class="w">{html.escape(w)}</td></tr>' for t,n,w in rows)
    bow=f'<svg class="bow" width="96" height="76" viewBox="0 0 58 46"><path d="M29 20 C14 2 2 6 6 18 C9 27 22 24 29 20 Z M29 20 C44 2 56 6 52 18 C49 27 36 24 29 20 Z" fill="{RED}"/><path d="M27 21 L18 44 M31 21 L40 44" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="29" cy="20" r="6" fill="#8E2F2C"/></svg>'
    deco=f'<svg style="position:absolute;right:40px;top:210px" width="160" height="200">{flake(110,60,34,"#C7CEDD",1,3)}{flake(40,150,20,"#C7CEDD",1,2.5)}</svg>'
    return f'''<div class="slide light" style="--rh:{rh}px;--fs:{fs}px;padding:118px 70px 0">{garland(1080,False)}{deco}
<div style="display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Holiday weekend</div></div>
<div class="dayhead"><div class="badge">{bow}<b>{abbr}</b><span>{num}</span></div><div><div class="meta">DEC {num} · {label}</div><div class="dayname">{name}{cont}</div></div></div>
<table>{trs}</table>
<div class="cta"><span>+ Costs, ages &amp; addresses</span><b>IN THE WEB APP →</b></div></div>'''
T=5
snow="".join(flake(x,y,s,"#F4F1EA",o,w) for x,y,s,o,w in [(880,120,44,.85,5),(990,300,26,.75,4.5),(780,330,18,.7,4),(960,520,34,.8,5),(700,190,15,.65,3.5),(1010,80,17,.65,3.5),(640,420,23,.6,4)])
cover=f'''<div class="slide dark cover" style="padding:90px 76px">
<svg style="position:absolute;inset:0" width="1080" height="1350"><defs><linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#D9DEE7"/><stop offset=".6" stop-color="#9EA7B6"/><stop offset=".8" stop-color="#E9EDF3"/><stop offset="1" stop-color="#B7BFCC"/></linearGradient></defs>{tree(800,490,2.2,"#7383AD",1,6)}{snow}</svg>
<div style="position:relative" class="brand">Out <small>AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:76px;top:330px;font-size:46px;line-height:1.45;letter-spacing:6px;opacity:.92">Holiday<br>weekend #2<br>in Marin</div>
<div style="position:absolute;left:76px;right:50px;top:660px">
<h1>Boats, bells and<br><i>a lot of Santa.</i></h1>
<div class="rule"></div>
<div class="sub">Lighted boats in Sausalito, caroling downtown, breakfast with Santa and winter faires from Bolinas to Fairfax.</div>
<div class="kicker" style="margin-top:44px;opacity:.85">Fri 11 to Sun 13 December</div></div>
<div class="page">1 / {T}</div></div>'''
end=f'''<div class="slide dark" style="padding:90px 76px">
<svg style="position:absolute;inset:0" width="1080" height="1350">{flake(560,1240,30,"#F4F1EA",.25,3)}{flake(560,230,26,"#F4F1EA",.3,3)}</svg>
<div style="position:absolute;right:20px;top:330px;width:420px;height:930px;transform:rotate(9deg);border:14px solid #05080F;border-radius:62px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 3px #3A4A72;background:#fff"><img src="app_home.png" style="width:100%;display:block"></div>
<div style="position:relative;display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Marin County</div></div>
<div style="position:relative;margin-top:200px;width:560px">
<h1 style="font-family:'Playfair Display',serif;font-size:84px;line-height:1.12;font-weight:700">Want more? <i>It's all in the web app.</i></h1>
<div class="sub" style="margin-top:40px">Storytimes, playgroups, markets and holiday happenings all over Marin. Filter by your town, your kids' ages, the day and the cost. Link in bio.</div></div>
<div style="position:absolute;left:76px;bottom:100px"><div style="background:#fff;color:{NAVY};border-radius:60px;padding:28px 48px;font-size:33px;font-weight:500;display:inline-block">outandaboutmarin.com</div><div class="kicker" style="font-size:25px;margin-top:28px">@outandaboutmarin</div></div></div>'''
slides=[cover,
 dayslide("FRI","11","Friday",FRI,"10 EVENTS",2,T,rh=81,fs=31),
 dayslide("SAT","12","Saturday",SAT1+SAT2,"21 EVENTS",3,T,rh=38,fs=30),
 dayslide("SUN","13","Sunday",SUN1+SUN2,"16 EVENTS",4,T,rh=51,fs=29),
 end]
open("deck.html","w").write(f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>''')

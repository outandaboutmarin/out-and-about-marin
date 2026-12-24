import html, math, re
src=open('../hw4/build_holiday_weekend.py',encoding='utf-8').read()
# reuse flake/garland/CSS/end slide from the holiday weekend builder
exec(src[src.index('NAVY='):src.index('ALLW=')],globals())
exec(src[src.index('def flake'):src.index('def dayslide')].replace('CSS=f','CSS0=f'),globals())
end=re.search(r"brand2=.*?end=f'''(.*?)'''",src,re.S).group(1)
end=eval("f'''"+end+"'''",{**globals(),'brand2':'Out<small>AND</small>About Marin'})
CSS=CSS0+f"""
td.c{{padding-left:34px;width:210px;color:#2C3A5E;font-weight:500;white-space:nowrap;font-size:calc(var(--fs) - 7px)}}
.free{{display:inline-block;background:#DDEFE3;color:#2F6B47;font-size:18px;font-weight:600;padding:3px 12px;border-radius:20px;margin-left:12px;vertical-align:middle}}
.hol{{margin-top:22px;font-size:27px;color:#7A4A2C;display:flex;gap:14px;align-items:center}}
"""
MARIN=[("Art studio","Art Barn","Mill Valley"),("Open gym","Cal Star Gymnastics","Novato"),("Indoor play","Kitsch + Sync","Novato"),
("Open gym","Novato Gymnastics Center","Novato"),("LEGO play","Play-Well TEKnologies","San Anselmo"),("Open gym","Flying Dutchman Gymnastics","San Rafael"),
("Indoor play","Fox & Kit","San Rafael"),("Climbing gym","Gravity Vault Marin","San Rafael"),("Open gym","GymWorld Gymnastics","San Rafael"),
("Indoor play","Little Marin","San Rafael"),("Museum","Bay Area Discovery Museum","Sausalito"),("Museum","Bay Model Visitor Center|free","Sausalito"),
("Indoor play","Playland","Sausalito"),("Indoor play","The Social Klub","Sausalito")]
SONOMA=[("Museum","Charles M. Schulz Museum","Santa Rosa"),("Museum","Children's Museum of Sonoma County","Santa Rosa"),
("Museum","Pacific Coast Air Museum","Santa Rosa"),("Ice rink","Snoopy's Home Ice","Santa Rosa"),("Train rides","Sonoma TrainTown Railroad","Sonoma")]
SF=[("Museum","Curiosity Grove, Cal Academy","San Francisco"),("Museum","Exploratorium","San Francisco"),
("Museum","Randall Museum|free","San Francisco"),("Zoo","San Francisco Zoo","San Francisco")]
def order(rows):
    # town Z to A (Sausalito first), places A to Z within a town
    rows=sorted(rows,key=lambda r:r[1].lower()); return sorted(rows,key=lambda r:r[2],reverse=True)
MARIN,SONOMA,SF=order(MARIN),order(SONOMA),order(SF)
def name(n):
    n,_,f=n.partition('|'); return html.escape(n)+('<span class="free">Free</span>' if f else '')
def listslide(count,kick,title,rows,rh,fs):
    trs="".join(f'<tr><td class="c">{html.escape(c)}</td><td class="n">{name(n)}</td><td class="w">{html.escape(w)}</td></tr>' for c,n,w in rows)
    deco=f'<svg style="position:absolute;right:40px;top:210px" width="160" height="200">{flake(110,60,34,"#C7CEDD",1,3)}{flake(40,150,20,"#C7CEDD",1,2.5)}</svg>'
    return f'''<div class="slide light" style="--rh:{rh}px;--fs:{fs}px;padding:118px 70px 0">{garland(1080,False)}{deco}
<div style="display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Winter break plan</div></div>
<div class="dayhead"><div class="badge"><b>SPOTS</b><span>{count}</span></div><div><div class="meta">{kick}</div><div class="dayname">{title}</div></div></div>
<table>{trs}</table>
<div class="hol"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#7A4A2C" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg><span>Holiday hours vary. Check before you go, especially Dec 31 and Jan 1.</span></div>
<div class="cta" style="margin-top:18px"><span>+ Hours, ages &amp; costs</span><b>IN THE WEB APP →</b></div></div>'''
# cover art: a rainy window with a wreath, drawn in the same outline style as the tree
def window():
    drops="".join(f'<path d="M{x} {y} q-7 13 0 17 q7 -4 0 -17z" fill="#7383AD" opacity=".75"/>' for x,y in [(-95,-60),(-40,-110),(30,-70),(85,-120),(-70,40),(10,20),(70,60),(-20,110),(95,130),(-100,150)])
    return f'''<g transform="translate(835,410) scale(.74)" fill="none" stroke="#7383AD" stroke-width="6" stroke-linejoin="round">
<rect x="-150" y="-200" width="300" height="400" rx="18"/><line x1="0" y1="-200" x2="0" y2="200"/><line x1="-150" y1="0" x2="150" y2="0"/>
<rect x="-175" y="200" width="350" height="22" rx="8"/>{drops}
<g transform="translate(0,-262)"><circle r="44" stroke="{PINE}" stroke-width="16"/><circle r="44" stroke="#5B8A73" stroke-width="4" stroke-dasharray="6 10"/><path d="M-10 40 l-16 34 M10 40 l16 34" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M0 40 C-16 22 -34 28 -26 44 C-20 54 -8 48 0 40 Z M0 40 C16 22 34 28 26 44 C20 54 8 48 0 40 Z" fill="{RED}" stroke="{RED}" stroke-width="2"/></g></g>'''
snow="".join(flake(x,y,s,"#F4F1EA",o,w) for x,y,s,o,w in [(1010,250,22,.7,4),(600,300,16,.6,3.5),(1000,620,28,.7,4.5)])
T=5
cover=f'''<div class="slide dark cover" style="padding:90px 76px">
<div style="position:absolute;top:0;left:0;opacity:.95">{garland(1080,True)}</div>
<svg style="position:absolute;inset:0" width="1080" height="1350">{window()}{snow}</svg>
<div style="position:relative;margin-top:60px;font-size:54px" class="brand">Out <small>AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:76px;top:330px;font-size:60px;line-height:1.35;letter-spacing:7px;opacity:.95">Winter<br>break</div>
<div style="position:absolute;left:76px;right:50px;top:560px">
<h1 style="font-size:126px">No school.<br>No sun.<br><i>No problem.</i></h1>
<div class="rule"></div>
<div class="sub" style="font-size:56px;line-height:1.3">23 indoor escapes for the week after Christmas.</div>
<div class="kicker" style="margin-top:36px;opacity:.9;font-size:40px">Swipe for ideas</div></div>
<div class="page">1 / {T}</div></div>'''
slides=[cover,
 listslide(14,"INDOOR PLAY · OPEN GYMS · MUSEUMS","Marin",MARIN,53,29),
 listslide(5,"WORTH THE DRIVE NORTH","Sonoma",SONOMA,120,34),
 listslide(4,"WORTH THE BRIDGE TOLL","San Francisco",SF,140,36),
 end]
open("deck.html","w").write(f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>''')

# Rain outdoors carousel, drafted 2026-12-29 on the phone. Reuses CSS + end slide from holiday weekend #4.
import html, re
src=open('../holiday_weekend_dec25/build_holiday_weekend.py',encoding='utf-8').read()
exec(src[src.index('NAVY='):src.index('ALLW=')],globals())
exec(src[src.index('def flake'):src.index('def dayslide')].replace('CSS=f','CSS0=f'),globals())
end=re.search(r"brand2=.*?end=f'''(.*?)'''",src,re.S).group(1)
T=5
end=eval("f'''"+end+"'''",{**globals(),'brand2':'Out<small>AND</small>About Marin'})
LEMON="#E9C34A"
CSS=CSS0+"""
td.n{padding-left:38px}
.region{font-family:'Playfair Display',serif;font-style:italic;font-size:104px;line-height:.95}
"""
SOUTH=[("Muir Woods|Misty redwoods (reserve parking or the shuttle)","Mill Valley"),
("Old Mill Park|Redwoods, a rushing creek and a playground","Mill Valley"),
("Tennessee Valley|A wide, easy path down to the ocean","Mill Valley"),
("Rodeo Beach &amp; Lagoon|Storm waves and lagoon birds","Sausalito"),
("Stinson Beach|Big puddles and tide-line treasures","Stinson Beach")]
CENTRAL=[("Leo T. Cronin Fish Viewing Area|Coho salmon swim upstream after a rain","Lagunitas"),
("Samuel P. Taylor State Park|Redwoods along a full, fast creek","Lagunitas"),
("Roy's Redwoods|A quiet redwood grove and meadow","San Geronimo"),
("Cascade Falls|A short walk to a waterfall that roars after rain","Fairfax"),
("Phoenix Lake|A flat loop around a brimming lake","Ross")]
NORTH=[("Olompali State Historic Park|Creeks, oak woods and old ranch buildings","Novato"),
("Rush Creek Open Space|A marsh path full of ducks and egrets","Novato"),
("Stafford Lake Park|A lakeside path made for puddle-stomping","Novato"),
("Deer Island Open Space|A gentle loop above the wetlands","Novato")]
def listslide(meta,title,rows,page):
    trs="".join(f'<tr><td class="n">{n.split("|")[0]}<span class="what">{html.escape(n.split("|")[1])}</span></td><td class="w">{html.escape(w)}</td></tr>' for n,w in rows)
    drops="".join(f'<path d="M{x} {y} q-9 17 0 22 q9 -5 0 -22z" fill="#9AAAC9" opacity=".8"/>' for x,y in [(60,40),(120,110),(30,150),(140,20)])
    return f'''<div class="slide light" style="--rh:150px;--fs:37px;padding:118px 70px 0">

<div style="display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Rainy-day plan</div></div>
<div class="dayhead"><div class="badge"><b>SPOTS</b><span>{len(rows)}</span></div><div><div class="meta">{meta}</div><div class="region">{title}</div></div></div>
<table>{trs}</table>
<div class="cta" style="margin-top:30px"><span>+ More outdoor ideas</span><b>IN THE WEB APP →</b></div>
<div class="page">{page} / 5</div></div>'''

def boot(x,y,c="#F7C51E",dark="#C9960A"):
    # classic kids' rain boot: bright yellow, pull-on handle holes at the top, rounded toe cap, chunky sole
    return f'''<g transform="translate({x},{y}) scale(.8)">
<path d="M4 6 C-30 6 -30 46 4 46" fill="none" stroke="{dark}" stroke-width="10" stroke-linecap="round"/><path d="M100 6 C134 6 134 46 100 46" fill="none" stroke="{dark}" stroke-width="10" stroke-linecap="round"/>
<path d="M0 0 L104 0 L100 128 Q106 150 140 156 C180 164 192 186 190 206 L4 206 L6 130 Z" fill="{c}" stroke="{dark}" stroke-width="5" stroke-linejoin="round"/>
<path d="M2 14 L102 14" stroke="{dark}" stroke-width="5"/>

<path d="M112 160 C160 160 186 180 188 202 L120 202 Q112 182 112 160Z" fill="{dark}" opacity=".35"/>
<path d="M24 56 L20 150" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".5"/>
<rect x="-2" y="200" width="198" height="26" rx="11" fill="#2C3A5E"/>
<path d="M18 226 v-8 M48 226 v-8 M78 226 v-8 M108 226 v-8 M138 226 v-8 M168 226 v-8" stroke="#0E1C40" stroke-width="5"/>
</g>'''
def art():
    rain="".join(f'<path d="M{x} {y} q-10 19 0 25 q10 -6 0 -25z" fill="#7383AD" opacity=".8"/>' for x,y in [(700,120),(790,60),(880,140),(960,80),(1010,200),(740,260),(990,330),(660,380)])
    lemon=f'''<g transform="translate(870,270) rotate(-20) scale(.85)"><ellipse rx="120" ry="88" fill="{LEMON}"/><path d="M-120 0 q-22 -6 -26 0 q4 6 26 0 M120 0 q22 -6 26 0 q-4 6 -26 0" fill="{LEMON}"/>
<path d="M2 -84 C0 -104 -8 -122 -22 -140" fill="none" stroke="#6B4A2E" stroke-width="9" stroke-linecap="round"/><path d="M-10 -118 q36 -46 90 -36 q-30 46 -90 36z" fill="{PINE}"/><path d="M-10 -118 q40 -20 80 -32" fill="none" stroke="#2E5242" stroke-width="3"/><path d="M-14 -126 q-44 -30 -86 -12 q34 34 86 12z" fill="#5B8A73"/></g>'''
    return rain+lemon+'<ellipse cx="610" cy="446" rx="190" ry="16" fill="#3A4A72" opacity=".8"/>'+boot(462,252)+boot(612,262)
cover=f'''<div class="slide dark cover" style="padding:90px 76px">
<svg style="position:absolute;inset:0" width="1080" height="1350">{art()}</svg>
<div style="position:relative;margin-top:60px;font-size:54px" class="brand">Out <small>AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:76px;top:270px;font-size:46px;line-height:1.35;letter-spacing:7px">Rainy-day<br>plan</div>
<div style="position:absolute;left:76px;right:60px;top:470px">
<div class="sub" style="font-size:68px;line-height:1.2;opacity:.95">When life gives you lemons, make lemonade.</div>
<h1 style="font-size:108px;margin-top:26px">When Marin gives you rain, <i>go outside.</i></h1>
<div class="rule"></div>
<div class="sub" style="font-size:46px;line-height:1.3">14 outdoor spots that are even better in the wet.</div>
<div class="kicker" style="margin-top:34px;opacity:.9;font-size:38px">Swipe for ideas</div></div>
<div class="page">1 / 5</div></div>'''
slides=[cover,listslide("MILL VALLEY · SAUSALITO · STINSON","Southern Marin",SOUTH,2),
 listslide("LAGUNITAS · FAIRFAX · ROSS","Central Marin",CENTRAL,3),
 listslide("NOVATO","Northern Marin",NORTH,4),end]
open("deck.html","w").write(f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>''')

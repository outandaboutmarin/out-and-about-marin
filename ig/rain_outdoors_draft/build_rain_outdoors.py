# Rain outdoors carousel, drafted 2026-12-29 on the phone. Reuses CSS + end slide from holiday weekend #4.
import html, re
src=open('../holiday_weekend_dec25/build_holiday_weekend.py',encoding='utf-8').read()
exec(src[src.index('NAVY='):src.index('ALLW=')],globals())
exec(src[src.index('def flake'):src.index('def dayslide')].replace('CSS=f','CSS0=f'),globals())
end=re.search(r"brand2=.*?end=f'''(.*?)'''",src,re.S).group(1)
T=6
end=eval("f'''"+end+"'''",{**globals(),'brand2':'Out<small>AND</small>About Marin'})
LEMON="#E9C34A"
CSS=CSS0+"""
td.n{padding-left:38px}
.region{font-family:'Playfair Display',serif;font-style:italic;font-size:104px;line-height:.95}
"""
SOUTH=[("Muir Woods|Misty redwoods (reserve parking or the shuttle)","Mill Valley","0.5–2 mi loops"),
("Cascade Falls (Mill Valley)|A short creekside walk to a waterfall","Mill Valley","~0.5 mi round trip"),
("Old Mill Park|Redwoods, a rushing creek and, some winters, salmon","Mill Valley","Short stroll"),
("Tennessee Valley|A wide, easy path down to the ocean","Mill Valley","~3.4 mi round trip"),
("Rhubarb Trail|Woods and meadows, with tall trees for cover","Mill Valley","~1.6 mi"),
("Rodeo Beach &amp; Lagoon|Storm waves and lagoon birds","Sausalito","Steps from parking"),
("Schoonmaker Beach|A little bay beach for puddles and pebbles","Sausalito","Steps from parking")]
CENTRAL=[("Dawn Falls|A creekside redwood trail to a rain-fed waterfall","Larkspur","~2 mi round trip"),
("China Camp State Park|Shoreline, marsh birds and muddy trails","San Rafael","Steps to the beach"),
("Loch Lomond Marina|A flat marina walk with boats, birds and puddles","San Rafael","~0.5 mi"),
("Phoenix Lake|A flat loop around a brimming lake","Ross","~2.8 mi loop"),
("Cascade Falls (Fairfax)|A flat creekside walk to falls that roar after rain","Fairfax","~1.5 mi round trip")]
WEST=[("Muir Beach|A cove, a lagoon and Redwood Creek","Muir Beach","Steps from parking"),
("Stinson Beach|Big puddles and tide-line treasures","Stinson Beach","Steps from parking"),
("Roy's Redwoods|A quiet redwood grove and meadow","San Geronimo","~2 mi loop"),
("Leo T. Cronin Fish Viewing Area|Coho salmon swim upstream after a rain","Lagunitas","Short creekside path"),
("Samuel P. Taylor State Park|Redwoods along a full, fast creek","Lagunitas","~2 mi loop")]
NORTH=[("Indian Valley Waterfall Trail|A short walk to falls that gush after rain","Novato","~1.5 mi round trip"),
("Olompali State Historic Park|Creeks, oak woods and old ranch buildings","Novato","~2.5 mi loop"),
("Rush Creek Open Space|A marsh path full of ducks and egrets","Novato","Flat, up to ~3.8 mi"),
("Stafford Lake Park|A lakeside path made for puddle-stomping","Novato","~1.7 mi loop"),
("Deer Island Open Space|A gentle loop above the wetlands","Novato","~1.8 mi loop")]
def listslide(meta,title,rows,page):
    trs="".join(f'<tr><td class="n">{n.split("|")[0]}<span class="what">{html.escape(n.split("|")[1])}</span></td><td class="w">{html.escape(w)}<span class="what">{html.escape(d)}</span></td></tr>' for n,w,d in rows)
    drops="".join(f'<path d="M{x} {y} q-9 17 0 22 q9 -5 0 -22z" fill="#9AAAC9" opacity=".8"/>' for x,y in [(60,40),(120,110),(30,150),(140,20)])
    return f'''<div class="slide light" style="--rh:{150 if len(rows)<=5 else (122 if len(rows)==6 else 100)}px;--fs:{37 if len(rows)<=5 else 35}px;padding:118px 70px 0">

<div style="display:flex;justify-content:space-between;align-items:center"><div class="brand">Out <small>AND</small> About Marin</div><div class="kicker" style="font-size:25px">Raincation guide</div></div>
<div class="dayhead"><div class="badge"><b>SPOTS</b><span>{len(rows)}</span></div><div><div class="meta">{meta}</div><div class="region">{title}</div></div></div>
<table>{trs}</table>
<div style="margin-top:12px;font-size:24px;color:#5A6580;text-align:right">Walking distances are approximate.</div>
<div class="cta" style="margin-top:14px"><span>+ More outdoor ideas</span><b>IN THE WEB APP →</b></div>
<div class="page">{page} / 6</div></div>'''

from rain_art import LEMON, BOOT  # v6 art
from rain_art_v7 import ART as ART7  # v7 art (current)
from rain_art_v8 import ART as ART8, ART_BAND as ART9  # v8 art; v9 = v7 layout with v8 gray art (current)
from rain_art_v10 import ART as ART10  # v10 = v2 layout, flat yellow art (current)
VERSION=10
def art():
    rain="".join(f'<path d="M{x} {y} q-10 19 0 25 q10 -6 0 -25z" fill="#7383AD" opacity=".8"/>' for x,y in [(700,120),(790,60),(880,120),(960,70),(1010,330),(740,250),(660,380)])
    puddle='<ellipse cx="600" cy="432" rx="185" ry="15" fill="#3A4A72" opacity=".85"/>'
    return (rain+puddle+f'<g transform="translate(468,250) scale(.55)">{BOOT("a")}</g><g transform="translate(598,258) scale(.55)">{BOOT("b")}</g>'
            +f'<g transform="translate(838,292) rotate(-18) scale(.56)">{LEMON}</g>')
cover6=f'''<div class="slide dark cover" style="padding:90px 76px">
<svg style="position:absolute;inset:0" width="1080" height="1350">{art()}</svg>
<div style="position:relative;margin-top:60px;font-size:54px" class="brand">Out <small>AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:76px;top:270px;font-size:46px;line-height:1.35;letter-spacing:7px">Raincation<br>guide!</div>
<div style="position:absolute;left:76px;right:60px;top:470px">
<div class="sub" style="font-size:68px;line-height:1.2;opacity:.95">When life gives you lemons, make lemonade.</div>
<h1 style="font-size:108px;margin-top:26px">When Marin gives you rain, <i>go outside.</i></h1>
<div class="rule"></div>
<div class="sub" style="font-size:46px;line-height:1.3">22 outdoor spots that are even better in the wet.</div>
<div class="kicker" style="margin-top:34px;opacity:.9;font-size:38px">Swipe for ideas</div></div>
<div class="page">1 / 6</div></div>'''
cover7=f'''<div class="slide dark cover" style="padding:90px 76px">
<div style="position:relative;margin-top:10px;font-size:54px" class="brand">Out <small>AND</small> About Marin</div>
<svg style="position:absolute;left:0;top:150px" width="1080" height="450"><g transform="translate(40,80) scale(.96)">{ART7()}</g></svg>
<div style="position:absolute;left:76px;right:60px;top:612px">
<div class="kicker" style="font-size:36px;letter-spacing:7px;opacity:.9">Rainy-day plan</div>
<div class="sub" style="font-size:64px;line-height:1.18;opacity:.95;margin-top:22px">When life gives you lemons, make lemonade.</div>
<h1 style="font-size:100px;margin-top:20px">When Marin gives you rain, <i>go outside.</i></h1>
<div class="rule" style="margin:30px 0"></div>
<div class="sub" style="font-size:44px;line-height:1.3">22 outdoor spots that are even better in the wet.</div>
<div class="kicker" style="margin-top:22px;opacity:.9;font-size:34px">Swipe for ideas</div></div>
<div class="page">1 / 6</div></div>'''
cover8=f'''<div class="slide dark cover">
<svg style="position:absolute;inset:0" width="1080" height="1350">{ART8()}</svg>
<div class="brand" style="position:absolute;left:78px;top:72px;font-size:78px;letter-spacing:-.5px">Out <small style="font-size:46px;letter-spacing:2px">AND</small> About Marin</div>
<div class="kicker" style="position:absolute;left:78px;top:390px;font-size:44px;letter-spacing:7px;opacity:.9">Lemons? Make lemonade.</div>
<h1 style="position:absolute;left:78px;right:60px;top:478px;font-size:166px;line-height:.98">Rain&rsquo;s in.<br>Boots on.<br><i>Go outside.</i></h1>
<div style="position:absolute;left:78px;top:1068px;width:200px;height:4px;background:#F4F1EA"></div>
<div class="sub" style="position:absolute;left:78px;top:1100px;font-size:54px;line-height:1.2">Your rainy-day outdoor plan</div>
<div class="kicker" style="position:absolute;left:78px;top:1232px;font-size:44px;letter-spacing:7px;opacity:.85">Swipe for ideas</div>
<div class="page" style="right:68px;bottom:62px;font-size:44px;opacity:.9">1 / 6</div></div>'''
cover9=cover7.replace(ART7(),ART9())
cover10=cover6.replace(art(),ART10())
cover={6:cover6,7:cover7,8:cover8,9:cover9,10:cover10}[VERSION]
slides=[cover,listslide("MILL VALLEY · SAUSALITO","Southern Marin",SOUTH,2),
 listslide("LARKSPUR · SAN RAFAEL · ROSS · FAIRFAX","Central Marin",CENTRAL,3),
 listslide("MUIR BEACH · STINSON · LAGUNITAS","West Marin",WEST,4),
 listslide("NOVATO","Northern Marin",NORTH,5),end]
open("deck.html","w").write(f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>''')

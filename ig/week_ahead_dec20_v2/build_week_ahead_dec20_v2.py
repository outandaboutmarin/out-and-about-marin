# v2 (2026-12-17): Point Reyes solstice swapped for the King Tide Kayak Tour (2361). Template A, THE WEEK AHEAD, Mon Dec 21 - Thu Dec 24 (Sun Dec 20 post). Writes deck.html; render with render_slides.js.
import html
NAVY='#0E1C40'
ev=[
 dict(day='Tuesday',date='Dec 22',name='King Tide Kayak Tour',where='Sea Trek at the Bay Model · Sausalito',
      pills=[('Fitness','#085041'),('Ages 14+','#4B3FA0'),('$129 adults, $90 kids','#7A3E12')],time='9:00 AM – 12:00 PM',
      desc="Paddle the flooded Sausalito shoreline, and the Marin bike path itself, as the year's highest tides roll in. Guides and gear included."),
 dict(day='Tuesday',date='Dec 22',name='Free Play Day at The Social Klub',where='The Social Klub · Sausalito',
      pills=[('Kids Programs','#8A4B08'),('0-7 yrs','#4B3FA0'),('Free','#0F5B3F')],time='9, 10 & 11 AM',
      desc='The Social Klub is gifting every family 60 minutes of free open play for Christmas. Book your session from December 20.'),
 dict(day='Thursday',date='Dec 24',name="Pop-Up Pageant! Christmas Eve Children's Pageant at Church of Our Saviour",where='Church of Our Saviour · Mill Valley',
      pills=[('Community Event','#72243E'),('All ages','#4B3FA0'),('Free','#0F5B3F')],time='3:00 PM – 5:00 PM',
      desc='Every child is welcome to join the Christmas Eve pageant, with plenty of costumes to go around. Arrive at 3 for a quick practice; cookies and cider after.'),
]
brand='Out<small>AND</small>About Marin'
css=f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#555;font-family:'Jost',sans-serif}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:20px}}
.dark{{background:{NAVY};color:#fff;text-align:center}}
.brand{{font-family:'Playfair Display',serif;font-weight:700;display:inline-flex;align-items:baseline;gap:22px;white-space:nowrap}}
.brand small{{font-family:'Jost',sans-serif;font-weight:500;letter-spacing:3px;font-size:.42em}}
.logo{{display:block;margin:0 auto}}
.kick{{letter-spacing:12px;font-weight:600;font-size:46px}}
.it{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:84px;line-height:1.12}}
.range{{letter-spacing:7px;font-weight:400;font-size:42px}}
.light{{background:#F4F2EE;color:{NAVY}}}
.bar{{background:{NAVY};height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 60px}}
.bar .brand{{color:#fff;font-size:46px}}.bar .url{{color:#C9CEDB;font-size:25px;letter-spacing:1.5px;font-weight:300}}
.body{{padding:100px 72px 0}}
.dh{{display:flex;align-items:center;gap:32px}}
.dn{{font-family:'Playfair Display',serif;font-style:italic;font-size:76px}}
.dp{{background:#DDF1EA;color:#0F5B3F;font-size:34px;font-weight:500;padding:12px 32px;border-radius:40px}}
h2{{font-family:'Playfair Display',serif;font-weight:700;line-height:1.12;margin:34px 0 46px}}
.where{{font-size:36px;color:#2A2F3A}}
.pills{{display:flex;gap:18px;margin:40px 0 46px;flex-wrap:wrap}}
.pill{{display:flex;align-items:center;gap:16px;font-size:31px;font-weight:500;padding:10px 34px;border-radius:40px;border:1.5px solid;background:#fff}}
.pill i{{width:16px;height:16px;border-radius:50%;display:block}}
.time{{font-family:'Playfair Display',serif;font-size:62px;padding-bottom:40px;border-bottom:1.5px solid #DCD8D0}}
.desc{{font-size:41px;line-height:1.5;margin-top:46px;color:#2A2F3A;font-weight:400}}
.foot{{position:absolute;left:72px;right:72px;bottom:60px;display:flex;justify-content:space-between;align-items:center}}
.dots{{display:flex;gap:15px}}.dots i{{width:16px;height:16px;border-radius:50%;background:#C9C6C0;display:block}}.dots i.on{{background:{NAVY}}}
.lib{{letter-spacing:4px;font-size:28px;font-weight:500;color:#4A4F5C}}
.btn{{background:#fff;color:{NAVY};font-weight:600;font-size:60px;letter-spacing:4px;border-radius:80px;padding:34px 0;margin:0 184px}}"""
H=['<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap" rel="stylesheet"><style>'+css+'</style></head><body>']
H.append(f'''<div class="slide dark"><img class="logo" src="logo_white.png" style="width:150px;margin-top:86px">
<div class="brand" style="font-size:78px;margin-top:40px">{brand}</div>
<div class="kick" style="margin-top:236px">THE WEEK AHEAD</div>
<div class="it" style="margin-top:50px">Three events for<br>the week ahead...</div>
<div class="range" style="margin-top:56px">MON 21 DEC TO THU 24 DEC</div>
<div style="position:absolute;bottom:72px;left:0;right:0;letter-spacing:9px;font-size:40px;font-weight:600;color:#C9CEDB">SWIPE &nbsp;&#x27F6;</div></div>''')
for k,e in enumerate(ev):
    n=len(e['name']); fs=92 if n<=24 else (80 if n<=36 else 70)
    pills=''.join(f'<div class="pill" style="color:{c};border-color:{c}55"><i style="background:{c}"></i>{html.escape(t)}</div>' for t,c in e['pills'])
    dots=''.join(f'<i class="{"on" if j==k+1 else ""}"></i>' for j in range(5))
    H.append(f'''<div class="slide light"><div class="bar"><div class="brand">{brand}</div><div class="url">outandaboutmarin.com</div></div>
<div class="body"><div class="dh"><div class="dn">{e["day"]}</div><div class="dp">{e["date"]}</div></div>
<h2 style="font-size:{fs}px">{html.escape(e["name"])}</h2><div class="where">{html.escape(e["where"])}</div>
<div class="pills">{pills}</div><div class="time">{e["time"]}</div><div class="desc">{html.escape(e["desc"])}</div></div>
<div class="foot"><div class="dots">{dots}</div><div class="lib">LINK IN BIO</div></div></div>''')
H.append(f'''<div class="slide dark" style="text-align:left">
<div style="position:absolute;right:-10px;top:300px;width:430px;height:950px;transform:rotate(8deg);border:14px solid #05080F;border-radius:62px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 3px #3A4A72;background:#fff"><img src="app_home.png" style="width:100%;display:block"></div>
<div style="position:absolute;left:76px;top:80px;display:flex;align-items:center;gap:26px"><img src="logo_white.png" style="width:96px"><div class="brand" style="font-size:58px">{brand}</div></div>
<div style="position:absolute;left:76px;top:300px;width:540px">
<div style="font-family:'Playfair Display',serif;font-size:66px;line-height:1.2">Your resource for family fun and local things to do with kids!</div>
<div style="font-size:36px;line-height:1.45;color:#C9CEDB;margin-top:36px">Filter by town, ages, day and cost.</div>
<div style="background:#fff;color:{NAVY};font-weight:600;font-size:50px;letter-spacing:3px;border-radius:80px;padding:30px 0;text-align:center;margin-top:60px;width:500px">COMMENT &ldquo;OUT&rdquo;</div>
<div style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.3;margin-top:40px">and we'll send you the link to the web app!</div></div>
<div style="position:absolute;bottom:62px;left:76px;font-size:40px;font-weight:600;letter-spacing:1px">www.outandaboutmarin.com</div></div>''')
H.append('</body></html>')
open('deck.html','w',encoding='utf-8').write('\n'.join(H))

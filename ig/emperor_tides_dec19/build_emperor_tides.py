"""Emperor Tides flood post, Sat Dec 19 - Sun Dec 27 2026. Copied from build_flood_dec4.py (Prince Tides); nine compact
day rows per station, axis 6 AM - 4 PM, cover "The King Tides are here." with King struck out for Emperor (Alexandra 2026-12-13).
A day shows a closure when its high tide (NOAA + 1.50 ft, as on the Resources table) is 6.9 ft or more. Closure bar
(Alexandra 2026-12-03): 30 min before the high tide to 90 min after it, rounded to the nearest 5 minutes. Writes deck.html; render_slides.js makes PNGs.
Render order: slide-1 cover, 2 Manzanita, 3 Lucky Drive, 4 Flood Toolkit, 5 end."""
import json, math, datetime as dt, html, os
HERE=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.path.join(HERE,'..','..','tides.json')))
ADJ, THR, EXTRA = 1.5, 6.9, 90
DAYS=[dt.date(2026,12,d) for d in range(19,28)]
AX0, AX1 = 6, 16   # axis 6 AM - 4 PM
RED="#B3261E"
NAVY="#0E1C40"; BLUE="#123E78"; BG="#F3F2EE"; MUTED="#4A4F5C"
def pts(k):
    out=[]
    for d,rows in sorted(T['tides'][k].items()):
        for hm,typ,v in rows: out.append((dt.datetime.fromisoformat(d+'T'+hm),typ,v))
    return out
def r5(t):
    m=round((t.hour*60+t.minute+t.second/60)/5)*5
    return dt.datetime.combine(t.date(),dt.time())+dt.timedelta(minutes=m)
def fmt(t):
    h=t.hour%12 or 12; ap='AM' if t.hour<12 else 'PM'
    return f"{h} {ap}" if t.minute==0 else f"{h}:{t.minute:02d} {ap}"
def day_info(k,day):
    P=pts(k)
    cands=[i for i,(th,typ,vh) in enumerate(P) if typ=='H' and th.date()==day]
    for i in [max(cands,key=lambda j:P[j][2])]:   # the day's highest high
        th,typ,vh=P[i]; H=vh+ADJ
        if H<THR: return dict(high=th,h=H,closed=None)
        # Alexandra 2026-12-03: closure bar = 30 min before the high tide to 90 min after it
        a=r5(th-dt.timedelta(minutes=30)); b=r5(th+dt.timedelta(minutes=90))
        return dict(high=th,h=H,closed=(a,b))
def pct(t): return (t.hour+t.minute/60-AX0)/(AX1-AX0)*100
CSS=f"""@import url('https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,500;1,600&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#ccc}}
.slide{{width:1080px;height:1350px;background:{BG};position:relative;overflow:hidden;font-family:Jost,sans-serif;color:{NAVY};margin-bottom:20px}}
.kick{{font-weight:600;letter-spacing:7px;font-size:34px;color:{BLUE};display:flex;align-items:center;gap:18px}}
.kick:before{{content:'';width:26px;height:26px;border-radius:50%;background:{BLUE}}}
.pf{{font-family:'Playfair Display',serif}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:94px;background:{NAVY};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px}}
.brand{{font-family:'Playfair Display',serif;font-weight:700;font-size:44px}} .brand small{{font-family:Jost;font-weight:500;font-size:22px;letter-spacing:3px;margin:0 8px}}
.row{{display:flex;align-items:center;margin-top:16px}}
.dl{{width:150px}} .dl b{{font-family:'Playfair Display',serif;font-size:38px;font-weight:700;display:block;line-height:1}} .dl span{{font-size:19px;letter-spacing:3px;color:{MUTED}}}
.dr{{flex:1;min-width:0}} .lab{{font-size:24px;font-weight:500;white-space:nowrap}} .lab b{{color:{BLUE};font-weight:600}}
.track{{position:relative;height:24px;background:#E5E2DC;border-radius:12px;margin-top:8px;background-image:repeating-linear-gradient(90deg,transparent 0,transparent calc(20% - 2px),#D2CEC6 calc(20% - 2px),#D2CEC6 20%)}}
.bar{{position:absolute;top:0;height:24px;background:{BLUE};border-radius:12px}}
.hm{{position:absolute;top:-6px;width:12px;height:36px;background:#fff;border:3px solid {NAVY};border-radius:4px;transform:translateX(-6px)}}
.ticks{{position:relative;height:28px;margin-top:6px;font-size:19px;color:{MUTED}}} .ticks span{{position:absolute;white-space:nowrap}}
"""
def ticks():
    out=''
    for h in range(int(AX0),int(AX1)+1,2):   # hourly labels; the right edge is unlabelled when it falls on a half hour
        x=(h-AX0)/(AX1-AX0)*100; tr='0' if h==AX0 else ('-100%' if h==AX1 else '-50%')
        out+=f'<span style="left:{x:.2f}%;transform:translateX({tr})">{fmt(dt.datetime(2026,1,1,h))}</span>'
    return out
def station_slide(k,name,where):
    rows=''
    for d in DAYS:
        info=day_info(k,d); hi=info['high']
        if info['closed']:
            a,b=info['closed']; lab=f'<b>Closed* {fmt(a)} – {fmt(b)}</b> · High tide {fmt(hi)} · {info["h"]:.1f} ft'
            l=max(pct(a),0); r=min(pct(b),100)
            bar=f'<div class="bar" style="left:{l:.2f}%;width:{r-l:.2f}%"></div>'
        else:
            lab=f'<b>No closure expected</b> · High tide {fmt(hi)} · {info["h"]:.1f} ft'; bar=''
        rows+=f'''<div class="row"><div class="dl"><b>{d.strftime('%a')}</b><span>{d.strftime('%b').upper()} {d.day}</span></div>
<div class="dr"><div class="lab">{lab}</div><div class="track">{bar}<div class="hm" style="left:{pct(hi):.2f}%"></div></div></div></div>'''
    return f'''<div class="slide" style="padding:62px 72px 0">
<div class="kick">EMPEROR TIDE WATCH</div>
<div class="pf" style="font-size:96px;font-weight:700;line-height:1.1;margin-top:14px">{name}</div>
<div style="font-size:30px;color:{MUTED};margin-top:6px">{where} · Sat Dec 19 – Sun Dec 27</div>
<div style="margin-top:14px">{rows}</div>
<div style="display:flex;margin-top:8px"><div style="width:150px"></div><div class="ticks" style="flex:1">{ticks()}</div></div>
<div style="display:flex;gap:44px;align-items:center;margin-top:26px;font-size:26px;color:{MUTED}">
<span style="display:flex;align-items:center;gap:14px"><i style="display:inline-block;width:56px;height:24px;border-radius:12px;background:{BLUE}"></i>*Estimated closure</span>
<span style="display:flex;align-items:center;gap:14px"><i style="display:inline-block;width:14px;height:34px;border:3px solid {NAVY};border-radius:4px;background:#fff"></i>High tide</span></div>
<div style="font-size:22px;color:{MUTED};margin-top:18px;line-height:1.45">*Est. closures/significant flooding when tides are 6.9 ft or higher. The tide values from the standard tide tables have been amplified to account for the El Niño Kelvin Wave and general sea level rise. Please reference the WET app for more current and precise values.</div>
<div class="foot"><div class="brand">Out<small>AND</small>About Marin</div></div></div>'''
cover=f'''<div class="slide" style="padding:72px 88px 0">
<div style="font-weight:600;letter-spacing:7px;font-size:34px;color:{BLUE}">SWIPE BEFORE YOU DRIVE →</div>
<div class="kick" style="margin-top:70px">EMPEROR TIDE ALERT!</div>
<div class="pf" style="font-size:124px;font-weight:700;line-height:1.08;margin-top:120px;position:relative">The <span style="position:relative;display:inline-block">King<span style="position:absolute;left:-6px;right:-6px;top:54%;height:11px;background:{RED};border-radius:6px;transform:rotate(-4deg)"></span><span style="position:absolute;left:-30px;bottom:96%;font-style:italic;font-weight:600;font-size:104px;color:{RED};transform:rotate(-6deg);white-space:nowrap">Emperor</span></span><br><i style="font-weight:500;color:{BLUE}">Tides are here.</i></div>
<div class="pf" style="font-size:50px;font-style:italic;font-weight:500;color:{BLUE};margin-top:30px;line-height:1.25">Bigger than the November tides,<br>right in the middle of the holidays.</div>
<div class="pf" style="font-size:80px;font-weight:700;margin-top:50px">Sat Dec 19 – Sun Dec 27</div>
<div style="font-size:44px;color:{MUTED};margin-top:28px;line-height:1.5">High tides could flood <b style="color:{NAVY};font-weight:600">Manzanita</b><br>and <b style="color:{NAVY};font-weight:600">Lucky Drive</b> every day.<br>Here’s when to steer clear.</div>
<svg style="position:absolute;left:0;bottom:0" width="1080" height="160"><path d="M0 60 Q270 0 540 50 T1080 40 V160 H0Z" fill="#DCE1E7"/><path d="M0 100 Q300 50 560 95 T1080 90 V160 H0Z" fill="#B9C5D2"/></svg>
<div style="position:absolute;left:88px;right:88px;bottom:40px;display:flex;justify-content:space-between;align-items:center">
<div class="brand" style="color:{NAVY}">Out<small>AND</small>About Marin</div><div style="font-size:28px;letter-spacing:2px;color:{MUTED}">outandaboutmarin.com</div></div></div>'''
# End slide: Template A phone end slide (Alexandra 2026-12-13), copied from templates/template_a/build_template_a_week_ahead.py
BR='<span style="font-family:\'Playfair Display\',serif;font-weight:700;display:inline-flex;align-items:baseline;gap:22px;white-space:nowrap;font-size:58px">Out<small style="font-family:Jost,sans-serif;font-weight:500;letter-spacing:3px;font-size:.42em;margin:0">AND</small>About Marin</span>'
end=f'''<div class="slide" style="background:{NAVY};color:#fff;text-align:left">
<div style="position:absolute;right:-10px;top:300px;width:430px;height:950px;transform:rotate(8deg);border:14px solid #05080F;border-radius:62px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 3px #3A4A72;background:#fff"><img src="app_home.png" style="width:100%;display:block"></div>
<div style="position:absolute;left:76px;top:80px;display:flex;align-items:center;gap:26px"><img src="logo_white.png" style="width:96px">{BR}</div>
<div style="position:absolute;left:76px;top:300px;width:540px">
<div style="font-family:'Playfair Display',serif;font-size:66px;line-height:1.2">Your resource for family fun and local things to do with kids!</div>
<div style="font-size:36px;line-height:1.45;color:#C9CEDB;margin-top:36px">Filter by town, ages, day and cost.</div>
<div style="background:#fff;color:{NAVY};font-weight:600;font-size:50px;letter-spacing:3px;border-radius:80px;padding:30px 0;text-align:center;margin-top:60px;width:500px">COMMENT &ldquo;OUT&rdquo;</div>
<div style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.3;margin-top:40px">and we'll send you the link to the web app!</div></div>
<div style="position:absolute;bottom:62px;left:76px;font-size:40px;font-weight:600;letter-spacing:1px">www.outandaboutmarin.com</div></div>'''
def card(icon,title,text,link):
    return f'''<div style="display:flex;gap:34px;align-items:center;background:#fff;border:2px solid #E5E2DC;border-radius:30px;padding:20px 32px;margin-top:18px">
<div style="flex:none;width:92px;height:92px;border-radius:50%;background:{NAVY};display:flex;align-items:center;justify-content:center">{icon}</div>
<div><div class="pf" style="font-size:37px;font-weight:700;line-height:1.15">{title}</div>
<div style="font-size:24px;color:{MUTED};line-height:1.35;margin-top:4px">{text}</div>
<div style="font-size:25px;font-weight:600;color:{BLUE};margin-top:6px;display:inline-block;border-bottom:3px solid #C9D3E0">{link}</div></div></div>'''
SV='width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
I_PHONE=f'<svg {SV}><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10 6.5c1-.8 3-.8 4 0M10 9.5c1 .8 3 .8 4 0M10.5 18h3"/></svg>'
I_CAM=f'<svg {SV}><rect x="3" y="7" width="12" height="10" rx="2"/><path d="M15 10.5 21 7v10l-6-3.5"/></svg>'
I_BELL=f'<svg {SV}><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>'
I_WAVE=f'<svg {SV}><path d="M3 10c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M3 15c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M12 3v4"/></svg>'
toolkit=f'''<div class="slide" style="padding:64px 72px 0">
<div class="kick">FLOOD TOOLKIT</div>
<div class="pf" style="font-size:62px;font-weight:700;line-height:1.12;margin-top:14px">Self-serve, <i style="font-weight:500;color:{BLUE}">real-time</i><br>resources for tide flooding</div>
<div style="margin-top:10px">
{card(I_PHONE,'Weather, Event, Tide (WET) App','Flood alerts for Gate 6½, Manzanita, Lucky Drive and more. Formerly MarinFlood.','weathereventtide.com')}
{card(I_WAVE,'Tideline Marin','Free forecast of when 17 Marin flood spots will flood or close, with alerts.','tidelinemarin.com')}
{card(I_CAM,'101N Manzanita Exit Webcam','Live views of the freeway ramp and Shoreline Hwy in Mill Valley.','clubevexia.com/live-web-cams')}
{card(I_BELL,'King Tide Alert','Free emails 7 days and 48 hours before the Sausalito Bay Trail floods.','kingtidealert.com')}
</div>
<div class="pf" style="text-align:center;font-size:40px;font-style:italic;font-weight:500;color:{BLUE};margin-top:26px;line-height:1.3">Bookmark these now.<br><b style="font-style:normal;font-weight:700;color:{NAVY}">Thank yourself Christmas morning.</b></div>
<div class="foot"><div class="brand">Out<small>AND</small>About Marin</div><div style="font-size:26px;letter-spacing:2px;color:#C9D3E0">outandaboutmarin.com</div></div></div>'''
slides=[cover, station_slide('tam','Manzanita','Shoreline Hwy at Hwy 101 · Mill Valley'),
        station_slide('corte','Lucky Drive','Lucky Drive at Hwy 101 · Larkspur'), toolkit, end]
open(os.path.join(HERE,'deck.html'),'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>')
for k,n in (('tam','Manzanita'),('corte','Lucky Drive')):
    for d in DAYS:
        i=day_info(k,d); print(n,d,i['closed'] and tuple(fmt(x) for x in i['closed']),fmt(i['high']),round(i['h'],1))

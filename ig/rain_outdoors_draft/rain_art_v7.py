# v7 cover art (2026-12-29): flat shapes in a few yellows, a slightly hand-drawn ink line, no gradients or gloss.
INK="#1A2238"; Y="#F5C42C"; YD="#E2A51A"; YL="#FBE17C"; LEAF="#6E9A55"; LEAFD="#4E7A3E"; STEM="#7A5530"
ROUGH='<filter id="rough" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>'
L='stroke="%s" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'%INK
# lemon about 300 wide: rounded body with a small nub at each end, a flat shade crescent and one leaf on a short stem
LEMON=f'''<g filter="url(#rough)">
<path d="M-142 4 C-150 0 -152 -8 -146 -12 C-140 -16 -134 -18 -128 -26 C-102 -82 -38 -100 18 -96 C80 -92 122 -62 132 -22 C136 -16 142 -12 148 -10 C154 -6 154 4 148 8 C142 12 138 16 134 24 C116 74 58 98 0 96 C-62 94 -112 66 -128 28 C-132 20 -136 10 -142 4 Z" fill="{Y}" {L}/>
<path d="M-118 34 C-96 74 -46 90 2 88 C54 86 102 66 122 30 C96 56 50 72 0 72 C-50 72 -94 58 -118 34 Z" fill="{YD}"/>
<path d="M-70 -62 C-48 -76 -18 -82 12 -80" fill="none" stroke="{YL}" stroke-width="9" stroke-linecap="round"/>
<g fill="{YD}" opacity=".7"><circle cx="-40" cy="-20" r="2.6"/><circle cx="10" cy="-40" r="2.4"/><circle cx="54" cy="-8" r="2.6"/><circle cx="-6" cy="22" r="2.4"/><circle cx="-80" cy="8" r="2.2"/><circle cx="82" cy="30" r="2.2"/></g>
<path d="M146 -6 C160 -12 168 -24 174 -38" fill="none" stroke="{STEM}" stroke-width="7" stroke-linecap="round"/>
<path d="M170 -32 C178 -76 214 -100 252 -102 C246 -60 214 -36 170 -32 Z" fill="{LEAF}" {L}/>
<path d="M172 -34 C196 -56 222 -80 246 -98" fill="none" stroke="{LEAFD}" stroke-width="3.5" stroke-linecap="round"/>
</g>'''
def BOOT(flip=False):
    # side view, toe to the right; flat yellow, darker flat shade on the back, plain sole, pull tab at the back of the cuff
    s=-1 if flip else 1
    return f'''<g filter="url(#rough)" transform="scale({s},1)">
<path d="M-6 -10 L-6 -46 C-6 -56 18 -56 18 -46 L18 -10" fill="{YD}" {L}/>
<rect x="-1" y="-42" width="14" height="14" rx="6" fill="#0E1C40"/>
<path d="M-10 0 C-10 80 -8 170 -6 236 L-6 252 L206 252 C214 230 204 210 176 200 C148 192 126 182 122 160 C118 110 120 50 122 0 Z" fill="{Y}" {L}/>
<path d="M-10 0 C-10 80 -8 170 -6 236 L-6 252 L22 252 C20 190 18 100 18 0 Z" fill="{YD}"/>
<path d="M122 160 C126 182 148 192 176 200 C196 206 206 216 206 230 C190 218 164 214 142 208 C126 202 118 186 118 168 Z" fill="{YD}" opacity=".8"/>
<ellipse cx="56" cy="0" rx="66" ry="14" fill="{YL}" {L}/>
<ellipse cx="56" cy="2" rx="52" ry="8" fill="#6B4A10"/>
<path d="M44 30 L44 150" stroke="{YL}" stroke-width="8" stroke-linecap="round"/>
<path d="M-12 252 L208 252 C214 252 216 270 208 274 L-8 274 C-16 272 -16 254 -12 252 Z" fill="#3A4060" {L}/>
</g>'''
def ART():
    # its own band across the cover: tilted boot, upright boot, then the lemon resting beside them; raindrops above
    drops="".join(f'<path d="M{x} {y} q-11 21 0 27 q11 -6 0 -27z" fill="#8C9BC2"/>' for x,y in [(150,-30),(300,-60),(470,-20),(640,-70),(820,-40),(905,40),(80,60)])
    return f'''<defs>{ROUGH}</defs>{drops}
<ellipse cx="470" cy="324" rx="430" ry="20" fill="#2A3A66"/>
<g transform="translate(110,62) rotate(12 206 274)">{BOOT()}</g>
<g transform="translate(370,64)">{BOOT()}</g>
<g transform="translate(745,250) rotate(-8) scale(.92)">{LEMON}</g>'''

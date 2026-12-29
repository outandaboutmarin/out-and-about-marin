# v10 cover art (2026-12-29): v2 layout (art top right), flat yellow boots and lemon; flat fills only, no outlines or shading
Y="#F5C42C"; YD="#E0A417"; LEAF="#6E9A55"; STEM="#7A5530"; NAVY="#0E1C40"
def boot(tilt=0):
    return f'''<g transform="rotate({tilt} 206 274)">
<path d="M-4 -6 L-4 -44 C-4 -58 22 -58 22 -44 L22 -6 Z" fill="{YD}"/>
<path fill="{Y}" d="M-12 -6 C-12 80 -10 170 -8 236 L-8 274 L210 274 C220 274 222 248 212 228 C200 206 178 200 156 196 C132 192 122 178 120 158 C116 108 118 46 120 -6 Z"/>
<path fill="{YD}" d="M-8 246 L214 246 C220 254 220 268 210 274 L-8 274 Z"/>
<path d="M-6 8 C30 22 80 22 114 8" fill="none" stroke="{YD}" stroke-width="9" stroke-linecap="round"/>
</g>'''
LEMON=f'''<path fill="{Y}" d="M-142 4 C-150 0 -152 -8 -146 -12 C-140 -16 -134 -18 -128 -26 C-102 -82 -38 -100 18 -96 C80 -92 122 -62 132 -22 C136 -16 142 -12 148 -10 C154 -6 154 4 148 8 C142 12 138 16 134 24 C116 74 58 98 0 96 C-62 94 -112 66 -128 28 C-132 20 -136 10 -142 4 Z"/>
<path d="M148 -4 C160 -10 168 -22 174 -36" fill="none" stroke="{STEM}" stroke-width="8" stroke-linecap="round"/>
<path fill="{LEAF}" d="M170 -30 C178 -76 214 -100 254 -102 C248 -60 214 -34 170 -30 Z"/>'''
def drop(x,y): return f'<path d="M{x} {y} q-10 19 0 25 q10 -6 0 -25z" fill="#7383AD" opacity=".8"/>'
def ART():
    return ("".join(drop(x,y) for x,y in [(700,120),(790,60),(880,120),(960,70),(1010,330),(740,250),(660,380)])
            +'<ellipse cx="590" cy="432" rx="175" ry="14" fill="#3A4A72" opacity=".85"/>'
            +f'<g transform="translate(450,232) scale(.62)">{boot(-8)}</g><g transform="translate(600,250) scale(.62)">{boot(0)}</g>'
            +f'<g transform="translate(860,292) rotate(-18) scale(.6)">{LEMON}</g>')

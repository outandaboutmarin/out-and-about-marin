# v8 cover art (2026-12-29): flat gray silhouettes in the Nov 22 umbrella style (one fill, #333F5D, no outline)
G="#333F5D"
def boot(tilt=0):
    # side-view rain boot, toe to the right, pull tab at the back of the cuff, plain sole
    return f'''<g transform="rotate({tilt} 206 274)" fill="{G}">
<path d="M-4 -6 L-4 -44 C-4 -58 22 -58 22 -44 L22 -6 Z"/>
<path d="M-12 -6 C-12 80 -10 170 -8 236 L-8 274 L210 274 C220 274 222 248 212 228 C200 206 178 200 156 196 C132 192 122 178 120 158 C116 108 118 46 120 -6 Z"/>
<path d="M-12 246 L214 246" stroke="#0E1C40" stroke-width="9"/>
<path d="M-6 8 C30 22 80 22 114 8" fill="none" stroke="#0E1C40" stroke-width="9" stroke-linecap="round"/>
</g>'''
LEMON=f'''<path fill="{G}" d="M-142 4 C-150 0 -152 -8 -146 -12 C-140 -16 -134 -18 -128 -26 C-102 -82 -38 -100 18 -96 C80 -92 122 -62 132 -22 C136 -16 142 -12 148 -10 C154 -6 154 4 148 8 C142 12 138 16 134 24 C116 74 58 98 0 96 C-62 94 -112 66 -128 28 C-132 20 -136 10 -142 4 Z"/>
<path d="M148 -4 C160 -10 168 -22 174 -36" fill="none" stroke="{G}" stroke-width="9" stroke-linecap="round"/>
<path fill="{G}" d="M170 -30 C178 -76 214 -100 254 -102 C248 -60 214 -34 170 -30 Z"/>'''
def drop(x,y,s=1): return f'<path transform="translate({x},{y}) scale({s})" d="M0 0 C-10 22 -14 30 -14 38 A14 14 0 0 0 14 38 C14 30 10 22 0 0Z" fill="{G}"/>'
def ART():
    return (f'<g transform="translate(486,96) scale(1.1)">{boot(-10)}</g>'
            f'<g transform="translate(800,60) scale(1.1)">{boot(0)}</g>'
            f'<g transform="translate(905,700) rotate(-14) scale(1.25)">{LEMON}</g>'
            +drop(470,470)+drop(990,470)+drop(1045,620)+drop(560,640)+drop(1000,860)+drop(700,960,.8))

def ART_BAND():
    # v9: the same flat gray shapes, sized for v7's art band (about 1000 x 400)
    return (f'<g transform="translate(70,96) scale(.95)">{boot(-10)}</g>'
            f'<g transform="translate(360,80) scale(.95)">{boot(0)}</g>'
            f'<g transform="translate(790,250) rotate(-8) scale(.9)">{LEMON}</g>'
            +drop(150,-40,.8)+drop(330,-20,.8)+drop(640,-50,.8)+drop(860,20,.8)+drop(940,120,.8)+drop(620,140,.8))

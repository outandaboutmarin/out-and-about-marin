LEMON='''<g>
<defs>
<radialGradient id="lg" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#FFF6A8"/><stop offset=".35" stop-color="#FBE04A"/><stop offset=".8" stop-color="#EDB81C"/><stop offset="1" stop-color="#C98E0C"/></radialGradient>
<radialGradient id="lh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="lf1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6FAE4E"/><stop offset="1" stop-color="#2F6B2C"/></linearGradient>
<linearGradient id="lf2" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E9E43"/><stop offset="1" stop-color="#24561F"/></linearGradient>
<pattern id="dimp" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="3" r="1.1" fill="#B8860B" opacity=".18"/><circle cx="6.5" cy="7" r=".9" fill="#B8860B" opacity=".14"/></pattern>
</defs>
<!-- body: fuller in the middle, a nipple at the blossom end (left), a shoulder at the stem end (right) -->
<path id="lb" d="M-150 6 C-168 2 -172 -8 -160 -12 C-150 -16 -142 -22 -136 -36 C-112 -96 -40 -112 20 -108 C86 -104 132 -70 146 -30 C150 -20 156 -14 162 -10 C170 -4 168 8 158 12 C150 16 146 26 140 38 C120 88 56 112 -6 110 C-70 108 -124 78 -140 30 C-143 20 -146 10 -150 6 Z" fill="url(#lg)"/>
<path d="M-150 6 C-168 2 -172 -8 -160 -12 C-150 -16 -142 -22 -136 -36 C-112 -96 -40 -112 20 -108 C86 -104 132 -70 146 -30 C150 -20 156 -14 162 -10 C170 -4 168 8 158 12 C150 16 146 26 140 38 C120 88 56 112 -6 110 C-70 108 -124 78 -140 30 C-143 20 -146 10 -150 6 Z" fill="url(#dimp)"/>
<ellipse cx="-40" cy="-58" rx="62" ry="22" fill="url(#lh)" transform="rotate(-12 -40 -58)"/>
<ellipse cx="-92" cy="-34" rx="12" ry="7" fill="#fff" opacity=".55" transform="rotate(-30 -92 -34)"/>
<!-- stem button + twig -->
<circle cx="164" cy="-2" r="8" fill="#8A9A3A"/>
<path d="M166 -4 C182 -10 196 -22 210 -40" fill="none" stroke="#6B4A2E" stroke-width="8" stroke-linecap="round"/>
<path d="M196 -24 C206 -78 254 -104 300 -100 C292 -52 252 -24 196 -24 Z" fill="url(#lf1)"/>
<path d="M196 -24 C230 -48 262 -72 296 -98" fill="none" stroke="#CFE6B4" stroke-width="3" opacity=".8"/>
<path d="M204 -34 C236 -2 276 4 310 -12 C286 -46 246 -54 204 -34 Z" fill="url(#lf2)"/>
<path d="M204 -34 C240 -26 276 -18 308 -12" fill="none" stroke="#BFDDA4" stroke-width="3" opacity=".7"/>
</g>'''
def BOOT(uid):
    return f'''<g>
<defs>
<linearGradient id="bs{uid}" x1="0" x2="1"><stop offset="0" stop-color="#E7A80A"/><stop offset=".18" stop-color="#FFD42A"/><stop offset=".42" stop-color="#FFE466"/><stop offset=".7" stop-color="#F9C61A"/><stop offset="1" stop-color="#D99A06"/></linearGradient>
<linearGradient id="bt{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE15A"/><stop offset="1" stop-color="#E5A70A"/></linearGradient>
<linearGradient id="bsole{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B4660"/><stop offset="1" stop-color="#1D2438"/></linearGradient>
</defs>
<!-- pull handles: rubber loops at the top front and back -->
<path d="M6 30 C-34 26 -38 -14 -4 -8" fill="none" stroke="#D99A06" stroke-width="13" stroke-linecap="round"/>
<path d="M120 30 C160 26 164 -14 130 -8" fill="none" stroke="#C88A05" stroke-width="13" stroke-linecap="round"/>
<!-- shaft + foot (side view, toe to the right) -->
<path d="M0 0 C2 70 6 150 8 230 C8 262 14 280 40 286 L176 290 C214 292 232 272 226 248 C220 224 196 212 160 206 C140 202 128 190 126 168 C124 110 124 50 126 0 Z" fill="url(#bs{uid})"/>
<!-- toe bump + foot shading -->
<path d="M126 168 C128 190 140 202 160 206 C196 212 220 224 226 248 C214 236 186 228 150 226 C130 224 118 206 116 180 Z" fill="#C98B05" opacity=".35"/>
<!-- top opening -->
<ellipse cx="63" cy="0" rx="63" ry="15" fill="url(#bt{uid})"/>
<ellipse cx="63" cy="2" rx="52" ry="9" fill="#5A3E06" opacity=".85"/>
<!-- gloss highlight -->
<path d="M34 26 C36 100 38 170 40 240" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".55"/>
<path d="M52 30 C54 90 55 140 56 180" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".35"/>
<path d="M170 226 C188 228 204 234 212 244" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".5"/>
<!-- sole with heel and tread -->
<path d="M4 282 C10 296 22 302 44 302 L184 304 C212 304 232 292 234 272 L236 284 C238 306 220 322 186 322 L120 322 L114 312 L74 312 L68 322 L30 322 C12 322 2 310 4 282 Z" fill="url(#bsole{uid})"/>
<path d="M20 322 v-7 M44 322 v-7 M140 322 v-7 M164 322 v-7 M188 322 v-7 M212 318 v-7" stroke="#0E1424" stroke-width="5"/>
</g>'''
if __name__=='__main__':
    open('art_test.html','w').write(f'''<html><body style="margin:0;background:#0E1C40"><svg width="1000" height="600">
<g transform="translate(330,200)">{LEMON}</g>
<g transform="translate(560,190) scale(.9)">{BOOT('a')}</g><g transform="translate(760,210) scale(.9)">{BOOT('b')}</g>
</svg></body></html>''')

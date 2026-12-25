"""Drawings for the "AI and simulation" deck (lesson 12) -> exercises/slides/svg/ai-*.svg. Run from the repo root."""
F='font-family="Heebo,Arial,sans-serif"'
P,T,C,A,W,M='#22324A','#7FC1C9','#E08A7B','#F0B35A','#F3EEE4','#9AA3B2'
def tx(x,y,s,z=30,c=W,w=500,a='middle',ex='direction="rtl"'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}" {F} {ex}>{s}</text>'
def wrap(w,h,b,l): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{l}">{b}</svg>'
def save(n,s): open(f'exercises/slides/svg/{n}.svg','w').write(s)
def ln(d,c=W,w=4,f='none',ex=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def g(x,y,b,s=1): return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def robot(c=T):
    return (ln('M0 -62V-78',c)+f'<circle cx="0" cy="-83" r="6" fill="{A}"/>'
     f'<rect x="-30" y="-62" width="60" height="42" rx="10" fill="{P}" stroke="{c}" stroke-width="4"/><circle cx="-12" cy="-41" r="5.5" fill="{W}"/><circle cx="12" cy="-41" r="5.5" fill="{W}"/>'
     f'<rect x="-24" y="-16" width="48" height="42" rx="7" fill="{P}" stroke="{c}" stroke-width="4"/>'+ln('M-26 -6L-46 12M26 -6L48 -14',c)
     +f'<circle cx="-14" cy="36" r="9" fill="{P}" stroke="{c}" stroke-width="4"/><circle cx="14" cy="36" r="9" fill="{P}" stroke="{c}" stroke-width="4"/>')
def person(c): return f'<circle cx="0" cy="-20" r="10" fill="{c}"/><path d="M-15 16C-15 -10 15 -10 15 16Z" fill="{c}"/>'
def cone(): return f'<path d="M-13 14L0 -22L13 14Z" fill="{A}"/><rect x="-19" y="13" width="38" height="6" rx="2" fill="{A}"/><path d="M-6.500 -4H6.500" stroke="{W}" stroke-width="5"/>'
# scenes in a 300x210 box
def arena():
    b=f'<ellipse cx="150" cy="138" rx="140" ry="62" fill="#1E2B40" stroke="{M}" stroke-width="4"/><ellipse cx="150" cy="138" rx="104" ry="42" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="7 8"/>'
    b+=g(62,140,cone(),.95)+g(238,150,cone(),.95)+g(205,103,cone(),.7)
    return b+g(138,112,robot(),1.05)+f'<circle cx="193" cy="163" r="13" fill="{C}"/>'
def trial():
    b=f'<rect x="4" y="16" width="138" height="180" rx="14" fill="#1E2B40" stroke="{M}" stroke-width="3"/><rect x="158" y="16" width="138" height="180" rx="14" fill="#1E2B40" stroke="{M}" stroke-width="3"/>'
    for ox,c in((4,M),(158,T)):
        for r in range(2):
            for k in range(3): b+=g(ox+29+k*40,122+r*50,person(c),.95)
    b+=f'<g transform="translate(227 52) rotate(-25)"><rect x="-30" y="-13" width="60" height="26" rx="13" fill="{W}"/><path d="M0 -13H17A13 13 0 0 1 17 13H0Z" fill="{C}"/></g>'
    return b+f'<circle cx="73" cy="52" r="17" fill="none" stroke="{M}" stroke-width="4" stroke-dasharray="6 7"/>'
def society():
    b=''
    import random; r=random.Random(4)
    for row in range(3):
        for k in range(7): b+=g(24+k*42,118+row*37,person([T,C,A][r.randrange(3)]),.88)
    b+=f'<rect x="104" y="34" width="92" height="58" rx="7" fill="{P}" stroke="{W}" stroke-width="4"/>'+ln('M130 36H170',W,6)
    return b+f'<rect x="134" y="2" width="32" height="34" rx="3" fill="{W}"/>'+ln('M142 18l6 7l11 -14','#22324A',4)
def monitor(sc): return (f'<rect x="0" y="0" width="330" height="228" rx="16" fill="#141C2B" stroke="{A}" stroke-width="6"/>'+g(27,16,sc,.92)
    +ln('M165 231V256M115 258H215',A,7))
SC=[arena(),trial(),society()]; XS=[770,400,30]
# B: two events
def card(x,big,l1,l2,c):
    return f'<rect x="{x}" y="6" width="520" height="250" rx="22" fill="{P}" stroke="{c}" stroke-width="4"/>'+tx(x+260,112,big,86,c,800,ex='direction="ltr"')+tx(x+260,170,l1,36,W,700)+tx(x+260,222,l2,27,M,400)
save('ai-math',wrap(1100,262,card(576,'722','מאמרי מתמטיקה ביום אחד','OpenAI, אוקטובר 2026 · ״mathpocalypse״',A)+card(4,'17,000,000','שורות קוד: הוכחה להשערת רימן','Levent Alpöge ו־Claude, נובמבר 2026',T),'722 מאמרים ביום אחד; הוכחה בת 17 מיליון שורות להשערת רימן'))
# C-E: one picture, growing. Scenes live in a 300x210 box, scaled .75, same place on all three slides
def pill(): return f'<g transform="rotate(-25)"><rect x="-44" y="-19" width="88" height="38" rx="19" fill="{W}"/><path d="M0 -19H25A19 19 0 0 1 25 19H0Z" fill="{C}"/></g>'
ICON=[g(150,118,robot(C),1.25), g(150,110,pill(),1.1), g(118,96,person(C),1.7)+g(182,96,person(A),1.7)+g(150,138,person(T),1.7)]
def back(k):
    if k==0: return (f'<ellipse cx="150" cy="150" rx="146" ry="56" fill="#1E2B40" stroke="{M}" stroke-width="4"/><ellipse cx="150" cy="150" rx="112" ry="38" fill="none" stroke="{M}" stroke-width="2.5" stroke-dasharray="7 8"/>'
        +g(48,146,cone(),1.05)+g(252,140,cone(),1.05)+g(92,178,cone(),1.05)+f'<circle cx="215" cy="176" r="15" fill="{T}"/>')
    if k==1:
        b=''.join(f'<rect x="{x}" y="14" width="88" height="186" rx="14" fill="#1E2B40" stroke="{c}" stroke-width="4"/>' for x,c in((2,M),(210,T)))
        for x,c in((2,M),(210,T)):
            for r in range(3):
                for q in range(2): b+=g(x+24+q*40,58+r*55,person(c),1.1)
        return b+ln('M150 62C158 34 176 30 196 34',T,5)+ln('M184 22L198 34L184 46',T,5)
    b=''
    for r in range(3):
        for q in (0,1,2,4.6,5.6,6.6):
            x=22+q*38.8
            if q<3 and r<2 and q==2: continue
            if q==4.6 and r<2: continue
            b+=g(x,64+r*58,person([M,'#5F7796'][int(q+r)%2]),1.05)
    return b+f'<rect x="112" y="20" width="76" height="44" rx="6" fill="{P}" stroke="{W}" stroke-width="4"/>'+ln('M132 22H168',W,6)+f'<rect x="136" y="-10" width="28" height="30" rx="3" fill="{W}"/>'+ln('M143 5l5 6l9 -12','#22324A',4)
CX=[945,570,190]; SY=84
def scene(k,b): return g(CX[k]-165,SY,b,1.1)
sack=g(455,0,f'<path d="M905 118C815 190 790 400 860 432H1050C1120 400 1095 190 1005 118Z" fill="{P}" stroke="{T}" stroke-width="5"/>'
 +ln('M905 118C935 132 975 132 1005 118M905 118C888 90 896 72 910 64C930 80 942 64 955 74C968 64 980 80 1000 64C1014 72 1022 90 1005 118',T,5,P)
 +tx(955,262,'∑ π √',62,T,700,ex='direction="ltr"')+tx(955,330,'מתמטיקה',38,W,800)+tx(955,372,'מחשב בודק כל שלב',23,M,400))
code=(f'<g transform="translate(1242 222) rotate(-7)"><rect x="-62" y="-46" width="124" height="90" rx="12" fill="#141C2B" stroke="{A}" stroke-width="5"/>'+tx(0,13,'&lt;/&gt;',42,A,800,ex='direction="ltr"')+'</g>'
 +tx(1180,330,'קוד',38,W,800)+tx(1172,372,'כמעט: בדיקות',23,M,400)+tx(1172,400,'אוטומטיות',23,M,400))
carrot=(ln('M0 -34C-14 -52 -6 -58 0 -40C2 -62 14 -60 4 -38C18 -52 22 -42 6 -32','#4FA66A',5)+f'<path d="M-16 -30C-10 -40 14 -40 18 -30C18 -8 8 22 0 36C-8 22 -18 -8 -16 -30Z" fill="{A}"/>'+ln('M-10 -16H0M4 -2H11M-6 8H1','#B97A22',3))
stick=ln('M-24 32L22 -32','#A9794B',13)+ln('M-4 5L-18 -4','#A9794B',8)
train=g(1200,76,carrot,1.15)+g(1285,76,stick,1.15)
LY=330
def pic(n,labels,bk,fr,dim,extra,al):
    o=f'<g opacity="{dim}">'+sack+code+train+'</g>'
    for k in range(3):
        if fr:
            x=CX[k]-178;o+=f'<rect x="{x}" y="60" width="356" height="262" rx="14" fill="#141C2B" stroke="{A}" stroke-width="6"/>'+ln(f'M{CX[k]} 325V340M{CX[k]-45} 342H{CX[k]+45}',A,6)
        o+=scene(k,(back(k) if bk else '')+ICON[k])+tx(CX[k],384,labels[k],36,W,700)
    save(n,wrap(1560,450,o+extra,al))
pic('ai-sack',['רובוטים','רפואה','חברה'],0,0,1,'','שק הדברים שמחשב יכול לבדוק לבד: מתמטיקה בפנים, קוד כמעט, השאר בחוץ')
pic('ai-world',['לשחק עם הרובוט','לעשות ניסוי קליני','לנסות על חברה שלמה'],1,0,.28,'','זירת רובוטים, ניסוי קליני, חברה שלמה')
arrow=ln('M190 44C440 6 860 6 1140 50',T,8)+ln('M1118 26L1144 51L1110 64',T,8)
pic('ai-sim',['העולם הפיזי','גוף האדם','חברה ופוליטיקה'],1,1,1,arrow+tx(CX[0],424,'מולקולות: אולי על מחשב קוונטי',25,M,400),'אותם שלושה דברים, בתוך מחשב, בדרך אל השק')

# F: dyes
def vial(x,c,l): return f'<path d="M{x-22} 20V118A22 22 0 0 0 {x+22} 118V20" fill="none" stroke="{W}" stroke-width="4"/><path d="M{x-19} 58V118A19 19 0 0 0 {x+19} 118V58Z" fill="{c}"/>'+ln(f'M{x-29} 20H{x+29}')
b=''.join(vial(x,c,'') for x,c in((1040,'#D9534F'),(965,'#4FA66A'),(890,'#4A78C9'),(815,'#CFE3EA')))
b+=ln('M765 82H705',M,6)+ln('M718 68L702 82L718 96',M,6)+g(620,104,robot(),1.0)+ln('M530 82H470',M,6)+ln('M483 68L467 82L483 96',M,6)
b+=f'<circle cx="395" cy="82" r="52" fill="#8A6FA8" stroke="{W}" stroke-width="4"/>'+tx(300,100,'=?',56,A,800,ex='direction="ltr"')+f'<rect x="150" y="30" width="104" height="104" rx="12" fill="#9A6A9C" stroke="{W}" stroke-width="4"/>'
b+=tx(928,184,'אדום, ירוק, כחול, מים',27,M,400)+tx(620,184,'סוכן AI',27,M,400)+tx(395,184,'מה שיצא',27,M,400)+tx(202,184,'הגוון המבוקש',27,M,400)
save('ai-dyes',wrap(1100,195,b,'סוכן AI מערבב צבעים כדי להגיע לגוון מבוקש'))

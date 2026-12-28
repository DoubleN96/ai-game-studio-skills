"""Drawings of the web, made with code. Three inks: k (blue), p (pink), y (yellow), and w (paper). MIT, like the code."""
import math


def R(x, y, w, h, c='k', r=0, more=''):
    return f'<rect class="{c}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"{f" rx={chr(34)}{r}{chr(34)}" if r else ""} {more}/>'


def C(x, y, r, c='k', more=''):
    return f'<circle class="{c}" cx="{x:g}" cy="{y:g}" r="{r:g}" {more}/>'


def P(d, c='k', more=''):
    return f'<path class="{c}" d="{d}" {more}/>'


def S(d, c='k', w=3, more=''):
    return f'<path class="s{c}" d="{d}" stroke-width="{w}" {more}/>'


def T(x, y, s, c='k', size=22, anchor='middle'):
    return f'<text class="{c} t" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>'


def man(x, y, h=60, c='k', bag='p', flip=False):
    """The letter carrier of this booklet: wide hat, long coat, satchel. x, y are the feet."""
    s = h / 60
    f = -s if flip else s
    return (f'<g transform="translate({x:g} {y:g}) scale({f:g} {s:g})">'
            f'<path class="{c}" d="M-9 0V-9H-2V0ZM3 0V-9H10V0ZM-13-8 -8-36H8L14-8ZM-6-37V-45H6V-37ZM-17-45Q0-50 17-45L15-42H-15ZM-9-47-6-58H7L9-47Z"/>'
            f'<path class="{bag}" d="M4-24H16V-13H4Z"/><path class="s{bag}" stroke-width="2.5" d="M-7-35 8-23"/></g>')


def ghost(x, y, r, c='p'):
    return (P(f'M{x-r} {y}V{y-r}a{r} {r} 0 0 1 {2*r} 0V{y}l{-r/2} {-r/3} {-r/2} {r/3} {-r/2} {-r/3}Z', c)
            + C(x - r/3, y - r, r/7, 'w') + C(x + r/3, y - r, r/7, 'w'))


def hills(y, amp, c, n=4, phase=0, w=320, h=200):
    pts = ' '.join(f'{x} {y - amp * (0.5 + 0.5 * math.sin(x / w * math.pi * n + phase)):.1f}' for x in range(0, w + 1, 8))
    return P(f'M0 {h}L{pts} {w} {h}Z', c)


def house(x, y, w, h, wall='w', roof='p', lit=True):
    o = R(x, y - h, w, h, wall) + P(f'M{x-6} {y-h}L{x+w/2} {y-h-w*.55} {x+w+6} {y-h}Z', roof)
    return o + (R(x + w*.36, y - h*.62, w*.28, h*.3, 'y') if lit else '')


def star(x, y, r, c='y', n=8, inner=.45):
    p = ' '.join(f'{x+(r if i%2==0 else r*inner)*math.cos(math.pi*i/n-1.57):.1f} {y+(r if i%2==0 else r*inner)*math.sin(math.pi*i/n-1.57):.1f}' for i in range(2*n))
    return P(f'M{p}Z', c)


def grid(cells, x0, y0, s, ramp):
    return ''.join(R(x0 + i*s, y0 + j*s, s, s, ramp[ch]) for j, row in enumerate(cells) for i, ch in enumerate(row) if ch in ramp)


def _figs():
    f = {}
    f['capas'] = ('y', C(250, 48, 26, 'w') + hills(120, 40, 'ph', 3) + house(60, 140, 40, 34) + house(118, 136, 52, 46, 'w', 'k') + house(196, 140, 38, 30)
                  + R(0, 140, 320, 60, 'k') + man(250, 178, 46, 'w') + P('M0 200V150Q26 130 44 160T86 200ZM320 200V128Q286 136 276 164T226 200Z', 'p'))
    iso = lambda i, j, z, c: ''.join([P(f'M{160+(i-j)*30} {70+(i+j)*15-z}l30 15 -30 15 -30 -15Z', c), P(f'M{130+(i-j)*30} {85+(i+j)*15-z}l30 15v{z+8}l-30 -15Z', 'k'), P(f'M{190+(i-j)*30} {85+(i+j)*15-z}l-30 15v{z+8}l30 -15Z', 'kh')])
    H = [[44, 30, 0, 0], [30, 14, 0, 0], [14, 0, 0, 14], [0, 0, 0, 30]]
    f['rejilla'] = ('w', ''.join(iso(i, j, H[j][i], 'p' if H[j][i] > 25 else 'y') for j in range(4) for i in range(4)) + man(160, 48, 34) + man(100, 150, 30, 'k', 'p'))
    f['luz'] = ('k', C(272, 40, 22, 'y') + P('M272 40 20 200H190Z', 'ya') + R(0, 160, 320, 40, 'p') + R(120, 84, 26, 76, 'w') + P('M120 160H146L84 178H30Z', 'k')
                + man(208, 160, 50, 'w') + P('M196 160H220L170 176H138Z', 'k') + S('M272 40 133 84M272 40 208 104', 'y', 2, 'stroke-dasharray="4 5"'))
    f['ventana'] = ('p', ghost(240, 128, 40, 'k') + S('M196 96Q150 60 118 92', 'w', 8) + man(84, 128, 56) + R(24, 154, 272, 22, 'w') + R(168, 154, 52, 22, 'y') + R(191, 146, 5, 38, 'k')
                    + S('M38 165H156', 'k', 3, 'stroke-dasharray="2 7"'))
    f['vinetas'] = ('y', R(16, 16, 134, 78, 'w') + R(162, 16, 142, 78, 'k') + R(16, 106, 172, 78, 'k') + R(200, 106, 104, 78, 'p')
                    + man(60, 90, 52) + P('M96 90 116 44 138 90Z', 'p') + man(214, 90, 52, 'w', 'p') + star(270, 42, 12) + R(236, 70, 60, 6, 'p')
                    + man(66, 180, 52, 'y', 'p') + R(110, 130, 60, 50, 'p') + R(122, 142, 14, 14, 'y') + R(144, 142, 14, 14, 'y') + man(252, 180, 52, 'k', 'y'))
    f['relieve'] = ('k', R(28, 40, 264, 130, 'p') + ''.join(R(28 + i*44 + (22 if j % 2 else 0), 40 + j*26, 40, 22, 'k') + R(28 + i*44 + (22 if j % 2 else 0), 40 + j*26, 40, 4, 'y') for j in range(5) for i in range(5 if j % 2 else 6))
                    + R(222, 84, 26, 34, 'w', 3) + C(235, 101, 60, 'ya') + C(235, 101, 9, 'y') + man(150, 190, 60, 'w'))
    f['menu'] = ('p', P('M0 0H320L236 200H0Z', 'k') + ''.join(f'<g transform="rotate(-7 60 {50+i*38})">{R(30+i*14, 34+i*38, [170,120,104,90][i], 28, "y" if i==0 else "w")}{R(42+i*14, 45+i*38, [96,60,52,40][i], 7, "k")}</g>' for i in range(4)) + man(262, 190, 150, 'w', 'y'))
    f['pulso'] = ('y', ''.join(C(236, 92, r, c) for r, c in ((82, 'p'), (62, 'y'), (44, 'k'), (20, 'w'))) + ''.join(R(20 + i*26, 176 - h, 18, h, 'k' if i % 4 else 'p') for i, h in enumerate((96, 44, 60, 36, 96, 48)))
                  + man(150, 176, 54) + R(0, 176, 320, 24, 'k'))
    f['compas'] = ('k', ''.join(R(40 + i*40, 20 + j*40, 40, 40, 'kl') for j in range(3) for i in range(6) if (i + j) % 2) + man(140, 134, 40, 'w') + ghost(240, 96, 16)
                   + R(0, 150, 320, 50, 'p') + ''.join(R(160 + s*d, 160, 6, 30, 'k') for d in (40, 80, 120) for s in (1, -1)) + C(163, 175, 16, 'y'))
    f['arco'] = ('w', S('M44 164C84 -20 128 10 146 66S168 140 176 164', 'p', 5, 'stroke-dasharray="3 9" stroke-linecap="round"') + R(0, 164, 96, 36, 'k') + R(152, 164, 168, 36, 'k')
                 + man(44, 164, 44, 'kh', 'kh') + man(112, 62, 44) + man(176, 164, 44, 'kh', 'kh') + S('M226 150V52M214 64 226 50 238 64', 'k', 4) + S('M272 52V150M260 138 272 152 284 138', 'p', 8))
    f['rayo'] = ('k', ''.join(ghost(x, y, r, 'pd') for x, y, r in ((40, 70, 18), (92, 130, 22), (258, 60, 20), (286, 134, 24), (210, 176, 18), (40, 180, 20), (130, 50, 15))) + C(164, 112, 46, 'y') + man(164, 142, 62, 'k', 'p')
                 + P('M206 14 180 66H200L176 104', 'n') + S('M214 10 188 62H208L184 98', 'w', 5))
    f['contraste'] = ('w', R(0, 0, 160, 200, 'k') + hills(150, 60, 'kl', 3, 0, 160) + R(0, 150, 160, 12, 'y') + man(50, 150, 44, 'w') + ghost(116, 150, 18)
                      + f'<g transform="translate(160 0)">{R(0,0,160,200,"g1")}{hills(150,60,"g2",3,0,160)}{R(0,150,160,12,"g5")}{man(50,150,44,"g6","g4")}{ghost(116,150,18,"g4")}</g>' + R(157, 0, 6, 200, 'w'))
    f['acero'] = ('p', S('M30 176 176 74', 'k', 11) + S('M290 176 144 74', 'w', 11) + star(160, 84, 52, 'y', 9, .35) + star(160, 84, 24, 'w', 7, .4) + R(40, 18, 240, 10, 'k') + R(40, 18, 188, 10, 'y'))
    f['curva'] = ('w', ''.join(C(28 + i*13, 180 - j*13, 4.6, 'p') for i in range(21) for j in range(int(1.18**i / 2.6) + 1) if 180 - j*13 > 10) + S('M24 184C180 178 250 130 288 20', 'k', 5) + R(24, 24, 128, 36, 'k', 6) + R(30, 30, 104, 24, 'y', 3) + T(82, 49, '87 %', 'k', 18))
    f['carrera'] = ('y', R(0, 156, 320, 44, 'k') + ''.join(R(30 + i*52, 162, 26, 4, 'p') for i in range(6)) + man(96, 116, 52) + S('M34 156Q90 58 152 150', 'k', 3, 'stroke-dasharray="4 7"') + ''.join(C(180 + i*32, 92 - 10*(i % 2), 10, 'p') + C(180 + i*32, 92 - 10*(i % 2), 4, 'w') for i in range(4))
                    + P('M250 26a22 22 0 1 0 22 28 18 18 0 0 1 -22 -28', 'k') + T(292, 34, 'z', 'k', 20) + T(306, 22, 'z', 'k', 14))
    loop = [(60, 40), (104, 40), (148, 40), (192, 40), (236, 40), (236, 84), (236, 128), (192, 128), (148, 128), (104, 128), (60, 128), (60, 84)]
    f['bucle'] = ('k', ''.join(R(x - 18, y - 6, 36, 36, 'w' if i % 3 else 'p') for i, (x, y) in enumerate(loop)) + man(60, 62, 36) + ghost(192, 150, 13, 'k') + ghost(236, 104, 13, 'k') + house(130, 104, 34, 20) + S('M286 60Q306 100 286 144M276 132 285 146 298 136', 'y', 4))
    f['sonar'] = ('k', ''.join(S(f'M{160-r} 90a{r} {r} 0 0 0 {2*r} 0', 'p', 3) for r in (40, 70, 100, 130)) + R(0, 0, 320, 90, 'y') + P('M108 70H212L194 98H126Z', 'k') + R(150, 30, 6, 42, 'k') + P('M160 34 192 62H160Z', 'p') + S('M206 72 240 60V140', 'w', 2)
                  + P('M224 150q18 -16 36 0l12 -9v18l-12 -9q-18 16 -36 0', 'y') + C(276, 36, 17, 'w') + S('M276 24V36L284 42', 'k', 3) + P('M44 170q30 -24 60 0l18 -14v28l-18 -14q-30 24 -60 0', 'pd'))
    f['dianoche'] = ('y', P('M320 0V200H0Z', 'k') + C(62, 46, 24, 'p') + P('M264 20a26 26 0 1 0 26 34 22 22 0 0 1 -26 -34', 'w') + P('M48 128q26 -24 54 0l16 -12v24l-16 -12q-28 24 -54 0', 'k') + C(62, 126, 3, 'y')
                     + R(196, 140, 96, 8, 'w') + P('M208 140q36 -30 72 0', 'p') + S('M126 122Q170 90 206 126M192 122 207 128 208 112', 'p', 4))
    f['cartas'] = ('p', ''.join(f'<g transform="rotate({-20+i*13} 150 260)">{R(120, 66, 62, 90, "w", 6)}{T(134, 90, "2359A"[i], "k", 20)}{C(151, 116, 13, "k" if i%2 else "p")}</g>' for i in range(5)) + ''.join(T(56 + i*66, 42 - i*4, t, 'k', 18 + i*6) for i, t in enumerate(('10', '×4', '=', '40'))))
    f['enjambre'] = ('k', ''.join(ghost(160 + r*1.5*math.cos(a), 108 + r*.8*math.sin(a), 9, 'pd' if r > 90 else 'p') for r, n in ((62, 9), (88, 14), (112, 19)) for a in [i*2*math.pi/n + r for i in range(n)]) + C(160, 98, 34, 'y') + man(160, 118, 42) + ''.join(S(f'M{160+40*math.cos(a):.0f} {98+34*math.sin(a):.0f}L{160+58*math.cos(a):.0f} {98+50*math.sin(a):.0f}', 'w', 4) for a in [i*math.pi/4 for i in range(8)]))
    f['carriles'] = ('y', ''.join(R(0, 20 + i*56, 320, 48, 'w') for i in range(3)) + ''.join(P(f'M22 {62+i*56}V{42+i*56}M22 {40+i*56}q-14 -4 -12 -14 14 0 12 14M22 {40+i*56}q14 -4 12 -14 -14 0 -12 14', 'k', 'stroke="#14186b" stroke-width="5"') for i in range(3))
                     + ghost(252, 64, 16) + P('M240 42 252 18 264 42Z', 'k') + ghost(204, 120, 16) + P('M190 100H218L214 78H194Z', 'k') + ghost(270, 176, 16) + S('M240 184 300 128', 'k', 4) + ''.join(C(70 + i*34, 44 + 56*(i % 3), 5, 'p') for i in range(3)))
    f['senda'] = ('p', S('M-10 40H200Q250 40 250 80T200 120H90Q50 120 50 150T90 184H330', 'w', 26) + ''.join(R(x-15, y-15, 30, 30, 'k', 4) for x, y in ((150, 80), (250, 152), (104, 80), (292, 60))) + C(150, 80, 62, 'ya') + star(150, 80, 12) + ''.join(ghost(x, y, 9, 'k') for x, y in ((60, 46), (92, 46), (124, 46))))
    f['tablero'] = ('w', ''.join(R(64 + i*32, 4 + j*32, 32, 32, 'kh' if (i + j) % 2 else 'w') for j in range(6) for i in range(6)) + ghost(144, 62, 13) + ''.join(R(66 + i*32, 70, 28, 28, 'p') for i in range(2, 3)) + S('M144 66V84M136 76 144 86 152 76', 'w', 4) + man(144, 128, 28) + S('M166 116H214M204 106 216 116 204 126', 'k', 5) + R(224, 100, 32, 32, 'y') + house(230, 32, 20, 14, 'y', 'k', False))
    f['palabras'] = ('k', ''.join(R(20 + i*98, 34, 84, 48, c, 4) + T(62 + i*98, 65, t, 'k', 21) for i, (t, c) in enumerate((('WALL', 'w'), ('IS', 'y'), ('DOOR', 'p')))) + man(48, 178, 52, 'w') + R(150, 116, 40, 62, 'n') + ''.join(R(120 + i*30, 118, 26, 60, 'kl') for i in (0, 1, 4, 5)) + R(182, 118, 54, 60, 'p') + C(224, 150, 4, 'y') + S('M78 150H108M98 140 109 150 98 160', 'y', 4))
    pieces = [(3, 8, 'k'), (4, 8, 'k'), (5, 8, 'k'), (0, 8, 'p'), (1, 8, 'p'), (2, 8, 'p'), (0, 7, 'p'), (6, 8, 'y'), (7, 8, 'y'), (6, 7, 'y'), (7, 7, 'y'), (3, 7, 'k'), (9, 8, 'k'), (9, 7, 'k'), (9, 6, 'k'), (9, 5, 'k')]
    f['caida'] = ('w', ''.join(C(170, 100, 16*i, 'sph' if i % 2 else 'spy', 'stroke-width="5"') for i in range(1, 12)) + ''.join(R(60 + i*20, 8 + j*20, 19, 19, c) for i, j, c in pieces) + ''.join(R(220, 48 + j*20, 19, 19, 'p') for j in range(0, 0)) + ''.join(R(180 + i*20, 28 + j*20, 19, 19, 'p') for i, j in ((0, 0), (1, 0), (2, 0), (1, 1))))
    f['hito'] = ('y', C(228, 60, 42, 'w') + hills(140, 30, 'ph', 3) + P('M196 126 226 26 256 126Z', 'k') + C(226, 34, 7, 'p') + hills(168, 26, 'p', 2, 2) + P('M0 200V166L110 176 160 200Z', 'k') + man(66, 170, 58) + S('M88 122Q150 90 206 74', 'k', 3, 'stroke-dasharray="3 8" stroke-linecap="round"'))
    f['orbitas'] = ('k', C(160, 100, 22, 'y') + ''.join(f'<ellipse class="sp" cx="160" cy="100" rx="{a}" ry="{b}" stroke-width="2"/>' for a, b in ((56, 32), (94, 56), (138, 84))) + C(206, 82, 9, 'w') + C(78, 128, 13, 'p') + C(272, 148, 11, 'y') + man(78, 118, 24, 'w', 'y') + S('M284 40a22 22 0 1 0 6 16M290 38V52H276', 'w', 4))
    f['monte'] = ('p', P('M20 200 160 18 300 200Z', 'w') + P('M160 18 130 57 150 50 160 64 174 48 190 57Z', 'k') + S('M70 200Q240 176 214 150T112 128 190 96 150 70 160 50', 'k', 4, 'stroke-dasharray="4 8"') + man(214, 152, 30) + house(84, 130, 20, 14, 'y', 'k', False) + ghost(200, 94, 8, 'p') + P('M160 18V0L178 7 160 14', 'y'))
    f['fragmentos'] = ('k', ''.join(R(20 + i*30, 30 + j*24, 27, 21, 'p') for j in range(6) for i in range(9) if (i - 4.5)**2 + (j - 2.6)**2*1.1 > 4.6) + ''.join(f'<rect class="{c}" x="{160+d*math.cos(a)*1.3:.0f}" y="{94+d*math.sin(a):.0f}" width="{s}" height="{s}" transform="rotate({a*57:.0f} {160+d*math.cos(a)*1.3:.0f} {94+d*math.sin(a):.0f})"/>' for a, d, s, c in [(i*.7, 26 + (i*17) % 44, 5 + i % 5*2, 'w' if i % 3 else 'p') for i in range(16)]) + C(160, 100, 22, 'y') + man(160, 118, 34))
    f['guitarra'] = ('y', f'<g transform="rotate(24 160 100)">{R(150,-6,20,100,"k")}{C(160,102,34,"p")}{C(160,146,44,"p")}{C(160,118,13,"k")}{R(144,158,32,7,"k")}' + ''.join(S(f'M{153+i*4.6:.1f} -4V160', 'w', 1.2) for i in range(4)) + '</g>' + man(262, 184, 60) + man(50, 184, 60, 'k', 'p', True) + S('M70 40a16 16 0 1 1 16 18V74', 'k', 6) + C(86, 88, 4.5, 'k'))
    f['trama'] = ('p', ''.join(C(8 + i*13 + (6.5 if j % 2 else 0), 8 + j*11, 1 + 5*max(0, 1 - i/25), 'y') for j in range(18) for i in range(26)) + man(98, 178, 96, 'kh', 'n') + man(150, 172, 96, 'kh', 'n') + man(214, 164, 104))
    f['farolillos'] = ('k', ''.join(S(f'M{x} 0V{y}', 'w', 2) + f'<ellipse class="{c}" cx="{x}" cy="{y+18}" rx="17" ry="20"/>' + R(x - 8, y - 3, 16, 4, 'w') + R(x - 8, y + 36, 16, 4, 'w') for x, y, c in ((44, 24, 'p'), (100, 44, 'y'), (160, 20, 'p'), (220, 44, 'y'), (276, 24, 'p'))) + R(0, 166, 320, 34, 'p') + man(124, 184, 62, 'w', 'y') + S('M142 142 176 188', 'w', 4) + P('M166 184H192L186 194H160Z', 'y') + S('M196 188H262', 'w', 5))
    f['estela'] = ('k', ''.join(R(i*36 + 4, 60 - (i*37) % 40, 26, 60 + (i*37) % 40, 'kl') for i in range(9)) + S('M-10 184C120 190 150 128 246 138', 'p', 16) + S('M-10 184C120 190 150 128 246 138', 'w', 4) + C(262, 146, 17, 'w') + C(212, 150, 17, 'w') + P('M204 138 226 116 264 122 280 142Z', 'y') + man(236, 124, 34, 'w', 'p'))
    f['escalera'] = ('w', P('M0 0H320V200H0Z', 'y') + P('M0 200V170H52V146H98V122H144V98H190V74H236V50H282V26H320V200Z', 'k') + man(262, 50, 44, 'k', 'p') + man(28, 170, 44, 'k', 'p', True) + S('M66 124 222 40M210 34 224 38 218 52', 'p', 5) + house(276, 26, 34, 18, 'w', 'p'))
    f['encaje'] = ('p', R(0, 0, 160, 200, 'k') + hills(170, 10, 'kl', 2, 0, 160) + C(60, 40, 14, 'y') + '<svg width="160" height="200" viewBox="0 0 160 200">' + man(160, 170, 128, 'w', 'y') + '</svg><svg x="160" width="160" height="200" viewBox="160 0 160 200">' + man(160, 170, 128, 'k', 'y') + '</svg>' + house(236, 170, 44, 34, 'w', 'k') + R(160, 170, 160, 30, 'w'))
    f['pasillo'] = ('y', R(0, 56, 320, 104, 'k') + ''.join(R(18 + i*62, 74, 30, 78, 'kl') for i in range(5)) + man(142, 156, 58, 'w', 'p') + ''.join(ghost(x, 156, 17) for x in (206, 238, 270, 300)) + P('M24 156q20 -16 44 -2v6H24Z', 'p') + S('M160 118 188 110', 'w', 5) + S('M20 180H300M288 172 302 180 288 188', 'k', 3))
    f['corte'] = ('k', ''.join(R(16 + i*37, 30, 33, 70, ('p', 'w', 'y')[i % 3]) for i in range(8)) + man(32, 96, 34) + ghost(70, 92, 11, 'p') + house(94, 94, 25, 18, 'w', 'k') + star(144, 64, 13, 'k') + man(180, 96, 34) + ghost(218, 92, 11, 'k') + star(255, 64, 13, 'p') + house(279, 94, 24, 18, 'k', 'p')
                  + S('M10 150' + ''.join(f'H{26+i*37}l3 -30 4 52 4 -22' for i in range(8)) + 'H312', 'y', 3) + ''.join(R(14.5 + i*37, 106, 2, 78, 'w') for i in range(9)))
    notes = lambda x, y, c: ''.join(C(x + i*22, y - d, 6, c) + S(f'M{x+5.5+i*22} {y-d}V{y-d-26}', 'k' if c == 'p' else c, 3) for i, d in enumerate((0, 14, 7, 28, 21)))
    f['motivo'] = ('y', ''.join(S(f'M12 {y}H308', 'k', 1.5) for y in (38, 48, 58, 68, 78, 122, 132, 142, 152, 162)) + notes(28, 76, 'p') + notes(182, 66, 'k') + notes(28, 160, 'k') + ''.join(C(188 + i*22, 160 - d, 6, 'sk', 'stroke-width="2" stroke-dasharray="3 3"') for i, d in enumerate((0, 14, 7, 28, 21))))
    f['duna'] = ('p', C(236, 52, 30, 'y') + hills(120, 40, 'w', 2, 1) + hills(160, 50, 'y', 2, 3) + P('M0 200V150Q120 110 320 184V200Z', 'k') + man(120, 146, 40, 'k', 'w') + S('M114 110Q70 96 40 106', 'p', 5) + S('M12 26Q46 8 80 26T148 26', 'k', 3))
    f['voces'] = ('w', ''.join(R(18 + i*9, 100 + r*28 - h/2, 6, h, c) for r, c, st in ((-2, 'k', 0), (0, 'p', 10), (2, 'y', 20)) for i in range(32) if i >= st for h in [6 + 34*abs(math.sin(i*1.3 + r))*(.5 + .5*math.sin(i*.4 + r)**2)]) + ''.join(S(f'M{16+x*9} 12V190', 'k', 2, 'stroke-dasharray="3 5"') for x in (10, 20)))
    return f


FIGS = _figs()


def svg(name):
    bg, body = FIGS[name]
    return f'<svg class="fig bg-{bg}" viewBox="0 0 320 200" aria-hidden="true" focusable="false"><rect class="{bg}" width="320" height="200"/>{body}</svg>'


# ---- pixel art of the art page: the letter carrier, 16 x 24, five tones and an outline ----
SPRITE = '''
......ooooo.....
.....ohhhhHo....
.....ohhhhHo....
..ooobbbbbbooo..
.ohhhhhhhhhhHHo.
..ooooooooooooo.
....osssssSo....
....oseseSSo....
....osssssSo....
.....osssSo.....
....occccccoo...
...occccccCCoo..
..occbccccCCCo..
..ocCcbcccCCCo..
..ocCccbccCCCo..
..osCcccboooooo.
..oooccccobbbBo.
....occccobbbBo.
....occcCoBBBBo.
....occcCCooooo.
....occcCCCo....
....oooooooo....
....okko.okko...
....oooo.oooo...
'''.strip().split('\n')
INK = {'o': '#14186b', 'h': '#ff4c65', 'H': '#b5254f', 'b': '#ffd800', 'B': '#c98a00', 's': '#f6b98e', 'S': '#c9794f', 'e': '#14186b', 'c': '#3f7fd6', 'C': '#28479f', 'k': '#5a2c55'}
FLAT = {k: ('#14186b' if k in 'oe' else {'h': '#ff4c65', 'H': '#ff4c65', 'b': '#ffd800', 'B': '#ffd800', 's': '#f6b98e', 'S': '#f6b98e', 'c': '#3f7fd6', 'C': '#3f7fd6', 'k': '#5a2c55'}[k]) for k in INK}


def sprite(x, y, s, mode='full', step=0):
    """mode: black, flat or full. step moves the feet and the coat, for the walk."""
    out = []
    for j, row in enumerate(SPRITE):
        dy = -1 if step in (1, 3) and j < 22 else 0
        runs = []  # [column, length, colour]: neighbours of one colour share a rectangle
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            dx = {1: (1, -1), 2: (1, -2), 3: (-1, 1)}[step][i >= 8] if step and j >= 22 else 0
            col = '#14186b' if mode == 'black' else (FLAT if mode == 'flat' else INK)[ch]
            if runs and runs[-1][0] + runs[-1][1] == i + dx and runs[-1][2] == col:
                runs[-1][1] += 1
            else:
                runs.append([i + dx, 1, col])
        out += [f'<rect x="{x+i*s:g}" y="{y+(j+dy)*s:g}" width="{n*s+.3:g}" height="{s+.3:g}" fill="{c}"/>' for i, n, c in runs]
    return ''.join(out)


if __name__ == '__main__':
    import xml.dom.minidom
    for n in FIGS:
        xml.dom.minidom.parseString(svg(n))
    assert all(len(r) == 16 for r in SPRITE), [len(r) for r in SPRITE]
    print(len(FIGS), 'figures ok')

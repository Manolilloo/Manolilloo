"""Genera la portada, el café y el cierre del perfil. Una sola línea escribe «Manu» y dibuja sus seis apps.

python portada.py   (necesita letras.py de la skill repo-escaparate y la fuente Onest, de licencia OFL)
"""
import re
import sys
from pathlib import Path

CASA = Path.home()
sys.path.insert(0, str(CASA / ".claude/skills/repo-escaparate/scripts"))
from letras import fuente, texto  # noqa: E402

SALIDA = Path(__file__).resolve().parent.parent / "docs/media"
ONEST = str(CASA / "Aurion/frontend/assets/fonts/onest-latin-wght-normal.woff2")
PAPEL, TINTA, ROJO, NARANJA, BERMELLON, UVA, MENTA, CIELO = "#F4EEDF", "#15120F", "#FF3324", "#FF8A24", "#FF5A36", "#7C5CFF", "#22D497", "#3FA9FF"

# Línea base en y=350. El trazo entra por la izquierda y sale por la derecha.
NOMBRE = (
    "M-30 350C30 352 74 348 98 312C128 266 146 180 164 118C178 186 200 250 228 300C258 250 286 180 308 118"
    "C314 190 312 276 322 322C328 354 358 356 378 330C394 306 390 232 446 222C466 218 482 226 490 240"
    "C482 226 466 218 446 222C406 229 392 264 392 290C392 338 426 364 458 340C480 322 490 280 494 232"
    "C490 280 488 320 498 338C508 358 532 354 548 328C564 302 572 256 578 224C578 268 576 314 574 350"
    "C578 288 604 224 642 224C682 224 676 282 676 320C676 356 706 358 724 330C740 306 748 262 754 224"
    "C748 270 742 310 754 332C770 364 816 354 830 308C838 282 840 252 842 224C840 268 836 316 846 336C854 352 872 350 890 350"
)
# Aurion: la capucha. Framelay: el pulso. Moni: la pantalla. ACTUALISALO: Salo. Glaz: el play de cristal. Fastify: la F con forma de ola de su icono.
AURION = "C912 350 908 330 914 306C924 262 950 214 976 184C988 170 1002 170 1014 184C1040 214 1066 262 1076 306C1082 330 1078 350 1100 350"
FRAMELAY = "L1122 350L1138 374L1172 214L1202 396L1226 326L1238 350L1262 350"
MONI = "L1310 350L1310 318L1284 318C1272 318 1264 310 1264 298L1264 216C1264 204 1272 196 1284 196L1378 196C1390 196 1398 204 1398 216L1398 298C1398 310 1390 318 1378 318L1352 318L1352 350L1408 350"
SALO = "C1428 350 1418 330 1418 304C1418 254 1446 212 1484 212C1522 212 1550 254 1550 304C1550 330 1540 350 1560 350"
PLAY = "L1612 350L1612 204C1612 184 1628 176 1645 186L1745 249C1762 260 1762 280 1745 291L1652 345C1640 351 1626 350 1612 350"
GLAZ = PLAY + "L1740 350"
OLA = ("170 846L268 396C296 268 384 200 506 200C618 200 690 248 786 248C834 248 872 236 902 218C892 320 822 384 722 384C628 384 584 348 506 348"
       "C446 348 414 386 412 424C410 462 438 490 484 490C584 490 646 534 740 534C784 534 818 524 846 506C836 604 768 664 674 664"
       "C584 664 538 632 462 632C402 632 368 664 356 718L327 846")
ANCHO = 2030


def mueve(d, dx=0, ex=1, ey=1, base=350):
    par = lambda m: f"{float(m[1]) * ex + dx:.1f} {(float(m[2]) - base) * ey + base:.1f}"  # noqa: E731
    return re.sub(r"(-?[\d.]+) (-?[\d.]+)", par, d)


FASTIFY = mueve(OLA, dx=1702, ex=.29, ey=.29, base=846)
FASTIFY = re.sub(r"(-?[\d.]+) (-?[\d.]+)", lambda m: f"{m[1]} {float(m[2]) - 496:.1f}", FASTIFY)

# Cuánto se corre cada pieza para que respiren
DA, DF, DM, DS = -112, -100, -62, -48
LINEA = mueve(NOMBRE, ex=.845, ey=.93) + mueve(AURION, DA) + mueve(FRAMELAY, DF) + mueve(MONI, DM) + mueve(SALO, DS) + mueve(GLAZ, DS) + "L" + FASTIFY + f"L{ANCHO + 100} 350"

lema, fin = texto(fuente(ONEST, wght=800), "Hago las apps que me faltan.", 84, x=92, y=498, separacion=-2.4)
assert fin < 1500, fin

CSS = """
.l{fill:none;stroke:%s;stroke-width:21;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;animation:traza 3s .15s cubic-bezier(.45,.05,.3,1) both}
.p{transform-box:fill-box;transform-origin:50%% 100%%;animation:sale .55s cubic-bezier(.2,1.5,.4,1) both}
.a{animation-delay:1.75s}.f{animation-delay:2s}.m{animation-delay:2.3s}.s{animation-delay:2.6s}.g{animation-delay:2.75s}.y{animation-delay:2.95s}.t{animation:sube .7s 1.1s cubic-bezier(.16,1,.3,1) both}
.o{transform-box:fill-box;transform-origin:50%% 50%%;animation:mira 5.5s 4s infinite}.o2{animation-delay:5.2s}.o3{animation-delay:6.1s}
.q{transform-box:fill-box;transform-origin:50%% 100%%;animation:bota 4.4s 4.6s infinite}
.b{animation:brilla 5s 4.2s cubic-bezier(.45,0,.2,1) infinite both}
@keyframes brilla{0%%{transform:translateX(-150px)}30%%,100%%{transform:translateX(190px)}}
@keyframes traza{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes sale{from{opacity:0;transform:scale(.3)}40%%{opacity:1}}
@keyframes sube{from{opacity:0;transform:translateY(26px)}}
@keyframes mira{0%%,92%%,100%%{transform:none}96%%{transform:scaleY(.08)}}
@keyframes bota{0%%,86%%,100%%{transform:none}91%%{transform:translateY(-9px)}96%%{transform:translateY(2px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % TINTA

MANCHAS = f"""
<g transform="translate({DA})"><path class="p a" fill="{ROJO}" d="M914 350C908 330 910 312 914 306C924 262 950 214 976 184C988 170 1002 170 1014 184C1040 214 1066 262 1076 306C1082 330 1082 350 1076 350Z"/></g>
<g transform="translate({DF})"><path class="p f" fill="{NARANJA}" d="M1240 168L1190 270H1222L1204 352L1268 246H1232Z"/></g>
<g transform="translate({DM})"><rect class="p m" x="1264" y="196" width="134" height="122" rx="20" fill="{TINTA}"/></g>
<g transform="translate({DS})"><path class="p s" fill="{UVA}" d="M1424 350C1420 340 1418 326 1418 304C1418 254 1446 212 1484 212C1522 212 1550 254 1550 304C1550 326 1548 340 1544 350Z"/></g>
<g transform="translate({DS})" clip-path="url(#v)"><g class="p g"><path fill="{CIELO}" d="M1600 170H1770V360H1600Z"/>
<path fill="#fff" d="M1600 330C1606 306 1628 300 1640 312C1644 280 1684 274 1694 300C1712 290 1730 302 1730 320V360H1600Z"/></g>
<path class="b" fill="#fff" fill-opacity=".5" d="M1640 170H1676L1616 360H1580Z"/></g>
<path class="p y" fill="url(#w)" d="M{FASTIFY}Z"/>
"""
DETALLES = f"""
<g transform="translate({DA})"><g class="p a"><path fill="{TINTA}" d="M938 310C944 278 966 248 995 236C1024 248 1046 278 1052 310C1016 322 974 322 938 310Z"/>
<g class="o" fill="#fff"><path d="M957 286C968 282 980 286 988 293C984 304 976 308 970 306C962 304 957 296 957 286Z"/><path d="M1033 286C1022 282 1010 286 1002 293C1006 304 1014 308 1020 306C1028 304 1033 296 1033 286Z"/></g></g></g>
<g transform="translate({DM})"><g class="p m"><path d="M1352 172L1357 146M1380 176L1398 156M1402 194L1426 186" fill="none" stroke="{BERMELLON}" stroke-width="12" stroke-linecap="round"/><circle cx="1374" cy="288" r="8" fill="{BERMELLON}"/><path class="o o2" d="M1294 262v-3a11 11 0 0 1 22 0v3M1346 262v-3a11 11 0 0 1 22 0v3" fill="none" stroke="{PAPEL}" stroke-width="10" stroke-linecap="round"/></g></g>
<g transform="translate({DS})"><g class="p s"><path class="q" d="M1484 148L1512 184H1496V206H1472V184H1456Z" fill="{MENTA}" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>
<g class="o o3"><ellipse cx="1462" cy="272" rx="16" ry="19" fill="#fff"/><ellipse cx="1506" cy="272" rx="16" ry="19" fill="#fff"/><circle cx="1466" cy="267" r="8" fill="{TINTA}"/><circle cx="1510" cy="267" r="8" fill="{TINTA}"/></g>
<path d="M1472 312Q1484 324 1496 312" fill="none" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/></g></g>
"""

(SALIDA / "portada.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} 580" role="img" aria-label="Manu. Hago las apps que me faltan.">
<title>Manu. Hago las apps que me faltan.</title><style>{CSS}</style>
<clipPath id="c"><rect width="{ANCHO}" height="580" rx="40"/></clipPath><clipPath id="v"><path d="M{PLAY[1:]}Z"/></clipPath><linearGradient id="w" x1="0" y1="1" x2="1" y2=".2"><stop stop-color="#8A3BFF"/><stop offset=".65" stop-color="#F04CC0"/><stop offset="1" stop-color="#FF5590"/></linearGradient>
<g clip-path="url(#c)"><rect width="{ANCHO}" height="580" fill="{PAPEL}"/>{MANCHAS}<path class="l" pathLength="1" d="{LINEA}"/>{DETALLES}<path class="t" fill="{TINTA}" d="{lema}"/></g></svg>
""", encoding="utf-8")

# Cierre: la misma línea deja un hueco para la siguiente app.
frase, fin = texto(fuente(ONEST, wght=800), "La siguiente, cuando me falte otra.", 56, x=330, y=128, separacion=-1.4)
assert fin < 1540, fin
(SALIDA / "cierre.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 220" role="img" aria-label="La siguiente, cuando me falte otra.">
<title>La siguiente, cuando me falte otra.</title><style>.h{{animation:late 2.4s ease-in-out infinite}}@keyframes late{{50%{{opacity:.25}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<clipPath id="c"><rect width="1600" height="220" rx="40"/></clipPath>
<g clip-path="url(#c)"><rect width="1600" height="220" fill="{PAPEL}"/><path d="M-30 166H138" stroke="{TINTA}" stroke-width="21" stroke-linecap="round"/>
<rect class="h" x="154" y="54" width="112" height="112" rx="26" fill="none" stroke="{BERMELLON}" stroke-width="13" stroke-linecap="round" stroke-dasharray="26 25.500"/><path fill="{TINTA}" d="{frase}"/></g></svg>
""", encoding="utf-8")

# El café: la línea se para a dibujar una taza.
invita, fin = texto(fuente(ONEST, wght=800), "Invítame a un café", 76, x=372, y=137, separacion=-2.2)
assert fin < 1180, fin
donar, ancho = texto(fuente(ONEST, wght=800), "Donar", 58, x=0, y=0, separacion=-1.2)
TAZA = "M-30 176H318M176 176C150 168 138 144 138 116V88H270V116C270 144 258 168 232 176"
(SALIDA / "cafe.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 220" role="img" aria-label="Invítame a un café. Donar.">
<title>Invítame a un café. Donar.</title><style>.v{{animation:sube 3.6s ease-in-out infinite}}.w{{animation-delay:.5s}}@keyframes sube{{0%,100%{{opacity:.9;transform:none}}50%{{opacity:.35;transform:translateY(-6px)}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<clipPath id="c"><rect width="1600" height="220" rx="40"/></clipPath>
<g clip-path="url(#c)"><rect width="1600" height="220" fill="{PAPEL}"/><path fill="{BERMELLON}" d="M138 88H270V116C270 144 258 168 232 176H176C150 168 138 144 138 116Z"/>
<path fill="#fff" d="M204 154C184 141 180 131 180 124C180 111 197 108 204 119C211 108 228 111 228 124C228 131 224 141 204 154Z"/>
<g fill="none" stroke="{TINTA}" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"><path d="{TAZA}"/><path d="M270 98H282A21 21 0 0 1 282 140H266" stroke-width="17"/></g>
<g fill="none" stroke="{BERMELLON}" stroke-width="12" stroke-linecap="round"><path class="v" d="M182 60C172 50 192 40 182 28"/><path class="v w" d="M226 60C216 50 236 40 226 28"/></g>
<path fill="{TINTA}" d="{invita}"/><rect x="{1520 - ancho - 96:.0f}" y="58" width="{ancho + 96:.0f}" height="104" rx="30" fill="{TINTA}"/><path fill="{PAPEL}" transform="translate({1520 - ancho - 48:.0f} 131)" d="{donar}"/></g></svg>
""", encoding="utf-8")

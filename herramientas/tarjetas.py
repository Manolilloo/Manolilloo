"""Prepara las cinco tarjetas del perfil con los clips reales de cada proyecto.  python tarjetas.py nombre"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageSequence

C, W, H = Path.home(), 720, 405
F = {"aurion": (C / "Aurion/docs/media/youtube.webp", "corta", "#c8161d"),
     "framelay": (C / "Proyectos/hw-overlay/docs/img/overlay.webp", "corta", "#08090b"),
     "moni": (C / "Proyectos/mi-pc/docs/demo.webp", "entera", "#FF5A36"),
     "actualisalo": (C / "Proyectos/ACTUALISALO/docs/imagenes/portada-oscuro.webp", "izquierda", "#110b2b"),
     "glaz": (C / "Proyectos/glaz-mpv/docs/media/glaz.webp", "ancha", "#0b0b14")}
nombre = sys.argv[1]
ruta, modo, fondo = F[nombre]
if modo == "ancha":  # ocupa las dos columnas; la interfaz esta abajo
    W, H = 860, 350
masc = Image.new("L", (W * 4, H * 4), 0)
ImageDraw.Draw(masc).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), 72, fill=255)
masc = masc.resize((W, H), Image.LANCZOS)


def tarjeta(im):
    im = im.convert("RGBA")
    k = (W - 56) / im.width if modo == "entera" else max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    o = Image.new("RGBA", (W, H), fondo)
    x = 0 if modo == "izquierda" else (W - im.width) // 2
    if modo == "ancha":
        im = im.crop((0, im.height - H, W, im.height))
    o.alpha_composite(im.crop((max(0, -x), 0, max(0, -x) + min(W, im.width), min(H, im.height))), (max(0, x), max(0, (H - im.height) // 2)))
    o.putalpha(masc)
    return o


vistas, tiempos, resto = [], [], 0
with Image.open(ruta) as im:
    n = getattr(im, "n_frames", 1)
    for i, v in enumerate(ImageSequence.Iterator(im)):
        v.load()
        resto += v.info.get("duration", 0)
        if resto >= 66 or i == n - 1:  # unos 15 por segundo
            vistas.append(tarjeta(v)), tiempos.append(resto)
            resto = 0
salida = Path(__file__).resolve().parent.parent / f"docs/media/{nombre}.webp"
extra = dict(save_all=True, append_images=vistas[1:], duration=tiempos, loop=0) if len(vistas) > 1 else {}
vistas[0].save(salida, quality=60 if extra else 88, method=4, **extra)
print(nombre, len(vistas), "vistas", sum(tiempos) / 1000, "s", salida.stat().st_size // 1024, "KB")

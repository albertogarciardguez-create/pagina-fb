"""Gancho del cuadro 0: el texto del gancho, grande y legible, encima de los primeros segundos de cada video.

Por qué: los videos que se quedan en 2–150 vistas arrancan con un fondo vacío; TikTok y Facebook usan ese
primer cuadro como portada y nadie se detiene. Con "gancho" en la historia, el video abre con la frase.

En la historia:
  "gancho": "Lo rechazaron 3 veces…\\ny terminó en un <em>Mundial</em>"   (máx. 7 palabras, 1–2 líneas, \\n separa)
  "gancho_dur": 2.2   (opcional, segundos en pantalla; se desvanece en los últimos 0.35 s)
"""
import io
import os
import re

from PIL import Image, ImageDraw, ImageFont

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
MARCAS = {  # (acento, texto, banda)
    "senorfutbol": ((184, 230, 46), (255, 255, 255), (17, 17, 17)),
    "impulso": ((255, 106, 61), (255, 255, 255), (15, 15, 16)),
}


def _tokens(linea):
    """'Lo rechazaron <em>3 veces</em>' -> [(palabra, resaltada), …]"""
    out = []
    for parte in re.split(r"(<em>.*?</em>)", linea):
        em = parte.startswith("<em>")
        for w in re.sub(r"</?em>", "", parte).split():
            if out and re.fullmatch(r"[.,;:!?¡¿…»)\]]+", w) and not w.startswith(("¡", "¿")):
                out[-1] = (out[-1][0] + w, out[-1][1])  # la puntuación va pegada a la palabra anterior
            else:
                out.append((w, em))
    return out


def capa(story, w, h, marca):
    """Imagen RGBA del gancho para un cuadro de w×h, o None si la historia no trae gancho."""
    texto = (story.get("gancho") or "").strip()
    if not texto:
        return None
    acento, color, banda = MARCAS.get(marca, MARCAS["impulso"])
    palabras = []
    for l in texto.split("\n"):
        palabras += _tokens(l) + [("\n", False)]
    ancho_max = int(w * 0.86)
    ruta = os.path.join(FONTS, "Montserrat-ExtraBold.ttf")

    def partir(font, esp, lim):
        lineas, actual, ancho = [], [], 0
        for t, em in palabras:
            if t == "\n":
                if actual:
                    lineas.append(actual)
                actual, ancho = [], 0
                continue
            lw = font.getlength(t)
            if actual and ancho + esp + lw > lim:
                lineas.append(actual)
                actual, ancho = [], 0
            actual.append((t, em))
            ancho += (esp if ancho else 0) + lw
        if actual:
            lineas.append(actual)
        return lineas

    def acomodar(size):
        font = ImageFont.truetype(ruta, size)
        esp = font.getlength(" ")
        lineas = partir(font, esp, ancho_max)
        lim = ancho_max  # líneas parejas: el ancho más angosto que no agrega líneas
        while lim > w * 0.3 and len(partir(font, esp, lim - 20)) == len(lineas):
            lim -= 20
        return font, esp, partir(font, esp, lim)

    size = int(w * 0.125)  # 135 px en 1080
    while True:
        font, esp, lineas = acomodar(size)
        if len(lineas) <= 3 or size <= int(w * 0.05):
            break  # nunca se corta texto: si no cabe en 3 líneas, baja la letra
        size -= 6
    alto_l = int(size * 1.12)
    pad = int(size * 0.32)
    paso = alto_l + pad * 2
    y0 = int(h * 0.27) - (paso * len(lineas)) // 2  # tercio superior: libre de los botones de TikTok/Reels
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    oscuro = banda
    for i, l in enumerate(lineas):
        aw = sum(font.getlength(t) for t, _ in l) + esp * (len(l) - 1)
        x = (w - aw) / 2
        y = y0 + i * paso
        fondo, texto_c, em_c = (oscuro, color, acento) if i % 2 == 0 else (acento, oscuro, color)
        d.rounded_rectangle([x - pad * 1.4, y - pad * 0.7, x + aw + pad * 1.4, y + alto_l + pad * 0.3],
                            radius=int(size * 0.12), fill=fondo + (245,))
        for t, em in l:
            d.text((x, y - size * 0.06), t, font=font, fill=(em_c if em else texto_c) + (255,))
            x += font.getlength(t) + esp
    return im.rotate(2.2, resample=Image.BICUBIC, center=(w / 2, y0 + paso * len(lineas) / 2))


class Gancho:
    """Aplica el gancho a los cuadros JPEG del video (solo los primeros segundos)."""

    def __init__(self, story, marca):
        self.story, self.marca = story, marca
        self.dur = float(story.get("gancho_dur", 2.2))
        self._capa = None
        self.activo = bool((story.get("gancho") or "").strip())

    def aplicar(self, jpeg, t):
        if not self.activo or t >= self.dur:
            return jpeg
        base = Image.open(io.BytesIO(jpeg)).convert("RGB")
        if self._capa is None or self._capa.size != base.size:
            self._capa = capa(self.story, base.width, base.height, self.marca)
        c = self._capa
        fade = 0.35
        if t > self.dur - fade:
            a = max(0.0, (self.dur - t) / fade)
            c = c.copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
        base.paste(c, (0, 0), c)
        buf = io.BytesIO()
        base.save(buf, "JPEG", quality=92)
        return buf.getvalue()

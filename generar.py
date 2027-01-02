#!/usr/bin/env python3
"""Arma index.html a partir de plantilla.html y proyectos.json.

Para agregar o cambiar un proyecto: editar proyectos.json y correr
    python generar.py
"destacados" son los grandes de arriba; "grupos" es la lista compacta.
Sin "url" se muestra "Código todavía no publicado".
"boton" es opcional (por defecto "Ver en GitHub").
En "capturas", "ancho" y "alto" son opcionales (320 x 566) y "ancha": true ocupa toda la fila.
"""
import json
from html import escape
from pathlib import Path

AQUI = Path(__file__).parent

CUERDAS = (
    '<svg class="cuerdas" viewBox="0 0 100 24" preserveAspectRatio="none" aria-hidden="true">'
    '<path d="M0 5Q50-5 100 5"/><path d="M0 12Q50 2 100 12"/><path d="M0 19Q50 9 100 19"/></svg>'
)

DIBUJOS = {
    # Mando a la izquierda, celular a la derecha y la línea que une un botón con un toque.
    "mando": (
        '<svg class="dibujo" viewBox="0 0 320 112" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M36 34c10-7 20-3 28-3h28c8 0 18-4 28 3 11 9 19 46 9 52-9 6-18-15-28-18H55c-10 3-19 24-28 18-10-6-2-43 9-52z"/>'
        '<path d="M48 49v16M40 57h16"/><circle cx="108" cy="48" r="4"/><circle cx="108" cy="66" r="4"/>'
        '<circle cx="99" cy="57" r="4"/><circle cx="117" cy="57" r="4" fill="currentColor"/>'
        '<path class="punteada" d="M123 57c26 2 38-27 66-25 22 2 31 20 55 22"/>'
        '<rect x="188" y="16" width="120" height="80" rx="12"/><path d="M197 46v20"/>'
        '<circle cx="250" cy="55" r="6" fill="currentColor"/><circle cx="250" cy="55" r="15" opacity=".55"/>'
        '<circle cx="284" cy="72" r="7" opacity=".55"/></svg>'
    ),
    # Hoja con una estrella en cada esquina y un gato que va de punteado a línea llena, visto por el celular.
    "xmax": (
        '<svg class="dibujo" viewBox="0 0 320 112" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<rect x="72" y="4" width="176" height="104" rx="13"/><path d="M96 14L226 8 230 98 92 104z" opacity=".45"/>'
        '<path d="M108 30l5-13 5 13-12-8h14zM207 26l5-13 5 13-12-8h14zM105 96l5-13 5 13-12-8h14zM211 92l5-13 5 13-12-8h14z"/>'
        '<path class="punteada" d="M145 52c-3-11-3-20-1-28 5 2 9 5 12 9h12c3-4 7-7 12-9 2 8 2 17-1 28"/>'
        '<path stroke-width="3" d="M145 52c0 12 8 18 17 18s17-6 17-18M151 71c-6 8-8 18-6 26h34c2-8 0-18-6-26"/>'
        '<path stroke-width="3" d="M151 47c1-4 5-4 6 0M167 47c1-4 5-4 6 0M159 56h6l-3 3z"/></svg>'
    ),
    # Una estrella punteada que se está pasando a línea llena con un lápiz.
    "calcar": (
        '<svg class="dibujo" viewBox="0 0 320 112" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path class="punteada" d="M92 10l13 30 32 3-24 22 7 32-28-17-28 17 7-32-24-22 32-3z"/>'
        '<path stroke-width="3" d="M92 10l13 30 32 3-24 22 4 18"/>'
        '<path d="M119 90l6-18 56-48 12 14-56 48-18 4zM125 72l12 14M170 33l12 14"/>'
        '<path d="M214 38h80M214 58h62M214 78h34" opacity=".45"/></svg>'
    ),
}

FLECHA = ('<svg class="flecha" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 11l6-6M5.5 5H11v5.5"/></svg>')


ANCHA = ' class="ancha"'


def enlace(p, clase):
    if not p.get("url"):
        return '<p class="pendiente">Código todavía no publicado</p>'
    return (f'<a class="{clase}" href="{escape(p["url"])}" target="_blank" rel="noopener">'
            f'{escape(p.get("boton", "Ver en GitHub"))}<span class="oculto">: {escape(p["nombre"])}</span>{FLECHA}</a>')


def destacado(p):
    extra = DIBUJOS.get(p.get("dibujo"), "")
    if p.get("capturas"):
        fotos = "".join(
            f'<img{ANCHA if c.get("ancha") else ""} src="{escape(c["archivo"])}" alt="{escape(c["texto"])}" '
            f'width="{c.get("ancho", 320)}" height="{c.get("alto", 566)}" loading="lazy" decoding="async">'
            for c in p["capturas"])
        extra = f'<div class="capturas">{fotos}</div>'
    return f'''<article class="destacado {escape(p.get("color", "rosa"))}">
{CUERDAS}
<h3>{escape(p["nombre"])}</h3>
<p class="plataforma">{escape(p["plataforma"])}</p>
<p class="resumen">{escape(p["resumen"])}</p>
{extra}
{enlace(p, "boton")}
</article>'''


def fila(p):
    return f'''<li class="fila">
<h3>{escape(p["nombre"])}</h3>
<p class="plataforma">{escape(p["plataforma"])}</p>
<p class="resumen">{escape(p["resumen"])}</p>
{enlace(p, "ir")}
</li>'''


def grupo(i, g):
    filas = "\n".join(fila(p) for p in g["proyectos"])
    return f'''<section class="grupo" aria-labelledby="grupo-{i}">
{CUERDAS}
<h2 id="grupo-{i}">{escape(g["titulo"])}</h2>
<ul role="list">
{filas}
</ul>
</section>'''


def main():
    datos = json.loads((AQUI / "proyectos.json").read_text(encoding="utf-8"))
    html = (AQUI / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("<!--DESTACADOS-->", "\n".join(destacado(p) for p in datos["destacados"]))
    html = html.replace("<!--GRUPOS-->", "\n".join(
        grupo(i, g) for i, g in enumerate(datos["grupos"]) if g["proyectos"]))
    (AQUI / "index.html").write_text(html, encoding="utf-8", newline="\n")
    print("index.html listo")


if __name__ == "__main__":
    main()

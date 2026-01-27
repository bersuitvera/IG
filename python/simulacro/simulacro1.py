#!/usr/bin/env python
# coding: utf-8

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import math

import igv_utils
import igv_basic3d   # <-- renombra tu archivo de funciones a igv_basic3d.py

# -------------------------
# Ventana y ejes del mundo
# -------------------------
WIN_W, WIN_H = 900, 900

axes_length = 80
xMin = yMin = zMin = -axes_length
xMax = yMax = zMax = axes_length


# -------------------------
# Parámetros del cohete
# -------------------------
BODY_X = 11
BODY_Z = 11

# Alturas del cuerpo (de abajo a arriba) y colores alternos
BODY_SECTIONS = [
    (15, igv_basic3d.light_grey_range),
    (5,  igv_basic3d.dark_red_range),
    (15, igv_basic3d.light_grey_range),
    (5,  igv_basic3d.dark_red_range),
]

NOSE_LEVELS = [11, 9, 7, 5, 3, 1]     # ojiva (6 niveles, altura 1 cada uno)
NOZZLE_LEVELS = [3, 5, 7]            # tobera (3 niveles)

# Wings: triángulo 11x11x1
WING_X = 11
WING_Y = 11
WING_Z = 1

# Posición relativa de alas respecto al cuerpo (según enunciado)
WING_GAP_FROM_BODY_SIDE = 1
WING_GAP_FROM_BODY_BOTTOM = 4


# -------------------------
# Utilidades
# -------------------------
def cabinet_projection():
    """Aplica la matriz de proyección oblicua tipo gabinete, como en el material de apoyo."""
    factor = math.pi / 180.0
    alpha = 63.4 * factor
    phi = 30.0 * factor
    cx = math.cos(phi) / math.tan(alpha)
    cy = math.sin(phi) / math.tan(alpha)
    cabinet_matrix = [
        1, 0, 0, 0,
        0, 1, 0, 0,
        cx, cy, 1, 0,
        0, 0, 0, 1
    ]
    glMultMatrixf(cabinet_matrix)


def set_ortho_volume():
    """Volumen de recorte ortográfico suficientemente amplio para ver toda la escena."""
    dNear = -zMax
    dFar = -zMin
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar)


def draw_scene_axes():
    igv_utils.axes(xMin, xMax, yMin, yMax, zMin, zMax, False)


def center_model_transform():
    """
    El modelo ya se construye desde (0,0,0) como esquina posterior-izquierda.
    Dejamos el cohete en el origen sin recentrarlo.
    """
    pass


# -------------------------
# Construcción del cohete
# -------------------------
def draw_body():
    """
    Cuerpo: 4 secciones 11x(h)x11 alternando gris y rojo.
    Se maximiza hueco usando empty_ortho (cáscara de 1 cubo).
    """
    glPushMatrix()
    y = 0
    for h, colors in BODY_SECTIONS:
        glPushMatrix()
        glTranslatef(0, y, 0)
        igv_basic3d.empty_ortho(BODY_X, h, BODY_Z, colors)
        glPopMatrix()
        y += h
    glPopMatrix()


def draw_nose():
    """
    Ojiva: pirámide de 6 niveles (11,9,7,5,3,1), altura 1 cada nivel.
    Se dibuja como ortoedros sólidos (cada nivel es 1 de alto).
    """
    glPushMatrix()
    body_height = sum(h for h, _ in BODY_SECTIONS)
    glTranslatef(0, body_height, 0)  # base de la ojiva sobre el cuerpo

    for i, size in enumerate(NOSE_LEVELS):
        # centrado respecto a la base 11x11
        offset = (BODY_X - size) / 2.0
        glPushMatrix()
        glTranslatef(offset, i, offset)
        igv_basic3d.solid_ortho(size, 1, size, igv_basic3d.dark_red_range)
        glPopMatrix()

    glPopMatrix()


def draw_nozzle():
    """
    Tobera: pirámide 3 niveles (3,5,7), concéntrica con el cuerpo,
    situada por debajo del cuerpo a 1 cubo de distancia.
    """
    glPushMatrix()

    # Situamos la tobera: cuerpo empieza en y=0.
    # Hueco de 1 cubo => la capa superior de la tobera en y = -2 (queda y=-1 vacío).
    top_y = -2
    glTranslatef(0, top_y, 0)

    for i, size in enumerate(NOZZLE_LEVELS):
        offset = (BODY_X - size) / 2.0
        glPushMatrix()
        glTranslatef(offset, -i, offset)  # hacia abajo
        igv_basic3d.solid_ortho(size, 1, size, igv_basic3d.light_grey_range if hasattr(igv_basic3d, "light_black_range") is False else igv_basic3d.light_black_range)
        glPopMatrix()

    glPopMatrix()

def draw_one_wing(right=True):
    """
    Ala triangular 11x11x1.
    - Separada 1 cubo del costado del cuerpo.
    - Situada 4 cubos por encima de la base del cuerpo.
    - Centrada en Z respecto al cuerpo.
    """
    glPushMatrix()

    # Altura
    glTranslatef(0, WING_GAP_FROM_BODY_BOTTOM, 0)

    # Centrada en Z (lámina de grosor 1)
    z_center = (BODY_Z - 1) / 2.0
    glTranslatef(0, 0, z_center)

    if right:
        # Ala derecha: anclaje justo fuera del costado derecho
        base_x = BODY_X + WING_GAP_FROM_BODY_SIDE
        glTranslatef(base_x, 0, 0)

        # Triángulo creciendo hacia +X (hacia fuera)
        for dy in range(WING_Y):
            run = WING_X - dy  # 11..1
            glPushMatrix()
            glTranslatef(0, dy, 0)
            igv_basic3d.solid_ortho(run, 1, 1, igv_basic3d.dark_red_range)
            glPopMatrix()

    else:
        # Ala izquierda: anclaje justo fuera del costado izquierdo (x=0)
        base_x = -WING_GAP_FROM_BODY_SIDE
        glTranslatef(base_x, 0, 0)

        # Triángulo creciendo hacia -X (hacia fuera)
        for dy in range(WING_Y):
            run = WING_X - dy  # 11..1
            glPushMatrix()
            glTranslatef(-run, dy, 0)  # <-- clave: desplazar -run para crecer a la izquierda
            igv_basic3d.solid_ortho(run, 1, 1, igv_basic3d.dark_red_range)
            glPopMatrix()

    glPopMatrix()


def draw_rocket():
    glPushMatrix()

    # Centramos modelo (para cámaras)
    center_model_transform()

    # Cuerpo + ojiva + tobera + alas
    draw_body()
    draw_nose()
    draw_nozzle()
    draw_one_wing(right=True)
    draw_one_wing(right=False)

    glPopMatrix()


# -------------------------
# Viewports (4 cuadrantes)
# -------------------------
def viewport(x, y, w, h):
    glViewport(x, y, w, h)


def setup_projection_ortho(lookAt):
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    set_ortho_volume()

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Misma lógica que el material (ojo en 0,0,0 mirando a un punto del eje)
    if lookAt == "front":      # vista frontal: mirar hacia -Z
        gluLookAt(0, 0, 0,  0, 0, -1,  0, 1, 0)
    elif lookAt == "right":    # vista lateral derecha: mirar desde +X hacia -X
        gluLookAt(0, 0, 0,  -1, 0, 0,  0, 1, 0)
    elif lookAt == "iso":      # para depurar si hiciera falta
        gluLookAt(0, 0, 0,  -1, -1, -1,  0, 1, 0)


def setup_projection_cabinet():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    cabinet_projection()
    set_ortho_volume()

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    # punto de vista por defecto (mirando a -Z)
    gluLookAt(0, 0, 0,  0, 0, -1,  0, 1, 0)


def setup_projection_perspective():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    aspect = (WIN_W/2) / (WIN_H/2)
    gluPerspective(45.0, aspect, 1.0, 500.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Perspectiva simétrica (cámara en diagonal)
    gluLookAt(60, 60, 60,   0, 0, 0,   0, 1, 0)


# -------------------------
# GLUT
# -------------------------
def init_gl():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(WIN_W, WIN_H)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Simulacro 1 - Cohete (4 viewports)")

    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)

    glClearColor(1, 1, 1, 1)
    glEnable(GL_DEPTH_TEST)


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    half_w = WIN_W // 2
    half_h = WIN_H // 2

    # 1) Superior izquierda: gabinete
    viewport(0, half_h, half_w, half_h)
    setup_projection_cabinet()
    draw_scene_axes()
    draw_rocket()

    # 2) Superior derecha: ortogonal frontal
    viewport(half_w, half_h, half_w, half_h)
    setup_projection_ortho("front")
    draw_scene_axes()
    draw_rocket()

    # 3) Inferior izquierda: ortogonal lateral derecha
    viewport(0, 0, half_w, half_h)
    setup_projection_ortho("right")
    draw_scene_axes()
    draw_rocket()

    # 4) Inferior derecha: perspectiva simétrica
    viewport(half_w, 0, half_w, half_h)
    setup_projection_perspective()
    draw_scene_axes()
    draw_rocket()

    glFlush()


def main():
    init_gl()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()

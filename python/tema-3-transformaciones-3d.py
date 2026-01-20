#!/usr/bin/env python
# coding: utf-8

# ## TRANSFORMACIONES BÁSICAS 3D

# #### Importación de módulos

# In[1]:


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

from math import sqrt
from math import cos
from math import sin
from math import tan
from math import pi

import numpy as np

import igv_utils    # Módulo con funciones definidas para la asignatura


# ### Función de inicialización de la librería con los valores deseados
# 
# Diferencias con respecto a 2D:
# -  Desaparece la llamada a la funcion gluOrtho2D
# -  llamada a la función glEnable(GL_DEPTH_TEST) para habilitar la comprobación de profundidad.

# In[2]:


def init_gl():
    glutInit()    # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)    # Único frame buffer y modo de color RGB y buffer de prof
    glutInitWindowSize(700, 700)                   # (height, width)
    glutInitWindowPosition(100, 100)               # (x pos, y pos)
    glutCreateWindow(b'Transformaciones-3D')       # Creación de la ventana (si no se pone b da error)
    glClearColor(1.0, 1.0, 1.0, 1.0);              # Color del buffer
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)

    glEnable(GL_DEPTH_TEST)   # HABILITA COMPROBACIÓN DE PROFUNDIDAD           


# #### Callback de display

# In[3]:


def display_cube():
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
    # Parámetros de definición del volumen de recorte
    xMin = -10
    xMax = 10
    yMin = -10
    yMax = 10
    zNear = -10
    zFar = 10

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)   # Borrar el buffer de display y el de profundidad
    
    # PREPARACIÓN DE LA MATRIZ DE CONVERSIÓN GABINETE
    factor = pi/180                 # Factor de conversión de grados a radianes
    alpha = 63.4                    # Definición del ángulo alfa
    alpha = alpha * factor          # Conversión a radianes
    phi = 30                        # Definición del ángulo phi 
    phi = phi * factor              # Conversión a radianes
    cx = cos(phi)/tan(alpha)
    cy = sin(phi)/tan(alpha)
    cabinet_matrix = [1, 0, 0, 0, 0, 1, 0, 0, cx, cy, 1, 0, 0, 0, 0, 1]
    
    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN (tipo de proyección y volumen de recorte) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(cabinet_matrix)                   # definición de la proyección (tipo gabinete)
    glOrtho(xMin, xMax, yMin, yMax, zNear, zFar)    # definición del volumen de recorte
    
    ###############################################################
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    
    # Dibujo de los ejes de coordenadas
    igv_utils.axes(xMin, xMax, yMin, yMax, zNear, zFar, True)    
    
    # Dibujo del cubo sin transformación
    igv_utils.cube()

    glFlush() 


# In[4]:


def display_scaled_cube():
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
    # Parámetros de definición del volumen de recorte
    xMin = -10
    xMax = 10
    yMin = -10
    yMax = 10
    zNear = -10
    zFar = 10

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)   # Borrar el buffer de display y el de profundidad
    
    # PREPARACIÓN DE LA MATRIZ DE CONVERSIÓN GABINETE
    factor = pi/180                 # Factor de conversión de grados a radianes
    alpha = 63.4                    # Definición del ángulo alfa
    alpha = alpha * factor          # Conversión a radianes
    phi = 30                        # Definición del ángulo phi 
    phi = phi * factor              # Conversión a radianes
    cx = cos(phi)/tan(alpha)
    cy = sin(phi)/tan(alpha)
    cabinet_matrix = [1, 0, 0, 0, 0, 1, 0, 0, cx, cy, 1, 0, 0, 0, 0, 1]
    
    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN (tipo de proyección y volumen de recorte) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(cabinet_matrix)                   # definición de la proyección (tipo gabinete)
    glOrtho(xMin, xMax, yMin, yMax, zNear, zFar)    # definición del volumen de recorte
    
    ###############################################################
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Dibujo de los ejes de coordenadas
    igv_utils.axes(xMin, xMax, yMin, yMax, zNear, zFar, True)    
    
    # Dibujo del cubo sin transformación
    igv_utils.cube()
   
    # Dibujo del cubo escalado al doble
    glScalef(3,3,3)
    igv_utils.cube()

    glFlush() 


# In[5]:


def display_reflex_cube():
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
    # Parámetros de definición del volumen de recorte
    xMin = -10
    xMax = 10
    yMin = -10
    yMax = 10
    zNear = -10
    zFar = 10

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)   # Borrar el buffer de display y el de profundidad
    
    # PREPARACIÓN DE LA MATRIZ DE CONVERSIÓN GABINETE
    factor = pi/180                 # Factor de conversión de grados a radianes
    alpha = 63.4                    # Definición del ángulo alfa
    alpha = alpha * factor          # Conversión a radianes
    phi = 30                        # Definición del ángulo phi 
    phi = phi * factor              # Conversión a radianes
    cx = cos(phi)/tan(alpha)
    cy = sin(phi)/tan(alpha)
    cabinet_matrix = [1, 0, 0, 0, 0, 1, 0, 0, cx, cy, 1, 0, 0, 0, 0, 1]
    
    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN (tipo de proyección y volumen de recorte) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(cabinet_matrix)                   # definición de la proyección (tipo gabinete)
    glOrtho(xMin, xMax, yMin, yMax, zNear, zFar)    # definición del volumen de recorte
    
    ###############################################################
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Dibujo de los ejes de coordenadas
    igv_utils.axes(xMin, xMax, yMin, yMax, zNear, zFar, True)    
    
    # Dibujo del cubo trasladado a (4,-4,-4)
    glTranslatef(4, -4, -4)
    igv_utils.cube()
    
    # Dibujo del cubo trasladado a (4, -4, -4) y reflejado
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity() 
    reflexion_matrix = [-1, 0, 0, 0,    0, -1, 0, 0,    0, 0, -1, 0,    0, 0, 0, 1 ] # Matriz de reflexión
    glMultMatrixf(reflexion_matrix)
    glTranslatef(4, -4, -4)
    igv_utils.cube()

    glFlush()


# In[6]:


def display_shear_cube():
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
    # Parámetros de definición del volumen de recorte
    xMin = -10
    xMax = 10
    yMin = -10
    yMax = 10
    zNear = -10
    zFar = 10

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)   # Borrar el buffer de display y el de profundidad
    
    # PREPARACIÓN DE LA MATRIZ DE CONVERSIÓN GABINETE
    factor = pi/180                 # Factor de conversión de grados a radianes
    alpha = 63.4                    # Definición del ángulo alfa
    alpha = alpha * factor          # Conversión a radianes
    phi = 30                        # Definición del ángulo phi 
    phi = phi * factor              # Conversión a radianes
    cx = cos(phi)/tan(alpha)
    cy = sin(phi)/tan(alpha)
    cabinet_matrix = [1, 0, 0, 0, 0, 1, 0, 0, cx, cy, 1, 0, 0, 0, 0, 1]
    
    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN (tipo de proyección y volumen de recorte) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(cabinet_matrix)                   # definición de la proyección (tipo gabinete)
    glOrtho(xMin, xMax, yMin, yMax, zNear, zFar)    # definición del volumen de recorte
    
    ###############################################################
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Dibujo de los ejes de coordenadas
    igv_utils.axes(xMin, xMax, yMin, yMax, zNear, zFar, True)      
    
    # Dibujo del cubo afectado por la operación de cizalla
    shear_matrix = [1, 0.5, 0.5, 0,    0, 1, 0, 0,    0, 0, 1, 0,    0, 0, 0, 1 ] # Matriz de cizalla
    glMultMatrixf(shear_matrix)
    igv_utils.cube()

    glFlush()


# ### Función principal que llama a las funciones de inicialización y de dibujo

# In[7]:


def main():
    init_gl()
    
    # Establecer la función que define el dibujo, descomentar la función deseada
#     glutDisplayFunc(display_cube)
#     glutDisplayFunc(display_scaled_cube)
#     glutDisplayFunc(display_reflex_cube)
    glutDisplayFunc(display_shear_cube)
    
    glutMainLoop()                          # Deja la ventana abierta a la espera de eventos
    


# ### Llamada a la función principal

# In[8]:


main()


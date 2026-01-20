#!/usr/bin/env python
# coding: utf-8

# ## TRANSFORMACIONES 3D (primer dibujo en 3D)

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

from igv_utils import *    # Módulo con funciones definidas para la asignatura


# ### Función de inicialización de la librería con los valores deseados
# 
# Diferencias con respecto a 2D:
# -  Desaparece la llamada a la funcion gluOrtho2D
# -  llamada a la función glEnable(GL_DEPTH_TEST) para habilitar la comprobación de profundidad.

# In[2]:


def init_gl():
    glutInit()    # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)    # Único frame buffer y modo de color RGBA
    glutInitWindowSize(700, 700)                   # (height, width)
    glutInitWindowPosition(100, 100)               # (x pos, y pos)
    glutCreateWindow(b'Primer dibujo-3D')          # Creación de la ventana (si no se pone b da error)
    glClearColor(1.0, 1.0, 1.0, 1.0);              # Color del buffer
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)
    
    glEnable(GL_DEPTH_TEST)   # HABILITA COMPROBACIÓN DE PROFUNDIDAD           


# #### Función que dibuja un cubo centrado en el origen y de lado 1
# 
# -  La función dibuja un cubo centrado en el origen y de lado 1 con cada una de las 6 caras de uncolor diferente.
# 
# -  El nombre de las caras (frontal, posterior, etc) corresponden a un punto de vista situado en el eje Z positivo, mirando hacia el eje Z negativo.

# In[3]:


def cube():
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    he = 0.5   # semilado del cubo (half-edge)
    
    v1 = [-he, -he, he]
    v2 = [-he, he, he]
    v3 = [he, -he, he]
    v4 = [he, he, he]
    v5 = [he, -he, -he]
    v6 = [he, he,-he]
    v7 = [-he, he, -he]
    v8 = [-he, -he, -he]
    
    # CARA POSTERIOR: NARANJA
    glColor3f(255/255, 153/255, 0/255)
    glBegin(GL_POLYGON);
    glVertex3fv(v8) 
    glVertex3fv(v7)   
    glVertex3fv(v6)   
    glVertex3fv(v5)   
    glEnd()

    # CARA FRONTAL: ROSA
    glColor3f(255/255, 102/255, 204/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)   
    glVertex3fv(v3)   
    glVertex3fv(v4)   
    glVertex3fv(v2)   
    glEnd()

    # CARA DERECHA: GRIS
    glColor3f(204/255, 204/255, 204/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v3)
    glVertex3fv(v5)
    glVertex3fv(v6)
    glVertex3fv(v4)
    glEnd()
    
    # CARA IZQUIERDA: VERDE
    glColor3f(153/255, 204/255, 0/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v2)
    glVertex3fv(v7)
    glVertex3fv(v8)
    glEnd()
    
    # CARA INFERIOR: ROJO
    glColor3f(204/255, 0/255, 0/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v3)
    glVertex3fv(v5)
    glVertex3fv(v8)
    glEnd()

    # CARA SUPERIOR: AZUL
    glColor3f(153/255, 204/255, 255/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v2)
    glVertex3fv(v4)
    glVertex3fv(v6)
    glVertex3fv(v7)
    glEnd() 
    
    glPopMatrix()


# #### Función que dibuja los 3 ejes (positivos y negativos) en color: X azul, Y verde, Z rojo
# 
# La función dibuja los 3 ejes con las siguientes características:
# -  Eje X: desde xMin hasta xMax, en azul oscuro el semieje positivo y azul claro el semieje negativo.
# -  Eje Y: desde yMin hasta yMax, en verde oscuro el semieje positivo y verde claro el semieje negativo.
# -  Eje Z: desde zMin hasta zMax, en rojo oscuro el semieje positivo y rojo claro el semieje negativo.
# 
# -  Si el último parámetro, "tickmarks", es True, se dibujan marcas en los ejes en las posiciones enteras (1, 2, 3, etc).
# 

# In[4]:


def axes(xMin, xMax, yMin, yMax, zMin, zMax, tickmarks):

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    glLineWidth(2)
    glBegin(GL_LINES)
    # eje X POSITIVO azul
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(xMax, 0.0, 0.0)
    # eje X NEGATIVO azul
    glColor3f(0.8,  0.8, 1.0)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(xMin, 0.0, 0.0)
    # eje Y POSITIVO verde
    glColor3f(0.0, 1.0,  0.0)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, yMax, 0.0)
    # eje Y NEGATIVO verde
    glColor3f(0.8, 1.0,  0.8)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, yMin, 0.0)
    # eje Z POSITIVO rojo
    glColor3f(1.0,  0.0,  0.0)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, 0.0, zMax)
    # eje Z NEGATIVO rojo
    glColor3f(1.0,  0.8,  0.8)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, 0.0, zMin)
    glEnd()
    
    
    if tickmarks:
        glPointSize(5.0)
        glBegin(GL_POINTS)
        # eje X
        glColor3f(0.8, 0.8, 1.0)
        for x in range(xMin,0,1):            
            glVertex3f(x, 0.0, 0.0)
        glColor3f(0.0, 0.0, 1.0)  
        for x in range(0,xMax,1):            
            glVertex3f(x, 0.0, 0.0)
        #eje Y
        glColor3f(0.8, 1.0,  0.8)
        for y in range(yMin,0,1):
            glVertex3f(0.0, y, 0.0)   
        glColor3f(0.0, 1.0,  0.0)
        for y in range(0,yMax,1):
            glVertex3f(0.0, y, 0.0) 
        #eje Z
        glColor3f(1.0, 0.8,  0.)
        for z in range(zMin,0,1):
            glVertex3f(0.0, 0.0, z)
        glColor3f(1.0, 0.0,  0.0)
        for z in range(0,zMax,1):
            glVertex3f(0.0, 0.0, z)
        glEnd()
        
    
    glPopMatrix()


# #### Callback de display

# In[5]:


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

    axes(xMin, xMax, yMin, yMax, zNear, zFar, True)    
    
    # Dibujo del cubo sin transformación
    cube()
    
    # Dibujo del cubo trasladado a (5,5,5)
    
    glTranslatef(5,5,5)
    cube()

    glFlush() 


# In[6]:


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
    axes(xMin, xMax, yMin, yMax, zNear, zFar, True)    
    
    # Dibujo del cubo sin transformación
    cube()
   
    # Dibujo del cubo escalado al doble
    glScalef(3,3,3)
    cube()

    glFlush() 


# ### Función principal que llama a las funciones de inicialización y de dibujo

# In[ ]:


def main():
    init_gl()
    glutDisplayFunc(display_scaled_cube)    # Establecer la función que define el dibujo
    glutMainLoop()              # Deja la ventana abierta a la espera de eventos
    


# ### Llamada a la función principal

# In[8]:


main()


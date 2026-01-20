#!/usr/bin/env python
# coding: utf-8

# ## Coordenadas de la vista 3D

# In[1]:


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import igv_utils    # Módulo con funciones definidas para la asignatura


# In[2]:


from math import sqrt
from math import cos
from math import sin
from math import tan
from math import pi


# In[3]:


# límites de los ejes de coordenadas
xMin = -5
xMax = 5
yMin = -5
yMax = 5
zMin = -5
zMax = 5


# #### Función de inicialización de la librería con los valores deseados

# In[4]:


def init_gl():
    glutInit()    # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)    # Único frame buffer y modo de color RGB y buffer de prof
    glutInitWindowSize(700, 700)                   # (height, width)
    glutInitWindowPosition(100, 100)               # (x pos, y pos)
    glutCreateWindow(b'Transformaciones-3D')       # Creación de la ventana (si no se pone b da error)
    glClearColor(1.0, 1.0, 1.0, 1.0);              # Color del buffer
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)

    glEnable(GL_DEPTH_TEST)   # HABILITA COMPROBACIÓN DE PROFUNDIDAD           


# ### Callback de display para cambiar el volumen de recorte (y en consecuencia, el plano de proyección)
# -  Dibuja un cubo sin hacer ningún cambio con respecto al modelo
# -  Perspectiva caballera (se verá en siguientes temas)
# -  Permite **cambiar el volumen de recorte** (y en consecuencia, el plano de proyección).
# -  El **punto de vista se mantiene a su valor por defecto** (sistema de coordenadas de la vista coincidente con el sistema de coordenadas del universo).

# In[5]:


def display_change_clipping_volume():

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Borrar buffers
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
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
    glMultMatrixf(cabinet_matrix)   # definición de la proyección (tipo gabinete)
    
    ###############################################################
    

    dNear = -5;  dFar = 5         # El plano de proyección es z = -dNear
#     dNear = -3;  dFar = 5
#     dNear = 0;  dFar = 5
#     dNear = 1;  dFar = 5
    
    # Llamada a la función que define el volumen de recorte
    # Los límites en los ejes X e Y coinciden con los límites de dibujo de los ejes X e Y. 

    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar) 

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # gluLookAt
    # Rotación, traslación .... 
    
    igv_utils.axes(xMin, xMax, yMin, yMax, zMin, zMax, True)  # Dibujo de los ejes de coordenadas con marcas
    igv_utils.cube()
   
    
    glFlush()
    


# ### Callback de display para cambiar el punto de vista
# -  Perspectiva gabinete.
# -  Permite **modificar el punto de vista**.
# -  El volumen de proyección se mantiene fijo **glOrtho(-5, 5, -5, 5, -5, 5)**

# In[6]:


def display_change_lookat():
    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Borrar buffers
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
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
    glMultMatrixf(cabinet_matrix)   # definición de la proyección (tipo gabinete)
    
    ###############################################################   
    

    # Llamada a la función que define el volumen de recorte
    # Los límites en los ejes X e Y coinciden con los límites de dibujo de los ejes X e Y. 

    
    dNear = -5;  dFar = 5    # El plano de proyección es z = -dNear
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar) 

    #  valor por defecto de lookAt (punto de vista hacia Zworld-)
    x0 = 0.0;  y0 = 0.0;  z0 = 0.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
    # punto de vista hacia el eje Zworld+ manteniendo el UP de la cámara en el eje Yworld+
#     x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = 0.0;  yref = 0.0;  zref = 1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
    # punto de vista hacia el eje Zworld+ situando el UP de la cámara en el eje Yworld-
#     x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = 0.0;  yref = 0.0;  zref = 1.0;  vx = 0.0;  vy = -1.0; vz = 0.0
    
    # punto de vista hacia el eje Xworld-
#     x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = -1.0;  yref = 0.0;  zref = 0.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
    # punto de vista hacia el eje Xworld- situando el UP de la cámara en el eje Yworld- 
#     x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = -1.0;  yref = 0.0;  zref = 0.0;  vx = 0.0;  vy = -1.0; vz = 0.0
    
    # punto de vista hacia el punto (-1, 0, -1)
#     x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = -1.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
  
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Establecer el punto de vista
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)

    igv_utils.axes(xMin, xMax, yMin, yMax, zMin, zMax, True)
    igv_utils.cube()
   
    glFlush()
    


# ### Callback de display para cambiar el punto de vista y el volumen de recorte

# In[7]:


def display_change_all():
    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Borrar buffers
    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN - SE ESTUDIARÁ POSTERIORMENTE
    ###############################################################
    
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
    glMultMatrixf(cabinet_matrix)   # definición de la proyección (tipo gabinete)
    
    ###############################################################   
    

    # Definición del volumen de recorte
    left = -2
    right = 2
    bottom = -2
    top = 2
    dNear = 0
    dFar = 10
    
    left = -0.25
    right = 0.25
    bottom = -0.25
    top = 0.25
    dNear = 0
    dFar = 8  
    
    
    # Llamada a la función que define el volumen de recorte
    glOrtho(left, right, bottom, top, dNear, dFar) 

    # punto de vista en (5, 0, 5) hacia el punto (0, 0, 0)
    x0 = 5.0;  y0 = 0.0;  z0 =5.0;  xref = 0.0;  yref = 0.0;  zref = 0.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)

    igv_utils.axes(xMin, xMax, yMin, yMax, zMin, zMax, True)   # Limites de ejes definidos de manera global
    igv_utils.cube()
   
    glFlush()
    


# ### Función principal que llama a las funciones de inicialización y de dibujo

# In[8]:


def main():
    init_gl()
#     glutDisplayFunc(display_change_clipping_volume)
#     glutDisplayFunc(display_change_lookat)
    glutDisplayFunc(display_change_all)
    glutMainLoop()    # Deja la ventana abierta a la espera de eventos
    


# ### Llamada a la función principal

# In[9]:


main()


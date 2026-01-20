#!/usr/bin/env python
# coding: utf-8

# ## Tema 2: pipeline 2D con varios viewports
# 
# Este cuaderno es un ejercicio de comparación entre el uso de uno o varios viewports.

# #### Importación de módulos

# In[1]:


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

#import igv    # Módulo con funciones definidas para la asignatura


# #### Variable para controlar el uso de uno o varios viewports
# 
# Se define la variable global **single_viewport** para controlar el tamaño de la ventana y el registro de la callback de display.

# In[2]:


single_viewport = False


# #### Variables globales para definición de ventana de salida
# 
# -  La **ventana de salida** tiene un tamaño específico para el ejercicio con un viewport y otro para varios viewports.
# -  La **venta de recorte** se define en cada uno de los viewports.

# In[3]:


# Ventana de salida
ow_x = 200    # x de la esquina superior izquierda
ow_y = 200    # y de la esquina superior izquierda

if single_viewport:
    ow_height = 400  # alto de la ventana de salida
    ow_width = 400   # ancho de la ventana de salida
else:
    ow_height = 300  # alto de la ventana de salida
    ow_width = 600   # ancho de la ventana de salida


# #### Función de inicialización de la librería con los valores deseados

# In[4]:


def init_gl():
    glutInit()                                           # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)          # Único frame buffer y modo de color RGBA
    glutInitWindowSize(ow_width, ow_height)              # (width, height)
    glutInitWindowPosition(ow_x, ow_y)                   # (x pos, y pos) esquina superior izquierda
    glutCreateWindow(b'Pipeline-2D ejercicio viewports') # Creación de la ventana (si no se pone b da error)
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)
    
    glClearColor(1.0, 1.0, 1.0, 1.0)                     # Color del buffer (blanco) 
    
    
    # SE ELIMINAN LAS DOS INSTRUCCIONES PORQUE EN CADA VIEWPORT SE DEFINE QUÉ ZONA 
    # DEL MUNDO SE VISUALIZA EN ÉL (VENTANA DE RECORTE)
    # Las dos siguientes líneas son para pintar en 2D
    #glMatrixMode(GL_PROJECTION)                      # Selección de la matriz de proyección
    #gluOrtho2D(cw_xmin, cw_xmax, cw_ymin, cw_ymax)   # left, right, bottom, top. VENTANA DE RECORTE


# #### Modelo del objeto casa
# 
# Función que representa el modelo de un objeto "casa".

# In[5]:


def house():
    
    # Definición de los vértices
    v1 = [1.0, 0.0]
    v2 = [6.0, 0.0]
    v3 = [6.0, 3.0]
    v4 = [1.0, 3.0]
    v5 = [3.0, 0.0]
    v6 = [4.0, 0.0]
    v7 = [4.0, 2.0]
    v8 = [3.0, 2.0]
    v9 = [0.0, 3.0]
    v10 = [7.0, 3.0]
    v11 = [3.5, 5.0]
    
    # Definición de colores
    light_grey = (220/255, 220/255, 220/255)
    dark_grey = (80/255, 80/255, 80/255)
    red = (192/255, 0/255, 0/255)
    
    # Dibujo de la base
    glColor3fv(light_grey)
    glBegin(GL_POLYGON)
    glVertex2fv(v1)
    glVertex2fv(v2)
    glVertex2fv(v3)
    glVertex2fv(v4)
    glEnd()    
    
    # Dibujo de la puerta
    glColor3fv(dark_grey)
    glBegin(GL_POLYGON)
    glVertex2fv(v5)
    glVertex2fv(v6)
    glVertex2fv(v7)
    glVertex2fv(v8)
    glEnd()     

    # Dibujo del tejado
    glColor3fv(red)
    glBegin(GL_POLYGON)
    glVertex2fv(v9)
    glVertex2fv(v10)
    glVertex2fv(v11)
    glEnd()
    


# #### Modelo del objeto sol
# 
# Función que representa el modelo de un objeto "sol". Es una circunferencia de radio 1 centrada en el origen y de color amarillo.

# In[6]:


def sun():
    
    yellow = (243/255, 159/255, 24/255)
    glColor3fv(yellow)
    
    glBegin(GL_POLYGON)
    for angle in range(0,360):
        angle_rad = math.radians(angle)
        glVertex2f(math.cos(angle_rad),math.sin(angle_rad))
    glEnd()


# #### Función de dibujo de  la escena completa (casa + sol)

# In[7]:


def house_sun():
    
    # Preparación de la transformación del sol
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glTranslatef(8,8,0)
    glScalef(2,2,1)
    
    # Dibujoo del sol
    sun()

    # Preparación de la transformación de la casa
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Dibujo de la casa
    house()    


# #### Definición del viewport "zoom-in"

# In[8]:


def viewport_zoom_in():
    
    glViewport(0,0,300,300)      # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)
      
    glMatrixMode(GL_PROJECTION)  # Selección de la matriz de proyección
    glLoadIdentity()             # Cargar la identidad en la matriz PROJECTION
    gluOrtho2D(0, 10, 0, 10)     # left, right, bottom, top. VENTANA DE RECORTE
    
    house_sun()


# #### Definción del viewport "zoom-out"

# In[9]:


def viewport_zoom_out():
    
    glViewport(300,0,300,300)      # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)
    
    glMatrixMode(GL_PROJECTION)    # Selección de la matriz de proyección
    glLoadIdentity()               # Cargar la identidad en la matriz PROJECTION
    gluOrtho2D(0, 50, 0, 50)       # left, right, bottom, top. VENTANA DE RECORTE
    
    house_sun()


# #### Callback de display un viewport

# In[10]:


def display_un_viewport():
   
    glMatrixMode(GL_PROJECTION)    # Selección de la matriz de proyección
    glLoadIdentity()               # Cargar la identidad en la matriz PROJECTION
    gluOrtho2D(0, 20, 0, 20)       # left, right, bottom, top. VENTANA DE RECORTE
    
    glClear(GL_COLOR_BUFFER_BIT)   # Limpia el buffer de dibujo
    
    house_sun()
    
    glFlush()


# #### Callback de display varios viewports

# In[11]:


def display_varios_viewports():
    
    glClear(GL_COLOR_BUFFER_BIT)     # Limpia el buffer de dibujo
    
    viewport_zoom_in()
    viewport_zoom_out()
    
    glFlush()


# #### Función principal que llama a las funciones de inicialización y de dibujo

# In[12]:


def principal():
    init_gl()
    if single_viewport:
        glutDisplayFunc(display_un_viewport)         # Establecer la CALLBACK de display
    else:
        glutDisplayFunc(display_varios_viewports)    # Establecer la CALLBACK de display
    glutMainLoop()                                   # Deja la ventana abierta a la espera de eventos
    


# #### Llamada a la función principal

# In[13]:


principal()


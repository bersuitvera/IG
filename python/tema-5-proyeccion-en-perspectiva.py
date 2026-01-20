#!/usr/bin/env python
# coding: utf-8

# ## Proyección en perspectiva

# In[1]:


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import igv_utils


# In[2]:


from math import sqrt
from math import pi
from math import cos
from math import sin
from math import tan


# In[3]:


# Límites de los ejes
limit = 15
x_min = -limit
y_min = -limit
z_min = -limit
x_max = limit
y_max = limit
z_max = limit


# ### Función de inicialización de la librería con los valores deseados

# In[4]:


def init_gl():
    glutInit()                                     # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)    # Único frame buffer y modo de color RGB y buffer de prof
    glutInitWindowSize(600, 600)                   # (width, height)
    glutInitWindowPosition(100, 100)               # (x pos, y pos)
    glutCreateWindow(b'PROYECCION 3D')             # Creación de la ventana (si no se pone b da error)
    glClearColor(1.0, 1.0, 1.0, 1.0);              # Color del buffer
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)

    glEnable(GL_DEPTH_TEST)                        # HABILITA COMPROBACIÓN DE PROFUNDIDAD EN EL DIBUJO            


# ### Dibujo de pirámaide
# Función que dibuja una pirámide cuadrada recta  con la base de lado 1, de altura 1,
# centrada en el origen y situada en el plano y=0
# El nombre de las caras (frontal, posterior, etc) corresponden a un punto de vista situado en el eje Z positivo, mirando hacia el eje Z negativo.

# In[5]:


def pyramid():
    
    v1 = [-0.5, 0, 0.5]
    v2 = [0.5, 0, 0.5]
    v3 = [0.5, 0, -0.5]
    v4 = [-0.5, 0, -0.5]
    v5 = [0, 1, 0]
    
    # CARA FRONTAL: ROSA
    glColor3f(255/255, 102/255, 204/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v2)
    glVertex3fv(v5)
    glEnd()
    
    # CARA POSTERIOR: NARANJA
    glColor3f(255/255, 153/255, 0/255)
    glBegin(GL_POLYGON);
    glVertex3fv(v3)
    glVertex3fv(v5)
    glVertex3fv(v4)
    glEnd()

    # CARA DERECHA: GRIS
    glColor3f(204/255, 204/255, 204/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v2)
    glVertex3fv(v3)
    glVertex3fv(v5)
    glEnd()
    
    # CARA IZQUIERDA: VERDE
    glColor3f(153/255, 204/255, 0/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v5)
    glVertex3fv(v4)
    glEnd()
    
    # CARA INFERIOR: ROJO
    glColor3f(204/255, 0/255, 0/255)
    glBegin(GL_POLYGON)
    glVertex3fv(v1)
    glVertex3fv(v2)
    glVertex3fv(v3)
    glVertex3fv(v4)
    glEnd()


# ### Dibujo de la escena

# In[6]:


def cube_and_pyramid():
    
    # Dibujo del cubo escalado a 2 en todas las dimensiones y con centro en (0, -5, 0)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glTranslatef(0, 0, -5)
    glScalef(2,2,2)
    igv_utils.cube()
    glPopMatrix()
    
    # Dibujo de la pirámide escalada a 2 en X e Y, y a 5 en Z, Y trasladada a (-3, 0, -3)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glTranslatef(-3, 0, -3)
    glScalef(2,5,2)
    pyramid()
    glPopMatrix()    


# ### Callback de display de perspectiva simétrica
# 
# Callback de display para mostrar la perspectiva simétrica de la escena, con la posibilidad de variar los parámetros de la funciones `gluPerspective(...)`y `gluLookAt(...)`.

# #### CASO 1
# ![image-2.png](attachment:image-2.png)

# #### CASO 2: disminución de fovy
# ![image.png](attachment:image.png)

# #### CASO3: amplicación de fovy, y como consecuencia, ampliación campo de visión en X
# ![image.png](attachment:image.png)

# #### CASO 4: cambio del plano cercano (se posiciona en el centro del cubo)
# ![image.png](attachment:image.png)

# #### CASO 5: cambio de la posición de la cámara al punto (3,3,3)
# ![image.png](attachment:image.png)

# #### CASO 6: ampliación de fovy con respecto al caso 5
# ![image.png](attachment:image.png)

# #### CASO 7: acercamiento del plano lejano (los objetos se salen del frustum)
# ![image.png](attachment:image.png)

# In[ ]:


def display_symmetric_perspective():
      
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    # Obtención de las dimensiones de la ventana para establecer el parámetro aspect de la función gluPerspective
    width = glutGet(GLUT_WINDOW_WIDTH)
    height = glutGet(GLUT_WINDOW_HEIGHT)
    
    option = 2
    
    match option:
        case 1:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 50                # Amplitud en Y
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 0.0;  y0 = 0.0;  z0 = 0.0  
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case 2:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 30                # Amplitud en Y   ===========>>>>>>>  CAMBIO
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 0.0;  y0 = 0.0;  z0 = 0.0  
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0           
        case 3:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 100               # Amplitud en Y   ===========>>>>>>>  CAMBIO
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 0.0;  y0 = 0.0;  z0 = 0.0  
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case 4:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 60               # Amplitud en Y
            aspect = width/height    # Amplitud en X
            near = 5                 # Plano cercano = plano de proyección   ===========>>>>>>>  CAMBIO
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 0.0;  y0 = 0.0;  z0 = 0.0  
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case 5:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 60               # Amplitud en Y
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección   
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 3.0;  y0 = 3.0;  z0 = 3.0       #===========>>>>>>>  CAMBIO
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case 6:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 100               # Amplitud en Y    ===========>>>>>>>  CAMBIO
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección   
            far = 10                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 3.0;  y0 = 3.0;  z0 = 3.0       
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case 7:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 100               # Amplitud en Y    
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección   
            far = 8                  # Plano lejano   #===========>>>>>>>  CAMBIO
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 3.0;  y0 = 3.0;  z0 = 3.0       
            xref = 0.0;  yref = 0.0;  zref = -1.0
            vx = 0.0;  vy = 1.0; vz = 0.0
        case _:
            # Establecimiento de los parámetros de la función gluPerspective
            fovy = 100                # Amplitud en Y
            aspect = width/height    # Amplitud en X
            near = 1                 # Plano cercano = plano de proyección
            far = 15                 # Plano lejano
            
            # Definición de la posición de la cámara (punto de vista)
            x0 = 3.0;  y0 = 3.0;  z0 = 3.0  
            xref = 0.0;  yref = 0.0;  zref = 0.0
            vx = 0.0;  vy = 1.0; vz = 0.0

    # LLamada a ls función de perspectiva simétrica
    gluPerspective(fovy, aspect, near, far)    # Los dós últimos parámetros siempre positivos 
    #igv_utils.print_matrix('p','después de gluPerspective')

    # Preparación del sistema de coordenadas de la vista
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)
    
    
     # Dibujo de los ejes y la escena
    igv_utils.axes(x_min, x_max, y_min, y_max, z_min, z_max, True)
    cube_and_pyramid()
    
    glFlush()
    


# ### Callback de display de perspectiva oblicua
# 
# Función que implementa la perspectiva oblicua.

# In[8]:


def display_oblique_perspective():
      
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
 
    # Establecimiento de los parámetros de la función glFrustum
    left = -1
    right = 3
    bottom = -2
    top = 2
    near = 1
    far = 10
    glFrustum(left, right, bottom, top, near, far)
    
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
     # Definición de la posición de la cámara (punto de vista)
    x0 = 0.0;  y0 = 0.0;  z0 = 0.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
#     x0 = 3.0;  y0 = 3.0;  z0 = 3.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)
    
    
     # Dibujo de los ejes y la escena
    igv_utils.axes(x_min, x_max, y_min, y_max, z_min, z_max, True)
    cube_and_pyramid()
    
    glFlush()
    


# ### Función principal que llama a las funciones de inicialización y de dibujo

# In[9]:


def main():
    init_gl()
#     glutDisplayFunc(display_symmetric_perspective)
    glutDisplayFunc(display_oblique_perspective)
    glutMainLoop()    # Deja la ventana abierta a la espera de eventos
    


# ### Llamada a la función principal

# In[10]:


main()


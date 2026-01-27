#!/usr/bin/env python
# coding: utf-8

# # Informática Gráfica - Práctica grupo 9:
# 
# Grupo formado por:
# - Luis López Valverde
# - José Antonio Martínez Martín
# - Paloma Nogales Clavel
# - Mª Angeles Quiñonero Díaz
# - Alfonso Manuel Vera Rubio
# 
# La escena que se representa en la imagen es un partido 1 contra 1 de baloncesto al aire libre, siendo los elementos que componen la escena:
# - Suelo: compuesto de pista de juego y zona aledaña de césped.
# - Canasta de baloncesto.
# - 2 Jugadores.
# - Balón de baloncesto.
# - Setos con flores en el fondo de la pista.
# - Vallas publicitarias a ambos lados de la pista.
# - 4 Nubes.

# #### Importación de las funciones necesarias

# In[1]:


from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import igv_utils    # Módulo con funciones definidas para la asignatura

from random import randint
from random import choice

from math import sqrt
from math import cos
from math import sin
from math import tan
from math import pi


# #### Definición de las dimensiones de los ejes

# In[2]:


# límites de los ejes de coordenadas

axes_length = 170
xMin = -200
zMin = -200
yMin= -80
xMax= 200
zMax = 200
yMax= 150


# #### Definición de familias/paletas de colores

# In[3]:


# Definición de colores
grey = [128/255, 128/255, 128/255]
blue = [0, 204/255, 1]

yellow_1 = [254/255, 249/255, 231/255]
yellow_2 = [252/255, 243/255, 207/255]
yellow_3 = [247/255, 220/255, 111/255]
yellow_4 = [241/255, 196/255, 15/255]
yellow_5 = [183/255, 149/255, 11/255]

yellow_range = [yellow_1, yellow_2, yellow_3, yellow_4, yellow_5]
light_yellow_range = [yellow_1, yellow_2, yellow_3]
dark_yellow_range = [yellow_3, yellow_4, yellow_5]

brown_1 = [250/255, 229/255, 211/255]
brown_2 = [240/255, 178/255, 122/255]
brown_3 = [230/255, 126/255, 34/255]
brown_4 = [175/255, 96/255, 26/255]
brown_5 = [120/255, 66/255, 18/255]

brown_range = [brown_1, brown_2, brown_3, brown_4, brown_5]
light_brown_range = [brown_1, brown_2, brown_3]
dark_brown_range = [brown_3, brown_4, brown_5]

blue_1 = [214/255, 234/255, 248/255]
blue_2 = [133/255, 193/255, 233/255]
blue_3 = [52/255, 152/255, 219/255]
blue_4 = [40/255, 116/255, 166/255]
blue_5 = [27/255, 79/255, 114/255]
blue_6 = [0, 0, 128]

blue_range = [blue_1, blue_2, blue_3, blue_4, blue_5]
light_blue_range = [blue_1, blue_2, blue_3]
dark_blue_range = [blue_3, blue_4, blue_5]

green_1 = [213/255, 245/255, 227/255]
green_2 = [130/255, 224/255, 170/255]
green_3 = [46/255, 204/255, 113/255]
green_4 = [35/255, 155/255, 86/255]
green_5 = [24/255, 106/255, 59/255]

green_range  = [green_1, green_2, green_3, green_4, green_5]
light_green_range  = [green_1, green_2, green_3]
dark_green_range  = [green_3, green_4, green_5]

red_1 = [250/255, 219/255, 216/255]
red_2 = [241/255, 148/255, 138/255]
red_3 = [231/255, 76/255, 60/255]
red_4 = [176/255, 58/255, 46/255]
red_5 = [120/255, 40/255, 31/255]
red_6 = [255/255, 44/255, 44/255]

red_range = [red_1, red_2, red_3, red_4, red_5]
light_red_range = [red_1, red_2, red_3]
dark_red_range = [red_3, red_4, red_5]


grey_1 = [242/255, 243/255, 244/255]
grey_2 = [215/255, 219/255, 221/255] 
grey_3 = [189/255, 195/255, 199/255] 
grey_4 = [144/255, 148/255, 151/255] 
grey_5 = [98/255, 101/255, 103/255] 

grey_range = [grey_1, grey_2, grey_3, grey_4, grey_5]
light_grey_range = [grey_1, grey_2, grey_3]
dark_grey_range = [grey_3, grey_4, grey_5]

black_5 = [27/255, 38/255, 49/255] 
blanco_1 = [255/255, 255/255, 255/255]
orange=[245/255, 169/255, 39/255]


# #### Función de inicialización de la librería con los valores deseados

# In[4]:


def init_gl():
    glutInit()                                     # Inicializa la librería GLUT
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB | GLUT_DEPTH)    # Único frame buffer y modo de color RGB y buffer de prof
    glutInitWindowSize(1600,1000)                   #(height, width)
    glutInitWindowPosition(20,20)               #(x pos, y pos)
    glutCreateWindow(b'IG. Actividad grupo 9')          # Creación de la ventana (si no se pone b da error)
    glClearColor(1.0, 1.0, 1.0, 1.0);              # Color del buffer
    
    glutSetOption(GLUT_ACTION_ON_WINDOW_CLOSE, GLUT_ACTION_GLUTMAINLOOP_RETURNS)
    
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST)                        # HABILITA COMPROBACIÓN DE PROFUNDIDAD EN EL DIBUJO           


# ### Funciones de apoyo facilitadas

# #### `solid_face_xz(x_size, z_size, colors)`
# 
# 
# Función que dibuja una cara sólida en el plano XZ con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size. >= 2
# -  **largo en Z**: parámetro z_size. >= 2
# -  **grosor (eje Y)**: 1 cubo
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, la cara se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 

# In[5]:


def solid_face_xz(x_size, z_size, colors):
    
    # Comprobar x_size, z_size
    if (x_size < 2) or (z_size < 2):
        print("Error en los parámetros de solid_face_xz")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    for x in range(x_size):
        for z in range(z_size):
            color = choice(colors)       # Generar el color 
            igv_utils.color_cube(color)  # Dibujar el cubo
            glTranslatef(0, 0, 1)        # Desplazamiento en Z
        glTranslatef(1, 0, -z_size)      # Retorno al eje X
        
     
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# #### `solid_face_yz(y_size, z_size, colors)`
# 
# 
# Función que dibuja una cara sólida en el plano YZ.
# 
# -  Se construye a partir de `solid_face_xz` girando 90 grados sobre el eje Z.
# -  Para obtener la cara en YZ con los tamaños y_size, z_size la llamada es: solid_fase_xz(y_size, z_size, colors)
# 
# 
# 

# In[6]:


def solid_face_yz(y_size, z_size, colors):
    
    # Comprobar y_size, z_size
    if (y_size < 2) or (z_size < 2):
        print("Error en los parámetros de solid_face_yz")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    # Preparación de la rotación
    glRotatef(90, 0, 0, 1)

    solid_face_xz(y_size, z_size, colors)
        
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# #### `solid_face_xy(x_size, y_size, colors)`
# 
# 
# Función que dibuja una cara sólida en el plano XY.
# 
# -  Se construye a partir de `solid_face_xz` girando -90 grados sobre el eje X.
# -  Para obtener la cara en XY con los tamaños x_size, y_size la llamada es: solid_fase_xz(x_size, y_size, colors)
# 
# 
# 

# In[7]:


def solid_face_xy(x_size, y_size, colors):
    
    # Comprobar x_size, y_size
    if (x_size < 2) or (y_size < 2):
        print("Error en los parámetros de solid_face_xy")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    # Preparación de la rotación
    glRotatef(-90, 1, 0, 0)

    solid_face_xz(x_size, y_size, colors)

    # Restaurar la matriz MODELVIEW    
    glPopMatrix()


# #### `empty_ortho(x_size, y_size, z_size, colors)`
# 
# 
# Función que dibuja un ortoedro hueco con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size. >= 4
# -  **largo en Y**: parámetro y_size. >= 4
# -  **largo en Z**: parámetro z_size. >= 4
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, el ortoedro se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 
# 
# 

# In[8]:


def empty_ortho(x_size, y_size, z_size, colors):
    
    # Comprobar x_size, y_size, z_size
    if (x_size < 4) or (y_size < 4) or (z_size < 4):
        print("Error en los parámetros de empty_ortho")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()  
    
    # cara inferior
    solid_face_xz(x_size, z_size, colors)
   
    # cara lateral izquierda
    glTranslate(0, 1, 0)
    solid_face_yz(y_size-2, z_size, colors)
    
    # cara lateral derecha
    glTranslate(x_size-1, 0, 0)
    solid_face_yz(y_size-2, z_size, colors)    
    
    # cara posterior
    glTranslate(-(x_size-2), 0, 0)
    solid_face_xy(x_size-2, y_size-2, colors)     
    
    # cara frontal
    glTranslate(0, 0, z_size-1)
    solid_face_xy(x_size-2, y_size-2, colors)
    
    # cara superior
    glTranslate(-1, y_size-2, -(z_size-1))
    solid_face_xz(x_size, z_size, colors) 
    
    # Restaurar la matriz MODELVIEW
    glPopMatrix()
    


# #### `solid_ortho(x_size, y_size, z_size, colors)`
# 
# 
# Función que dibuja un ortoedro sólido con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size. >= 1
# -  **largo en Y**: parámetro y_size. >= 1
# -  **largo en Z**: parámetro z_size. >= 1
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, el ortoedro se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.

# In[9]:


def solid_ortho(x_size, y_size, z_size, colors):
    
    # Comprobar x_size, y_sixe, z_size, density
    if (x_size < 1) or (y_size < 1) or (z_size < 1):
        print("Error en los parámetros de solid_ortho")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    for y in range(y_size):    
        for x in range(x_size):
            for z in range(z_size):
                color = choice(colors) # Generar el color 
                igv_utils.color_cube(color)
                glTranslatef(0, 0, 1)
            glTranslatef(1, 0, -z_size)
        glTranslate(-x_size, 1, 0)
        
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# #### `density_face_xz(x_size, z_size, density, colors)`
# 
# 
# Función que dibuja una cara con una densidad determinada en el plano XZ con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size >= 2
# -  **largo en Z**: parámetro z_size >= 2
# -  **grosor (eje Y)**: 1 cubo
# -  **densidad**: parámetro density. IMPORTANTE, se espera un valor entero.
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, la cara se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 

# In[10]:


def density_face_xz(x_size, z_size, density, colors):
    
    # Comprobar x_size, z_size, density
    if (x_size < 2) or (z_size < 2) or (density < 0):
        print("Error en los parámetros de density_face_xz")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
        
        
    # Cálculo de los puntos necesarios según la densidad
    max_cubes = x_size * z_size
    #print(f"posibles cubos = {x_size} x {z_size} = {max_cubes}")
    
    num_cubes = int((max_cubes * density) / 100)
    #print(f"{density}% de {max_cubes} = {num_cubes}")
    
    n = 0   # Contador para sumar el número de cubos 
        
    for x in range(x_size):
        for z in range(z_size):
            if randint(0,100) < density:   # se pinta el cubo
                color = choice(colors) # Generar el color
                igv_utils.color_cube(color)
                n += 1
            glTranslatef(0, 0, 1)
        glTranslatef(1, 0, -z_size)
    
    #print(f"Se han pintado {n} cubos")
     
    # Restaurar la matriz MODELVIEW    
    glPopMatrix()


# #### `density_ortho(x_size, y_size, z_size, density, colors)`
# 
# 
# Función que dibuja un ortoedro con una densidad determinada con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size >= 2
# -  **largo en Y**: parámetro y_size >= 2
# -  **largo en Z**: parámetro z_size >= 2
# -  **densidad**: parámetro density. IMPORTANTE, se espera un valor entero
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, el ortoedro se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 

# In[11]:


def density_ortho(x_size, y_size, z_size, density, colors):
    
    # Comprobar x_size, y_sixe, z_size, density
    if (x_size < 2) or (y_size < 2) or (z_size < 2) or (density < 0):
        print("Error en los parámetros de density_ortho")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
        
        
    # Cálculo de los puntos necesarios según la densidad
    max_cubes = x_size * y_size * z_size
    #print(f"posibles cubos = {x_size} x {y_size} x {z_size} = {max_cubes}")
    
    num_cubes = int((max_cubes * density) / 100)
    #print(f"{density}% de {max_cubes} = {num_cubes}")
    
    n = 0   # Contador para sumar el número de cubos
        
    for y in range(y_size):    
        for x in range(x_size):
            for z in range(z_size):
                if randint(0,100) < density:   # se pinta el cubo
                    color = choice(colors) # Generar el color
                    igv_utils.color_cube(color)
                    n += 1
                glTranslatef(0, 0, 1)
            glTranslatef(1, 0, -z_size)
        glTranslate(-x_size, 1, 0)
    
    #print(f"Se han pintado {n} cubos")
     
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# #### `empty_face_xz(x_size, z_size, colors)`
# 
# 
# Función que dibuja una cara hueca en el plano XZ con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0 (si la matriz MODELVIEW es la identidad)
# -  **largo en X**: parámetro x_size. >= 3
# -  **largo en Z**: parámetro z_size. >= 3
# -  **grosor (eje Y)**: 1 cubo
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, la cara se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 

# In[12]:


def empty_face_xz(x_size, z_size, colors):
    
    # Comprobar x_size, z_size
    if (x_size < 3) or (z_size < 3):
        print("Error en los parámetros de empty_face_xz")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
       
    for x in range(x_size-1):
        color = choice(colors)
        igv_utils.color_cube(color)
        glTranslatef(1, 0, 0)

            
    for z in range(z_size-1):
        color = choice(colors)
        igv_utils.color_cube(color)
        glTranslatef(0, 0, 1)            
            
    for x in range(x_size-1):
        color = choice(colors)
        igv_utils.color_cube(color)
        glTranslatef(-1, 0, 0)           
            

    for z in range(z_size):
        color = choice(colors)
        igv_utils.color_cube(color)
        glTranslatef(0, 0, -1)   
    
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# #### `empty_pipe_y(x_size, y_size, z_size, colors)`
# 
# 
# Función que dibuja un "tubo" hueco en el eje Y con las siguientes características:
# 
# -  **elemento básico**: cubo de lado uno
# -  **esquina posterior izquierda**: cubo centrado en 0,0,0
# -  **largo en X**: parámetro x_size. >= 3
# -  **largo en Y**: parámetro y_size. >= 3
# -  **largo en Z**: parámetro z_size. >= 3
# -  **colores**: parámetro colors. Array de colores, si tiene sólo un elemento, el ortoedro se dibuja en ese color y si tiene varios, se dibuja mezclándolos aleatoriamente.
# 
# 
# 

# In[13]:


def empty_pipe_y(x_size, y_size, z_size, colors):
    
    # Comprobar x_size, y_size, z_size
    if (x_size < 3) or (y_size < 3) or (z_size < 3):
        print("Error en los parámetros de empty_pipe_y")
        return
    
    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()

    for y in range(y_size):
        empty_face_xz(x_size, z_size, colors)
        glTranslatef(0,1,0)
        
    # Restaurar la matriz MODELVIEW
    glPopMatrix()


# ### Funciones para representar la escena

# #### Función para dibujar un jugador
# Se pasa como parámetros el color de piel, color de camiseta, color de pantalón y color de la cinta de la cabeza

# In[14]:


def player(color_piel, color_camiseta, color_pantalon, color_cinta):
    glMatrixMode(GL_MODELVIEW)
    
    #zapato derecho
    glPushMatrix()
    empty_ortho(4,4,7,[black_5])
    glPopMatrix()
    
    #pierna derecha
    glPushMatrix()
    glTranslatef(0,4,0)
    empty_ortho(4,15,4,color_piel)
    glPopMatrix()
    
    #pierna izquierda
    glPushMatrix()
    glTranslatef(6,12,-8)
    empty_ortho(4,4,8,color_piel)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(6,12,0)
    empty_ortho(4,7,4,color_piel)
    glPopMatrix()
    
   
    #zapato izquierdo
    glPushMatrix()
    glTranslatef(6,9,-12)
    empty_ortho(4,7,4,[black_5])
    glPopMatrix()
  
    
    #pantalón
    glPushMatrix()
    glTranslatef(0,19,-2)
    empty_ortho(10,8,8,color_pantalon)
    glPopMatrix()
    
    
     #número: se va formando mediante cubos de color negro
    
    glPushMatrix()
    glTranslatef(3,31,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(3,32,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(3,33,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(3,34,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()

    glPushMatrix()
    glTranslatef(3,35,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()

    glPushMatrix()
    glTranslatef(3,36,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()

    glPushMatrix()
    glTranslatef(3,37,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(4,31,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5,31,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(4,34,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5,34,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(4,37,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5,37,-2)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    #brazo derecho
    glPushMatrix()
    glTranslatef(-4,36,0)
    empty_ortho(4,6,4,color_piel)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(-4,32,0)
    empty_ortho(4,4,13,color_piel)
    glPopMatrix()
    
    #brazo izquierdo
    glPushMatrix()
    glTranslatef(10,36,0)
    empty_ortho(4,6,4,color_piel)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(10,32,0)
    empty_ortho(4,4,13,color_piel)
    glPopMatrix()
    
    #cuerpo
    glPushMatrix()
    glTranslatef(0,27,-2)
    empty_ortho(10,15,8, color_camiseta)
    glPopMatrix()
    
   
    #cabeza
    glPushMatrix()
    glTranslatef(1,42,0)
    empty_ortho(8,8,8,color_piel)
    glPopMatrix()
    
    #ojos: dos cubos de color negro separados por 3 en x
    glPushMatrix()
    glTranslatef(3,46,8)
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(6, 46, 8)  
    igv_utils.color_cube([black_5])
    glPopMatrix()
    
    #boca: dos cubos rojos unidos
    glPushMatrix()
    glTranslatef(4, 44, 8)  
    igv_utils.color_cube([red_3])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(5, 44, 8)  
    igv_utils.color_cube([red_3])
    glPopMatrix()
    
    #cinta: por sencillez se ha realizado como solid_face que sobresale una unidad sobre la cabeza.
    glPushMatrix()
    glTranslatef(0, 48, -1)  
    solid_face_xz(10,10,color_cinta)
    glPopMatrix()
    
    


# ### Funciones para dibujar una valla publicitaria:
# 
# Para dibujar una valla se definirá:
# - La valla o soporte
# - El logotipo
# - Las letras de la marca (PEPSI)

# #### Función que dibuja la valla o soporte
# 
# 
# Función que dibuja un panel publicitario en el eje XY con las siguientes características:
# 
# -  **ancho**: ancho de la valla
# -  **alto**: alto de la valla
# -  **color_fondo**: color del fondo publicitario
# 
# Sobre ella se dibujará el logotipo y marca (en este caso PEPSI)

# In[15]:


def panel_publicitario(ancho,alto,color_fondo):

    # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
 
    # Ortoedro de fondo 1
    solid_ortho(ancho,alto,1,color_fondo)
    glPopMatrix()
            

    # Marco publicitario
    for a in range (0,ancho,1):
            # Marco inferior
            glPushMatrix()
            glTranslate(a,0,0.5)
            igv_utils.color_cube(black_5)
            glPopMatrix()

            # Marco superior
            glPushMatrix()
            glTranslate(a,alto,0.5)
            igv_utils.color_cube(black_5)
            glPopMatrix()

    for b in range (0,alto,1):
            # Marco izquierdo
            glPushMatrix()
            glTranslate(0,b,0.5)
            igv_utils.color_cube(black_5)
            glPopMatrix()

            # Marco derecho
            glPushMatrix()
            glTranslate(ancho-1,b,0.5)
            igv_utils.color_cube(black_5)
            glPopMatrix()
            


# #### Función logotipo
# 
# 
# Función que dibuja el logotipo de la marca Pepsi:
# 
# 

# In[16]:


def logotipo ():

   # Preservar la matriz MODELVIEW
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    
    # Color rojo del logo
    glTranslate(3,9,0)
    solid_ortho(4,3,1,[red_6])
    glPopMatrix()

    # Color blanco del logo
    glPushMatrix()
    glTranslate(2,6,0)
    solid_ortho(6,3,1,[blanco_1])
    glPopMatrix()

    # Color azul del logo
    glPushMatrix()
    glTranslate(3,3,0)
    solid_ortho(4,3,1,[blue_6])
    glPopMatrix()
    
  
    
    


# #### Función Trazas
# 
# 
# Función que dibuja las trazas que se necesitan para dibujar letras:
# 
# -  **parámetro p**: tipo de traza vertical larga, vertical corta u horizontal

# In[17]:


def trazas(p):

    glMatrixMode(GL_MODELVIEW)
   
    if p == "vert_1":
        # Traza vertical larga
        for a in range (0,10,1):
            glPushMatrix()
            glTranslatef(0,a,0)
            igv_utils.color_cube(blanco_1)
            glPopMatrix()
            
    elif p == "vert_2":
        # Traza horizontal
        for b in range (0,5,1):
            glPushMatrix()
            glTranslatef(0,b,0)
            igv_utils.color_cube(blanco_1)
            glPopMatrix()
            

    elif p == "horiz":
        # Traza vertical corta
        for c in range (0,5,1):
            glPushMatrix()
            glTranslatef(c,0,0)
            igv_utils.color_cube(blanco_1)
            glPopMatrix()
    


# #### Función que dibuja la letra "P"

# In[18]:


def letra_p():
 
    glMatrixMode(GL_MODELVIEW)
    
    glPushMatrix()
    trazas("vert_1")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0,9,0)
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(5,5,0)
    trazas("vert_2")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0,5,0)
    trazas("horiz")
    glPopMatrix()
    


# #### Función que dibuja la letra "E"

# In[19]:


def letra_e():

    glMatrixMode(GL_MODELVIEW)
    
    glPushMatrix()
    trazas("vert_1")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0,9,0)
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0,5,0)
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    trazas("horiz")
    glPopMatrix()


# #### Función que dibuja la letra "S"

# In[20]:


def letra_s():

    glMatrixMode(GL_MODELVIEW)

    glPushMatrix()
    glTranslatef(0,9,0)
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0,5,0)
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    trazas("horiz")
    glPopMatrix()

    glPushMatrix()
    glTranslatef(4,0,0)
    trazas("vert_2")
    glPopMatrix()
 
    glPushMatrix()
    glTranslatef(0,5,0)
    trazas("vert_2")
    glPopMatrix()
    


    


# #### Letra "I"
# 
# 
# Función que dibuja la letra "I":

# In[21]:


def letra_i():

    glMatrixMode(GL_MODELVIEW)
    
    glPushMatrix()
    trazas("vert_1")
    glPopMatrix()


# #### Función que invoca a las funicones de letras para crear la palabra "PEPSI"

# In[22]:


def pepsi():

    glPushMatrix()
    glTranslate(0,0,0)
    letra_p()
    glPopMatrix()

    glPushMatrix()
    glTranslate(7,0,0)
    letra_e()
    glPopMatrix()

    glPushMatrix()
    glTranslate(14,0,0)
    letra_p()
    glPopMatrix()

    glPushMatrix()
    glTranslate(21,0,0)
    letra_s()
    glPopMatrix()

    glPushMatrix()
    glTranslate(28,0,0)
    letra_i()
    glPopMatrix()
    


# #### Función que dibuja una valla publicitaria con el logotipo y letras de PEPSI 

# In[23]:


def valla():
    
    glPushMatrix()
    logotipo()
    glPopMatrix()

    glPushMatrix()
    panel_publicitario(42,15,[blue_3])
    glPopMatrix()

    glPushMatrix()
    glTranslatef(10,3,0.5)
    pepsi()
    glPopMatrix()
    


def fila_par ():
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(4,4,3,dark_red_range)

def fila_impar ():
    solid_ortho(4,4,3,dark_red_range)
    glTranslatef(6,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)
    glTranslatef(10,0,0)
    solid_ortho(8,4,3,dark_red_range)

def borde ():
    solid_ortho (48,1,3,dark_grey_range)


def muro ():
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    fila_par()
    glPopMatrix()
    glPushMatrix()
    glTranslatef(0,6,0)
    fila_impar()
    glPopMatrix()
    glPushMatrix()
    glTranslatef(0,12,0)
    fila_par()
    glPopMatrix()
    glPushMatrix()
    glTranslatef(0,18,0)
    fila_impar()
    glPopMatrix()
    glPushMatrix()
    glTranslatef(-2,24,0)
    borde()
    glPopMatrix()











# ### Funcion para dibujar la canasta

# In[24]:



def canasta():

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()

 
    glPushMatrix()
    # Base de 18x18.
    glTranslatef(-9, 0, -9)             
    empty_ortho(18, 4, 18, grey_range)  
    glPopMatrix()
 
 
    glPushMatrix()
    # Poste de 4x4. Centro 0. Inicio = -2.
    # Empieza en Y=4 
    glTranslatef(-2, 4, -2)             
    empty_pipe_y(4, 70, 4, dark_grey_range) 
    glPopMatrix()

    # Tablero
    glPushMatrix()
    # Ancho 30. Centro 0  Inicio -15.
    glPushMatrix()
    glTranslatef(-15, 60, 2)
    solid_ortho(30, 23, 2, dark_red_range) 
    glPopMatrix()

    # El tablero acaba en Z=4 (Empezó en 2 + grosor 2).
    # Ponemos el marco en Z=4.1 para que se vea encima.
    
    z_marco = 4.1
    y_base_marco = 64 # Altura donde empieza el marco y el aro
    
    # Tira INFERIOR (Ancho 14 -> Inicio -7)
    glPushMatrix()
    glTranslatef(-7, y_base_marco, z_marco) 
    solid_ortho(14, 1, 1, light_grey_range)
    glPopMatrix()

    # Tira SUPERIOR
    glPushMatrix()
    glTranslatef(-7, y_base_marco + 10, z_marco) 
    solid_ortho(14, 1, 1, light_grey_range) 
    glPopMatrix()

    # Tira IZQUIERDA (Grosor 1. Posición X = -7)
    glPushMatrix()
    glTranslatef(-7, y_base_marco, z_marco) 
    solid_ortho(1, 11, 1, light_grey_range) 
    glPopMatrix()

    # Tira DERECHA 
    # X = Inicio(-7) + AnchoMarco(14) - GrosorTira(1) = 6
    glPushMatrix()
    glTranslatef(6, y_base_marco, z_marco) 
    solid_ortho(1, 11, 1, light_grey_range) 
    glPopMatrix()

    glPopMatrix() # Fin grupo tablero

  
    glPushMatrix()
    # Ancho 12. Centro 0 -> Inicio -6.
    # Z: Un poco más afuera que el marco (4.5)
    glTranslatef(-6, 64, 4.5)                   
    empty_pipe_y(12, 3, 8, dark_grey_range)
    glPopMatrix()


    # RED

    glPushMatrix()
    # Red ancho 10. Centro 0 -> Inicio -5.
    glTranslatef(-5, 57, 7) 
    density_ortho(10, 7, 4, 25, light_grey_range)
    glPopMatrix()

    glPopMatrix() # Fin canasta


# ### Código para dibujar la pista de juego, suelo de alrededor y setos en el fondo de la pista

# In[25]:


# Función que coloca un arbusto floral en dos colores: color de las flores (light_red, light_yellow, dark_red, dark_yellow) y el color de base (light_green)
def arbusto(colors1, colors2):
    glPushMatrix()
    density_ortho(10, 10, 10, 10, colors1)
    density_ortho(10, 10, 10, 5, colors2)
    glPopMatrix()

# Función que dibuja la cancha de streetball y el entorno del parque
def cancha():
    glPushMatrix()
    glTranslatef(-110, -2, -30)
    density_face_xz(220, 200, 60, dark_green_range)      #El coste computacional de hacerlo con la función density es menor
    density_face_xz(220, 200, 20, light_yellow_range)    #En Murcia hay poca agua y el cesped siempre tiene algo de amarillo
    glPopMatrix()
    glPushMatrix()
    glTranslatef(-60, -1, 0)                           #Cancha streetball 
    solid_face_xz(120, 150, dark_red_range)   
    glPopMatrix()
    glPushMatrix()
    glTranslatef(-60, 0, 0)                            #Líneas de la cancha
    empty_face_xz(120,150,[blanco_1]) 
    glPopMatrix()
    glPushMatrix()
    glTranslatef(-15, 0, 0)
    empty_face_xz(30,70,[blanco_1]) 
    glPopMatrix()
    glPushMatrix()   # Decoración - arbustos. Los traslados son relativos al anterior arbusto.
    glTranslatef(-65, 1, -15)
    arbusto(light_red_range,light_green_range) #arbusto1
    glTranslatef(15, 0, 0)
    arbusto(light_yellow_range,light_green_range) #arbusto2
    glTranslatef(15, 0, 0)
    arbusto(dark_yellow_range,light_green_range) #arbusto3
    glTranslatef(50,0,0)
    arbusto(dark_red_range,light_green_range) #arbusto4
    glTranslatef(15,0,0)
    arbusto(light_yellow_range,light_green_range) #arbusto5
    glTranslatef(15,0,0)
    arbusto(dark_yellow_range,light_green_range) #arbusto6
    glPopMatrix()


# #### Dibujar Balón
# 
# Función que dibuja un balón de basket. Se le pasa como parámetro el color principal. 

# In[26]:


def balon(color):

    
    glPushMatrix()
    glTranslatef(0, 3, 0)  
    solid_face_xz(8,8,[black_5])
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(3, 0, 0)
    solid_face_yz(8,8,[black_5])
    glPopMatrix()
    
    glPushMatrix()
    empty_ortho(8,8,8,color)
    glPopMatrix()


# #### Dibujar nube
# 
# Una nube se define como 5 capas superpuestas de dimensiones "x", "z" aleatorias dentro de un rango y altura 1. De esta manera cada vez que se ejecuta la visualización el cielo es distinto.

# In[27]:


def nube(lon_x, lon_z):
    
    #primera capa
    glPushMatrix()
    longx1 = randint(20,lon_x)
    longz1 = randint(20,lon_z)
    density_face_xz(longx1,longz1,100,blue_range)
    #segunda capa"
    glTranslatef(0,1,0)
    longx1 = randint(20,lon_x)
    longz1 = randint(20,lon_z)
    density_face_xz(longx1,longz1,100,blue_range)
    #Tercera capa
    glTranslatef(0,1,0)
    longx1 = randint(20,lon_x)
    longz1 = randint(20,lon_z)
    density_face_xz(longx1,longz1,100,blue_range)
    #Cuarta capa
    glTranslatef(0,1,0)
    longx1 = randint(20,lon_x)
    longz1 = randint(20,lon_z)
    density_face_xz(longx1,longz1,100,blue_range)
    #Quinta capa
    glTranslatef(0,1,0)
    longx1 = randint(20,lon_x)
    longz1 = randint(20,lon_z)
    density_face_xz(longx1,longz1,100,blue_range)
   
    glPopMatrix()


# ### Función dibujar escena
# 
# Compone la escena a partir de todos los elementos anteriores

# In[28]:


def dibuja_escena():
# Se dibuja la escena
    
    #dibujo canasta
    # glPushMatrix()
    # glTranslatef(0,0,-10)
    # canasta()
    # glPopMatrix()
    muro()
    # #dibujo la cancha
    # glPushMatrix()
    # glTranslatef(0,0,0)
    # cancha()
    # glPopMatrix()
    
    # #dibujo tres vallas publicitarias a cada lado de la cancha
    # glPushMatrix()
    # glTranslatef(-100,0,40) #se coloca al lado izquierdo mirando al frente
    # glRotatef(90,0,10,0) #se rota para ponerla al lado izquierdo de la cancha
    # valla()
    # glTranslatef(-42,0,0) #se coloca a continuación de la valla anterior
    # valla()
    # glTranslatef(-42,0,0) #se coloca a continuación de la valla anterior
    # valla()
    # glPopMatrix()
    # glPushMatrix()
    # glTranslatef(100,0,0) #se coloca al lado derecho mirando al frente
    # glRotatef(-90,0,10,0) #se rota para ponerla en el lado derecho de la cancha
    # valla()
    # glTranslatef(42,0,0) #se coloca a continuación de la valla anterior
    # valla()
    # glTranslatef(42,0,0) #se coloca a continuación de la valla anterior
    # valla()
    # glPopMatrix()

    #dibujo los dos jugadores
    # glPushMatrix()
    # glTranslatef(0,0,30) #se traslada 30 unidades en z, de espaldas a la canasta
    # player([brown_2],[red_4],[blue_3],[blue_2]) #se dibuja el jugador1 
    # glTranslatef(0,0,70) #se posiciona delante del jugador 1
    # glRotatef(180,0,10,0) #se rota 180 para quedar de cara al jugador 1
    # player([brown_5],[green_2],[yellow_4],[green_3]) #se dibuja jugador 2
    # glPopMatrix()
    
    # #dibujo el balón entre los jugadores
    # glPushMatrix()
    # glTranslatef(0,60,60)
    # balon([orange])
    # glPopMatrix()
    
    # Dibujo 4 nubes de tamaño aleatorio en distintas posiciones
    
    # glPushMatrix()
    # glTranslatef(30,100,50)
    # nube(70,50)
    # glPopMatrix()
    
    # glPushMatrix()
    # glTranslatef(-100,90,0)
    # nube(70,50)
    # glPopMatrix()
    
    # glPushMatrix()
    # glTranslatef(70,85,-50)
    # nube(70,50)
    # glPopMatrix()
    
    # glPushMatrix()
    # glTranslatef(-40,100,-40)
    # nube(70,50)
    # glPopMatrix()


# ### Funciones de los viewports
# 
# La callback de display `display` muestra 4 viewports con distintas proyecciones del mundo, para ello invoca a las 4 funciones siguientes:
# 
# - viewport_cabinet: proyección paralela oblicua caballera o gabinete.
# - viewport_ortho_front: proyección paralela ortogonal vista frontal (hacia Zworld-)
# - viewport_ortho_right: proyección paralela ortogonal vista lateral derecha (con el punto de vista hacia XWorld-)
# - Viewport viewport_isometric: proyección en perspectiva simétrica u oblicua.

# ### Vista Gabinete
# 
# ![image.png](attachment:image.png)

# In[29]:


def viewport_cabinet(xMin, xMax, yMin, yMax, dNear, dFar):

    # Definición del viewport
    glViewport(0,500,800,500)   # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)

    
    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN 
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
    
    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN (tipo de proyección) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(cabinet_matrix)   # definición de la proyección (tipo gabinete)
    
    ###############################################################
    
    # Definición del volumen de recorte
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar) 

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Definición de la posición de la cámara (punto de vista)
    # valor por defecto de lookAt (punto de vista hacia Zworld-)
    x0 = 0.0;  y0 = 0.0;  z0 = 0.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)   # Se podría eliminar porque se usa el valor por defecto
    igv_utils.axes(xMin, xMax, yMin, yMax, dNear, dFar, True)
    dibuja_escena()
    
       
    # Dibujo de una etiqueta
    igv_utils.draw_text_3d("VISTA GABINETE", -30.0, -30.0, 150.0)


# ### Vista Frontal
# 
# ![image.png](attachment:image.png)

# In[30]:


def viewport_ortho_front(xMin, xMax, yMin, yMax, dNear, dFar):
    
    # Definición del viewport
    glViewport(800, 500, 800,500)   # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)
    
        
    # Preparación de la proyección ortogonal
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar) 

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Definición de la posición de la cámara (punto de vista). Valor por defecto de lookAt (punto de vista hacia Zworld-)
    x0 = 0.0;  y0 = 0.0;  z0 = 0.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)   # Se podría eliminar porque se usa el valor por defecto
    
    # Dibujo de los ejes y la casa
    igv_utils.axes(xMin, xMax, yMin, yMax, dNear, dFar, True)
    dibuja_escena()
    
    # Dibujo de una etiqueta  
    igv_utils.draw_text_3d("VISTA FRONTAL", -40.0, -30.0, 0.0)


# ### Vista Lateral Derecho
# 
# ![image.png](attachment:image.png)

# In[31]:


def viewport_ortho_right(xMin, xMax, yMin, yMax, dNear, dFar):
    
    # Definición del viewport
    glViewport(0,0,800,500)   # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)
    
    # Preparación de la proyección ortogonal
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar) 
  
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    # Definición de la posición de la cámara (punto de vista). Punto de vista hacia Xworld-
    x0 = 0.0;  y0 = 0.0;  z0 =0.0;  xref = -1;  yref = 0.0;  zref = 0.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)
    
    # Dibujo de los ejes y la casa
    igv_utils.axes(xMin, xMax, yMin, yMax, dNear, dFar, True)
    dibuja_escena()
    
    # Dibujo de una etiqueta
    igv_utils.draw_text_3d("VISTA LATERAL DERECHO", 0.0, -30.0, 10.0)
    


# ### Vista Isométrica
# 
# ![image.png](attachment:image.png)

# In[32]:


def viewport_isometric(xMin, xMax, yMin, yMax, dNear, dFar):

    # Definición del viewport
    glViewport(800, 0, 800, 500)   # glViewport(x_lower_left_corner, y_lower_left_corner, width, height)

    ###############################################################
    # PREPARACIÓN DE LA PROYECCIÓN ISOMÉTRICA
    ###############################################################

    # PREPARACIÓN DE LA MATRIZ DE CONVERSIÓN ISOMÉTRICA
    factor = pi / 180                  # Factor de conversión de grados a radianes
    angle_x = 35.264                   # Rotación alrededor del eje X
    angle_y = 45                       # Rotación alrededor del eje Y

    # Conversión a radianes
    angle_x = angle_x * factor
    angle_y = angle_y * factor

    # Componentes de la matriz isométrica
    cos_x = cos(angle_x)
    sin_x = sin(angle_x)
    cos_y = cos(angle_y)
    sin_y = sin(angle_y)

    # Matriz de proyección isométrica
    isometric_matrix = [
        cos_y, sin_x * sin_y,  0, 0,  # Transformación en X
        0,    cos_x,           0, 0,  # Transformación en Y
        -sin_y, sin_x * cos_y, cos_x, 0,  # Transformación en Z
        0,    0,              0, 1   # No desplazamiento
    ]

    # DEFINICIÓN DE LA MATRIZ DE PROYECCIÓN
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMultMatrixf(isometric_matrix)   # definición de la proyección isométrica

    ###############################################################
    
    # Definición del volumen de recorte
    glOrtho(xMin, xMax, yMin, yMax, dNear, dFar)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Definición de la posición de la cámara (punto de vista)
    x0 = 0.0;  y0 = 0.0;  z0 = 0.0;  xref = 0.0;  yref = 0.0;  zref = -1.0;  vx = 0.0;  vy = 1.0; vz = 0.0
    gluLookAt(x0, y0, z0, xref, yref, zref, vx, vy, vz)   # Se podría eliminar porque se usa el valor por defecto

    # Dibujo de los ejes y la casa
    
    igv_utils.axes(xMin, xMax, yMin, yMax, dNear, dFar, True)
    dibuja_escena()

    # Dibujo de una etiqueta
    #glColor3f([black_5])
    igv_utils.draw_text_3d("VISTA ISOMÉTRICA", -30.0, -50.0, 120.0)


# ### Callback de display 
# 
# Dibujo de cada uno de los viewport
# 
# ![image.png](attachment:image.png)

# In[33]:


def display():
    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)    # RESETEO DE LOS BUFFERS
    dNear = -zMax
    dFar = 200

    viewport_cabinet(xMin, xMax, yMin, yMax, dNear, dFar)
    viewport_ortho_front(xMin, xMax, yMin, yMax, dNear, dFar)
    viewport_ortho_right(xMin, xMax, yMin, yMax, dNear, dFar)
    viewport_isometric(xMin, xMax, yMin, yMax, dNear, dFar)
    glFlush()


# ### Función principal que llama a las funciones de inicialización y de dibujo

# In[34]:


def main():
    init_gl()
    glutDisplayFunc(display)
    glutMainLoop() 
    


# ### Llamada a la función principal

# In[ ]:


main()


# ### Hoja de Control
# 
# ![image-2.png](attachment:image-2.png)

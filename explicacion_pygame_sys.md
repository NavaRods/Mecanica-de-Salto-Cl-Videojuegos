# Guía Completa de Pygame y Sys - Funciones Utilizadas en el Juego

## Introducción

Este documento explica todas las funciones de **pygame** y **sys** que se utilizan en tu juego de plataformas. Te ayudará a entender cómo funciona cada función y cuándo usarla.

---

## 📚 MÓDULO SYS

### `sys.exit()`
**¿Qué hace?** Termina completamente el programa de forma segura.

**En tu código:**
```python
if event.type == pygame.QUIT:
    self.running = False
    pygame.quit()
    sys.exit()
```

**¿Cuándo usarlo?** Cuando quieres cerrar el juego completamente. Es la forma correcta de terminar un programa Python.

**Ejemplo simple:**
```python
import sys
print("Presiona Enter para salir...")
input()
sys.exit()  # Termina el programa
```

---

## 🎮 MÓDULO PYGAME

### 🔧 **INICIALIZACIÓN**

#### `pygame.init()`
**¿Qué hace?** Inicializa todos los módulos de pygame que necesitas.

**En tu código:**
```python
def __init__(self):
    pygame.init()  # ¡Siempre al principio!
```

**¿Por qué es importante?** Sin esto, pygame no funcionará. Es como "encender" pygame.

---

### 🖥️ **CONFIGURACIÓN DE PANTALLA**

#### `pygame.display.set_mode((ancho, alto))`
**¿Qué hace?** Crea la ventana del juego con el tamaño especificado.

**En tu código:**
```python
self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
```

**Parámetros:**
- `(ancho, alto)`: Tamaño de la ventana en píxeles
- Ejemplo: `(800, 600)` = ventana de 800x600 píxeles

#### `pygame.display.set_caption("Título")`
**¿Qué hace?** Establece el título de la ventana del juego.

**En tu código:**
```python
pygame.display.set_caption(TITLE)
```

#### `pygame.display.flip()`
**¿Qué hace?** Actualiza toda la pantalla con los cambios que has dibujado.

**En tu código:**
```python
def draw(self):
    # ... dibujar cosas ...
    pygame.display.flip()  # ¡Muestra todo en pantalla!
```

**¿Por qué es necesario?** Sin esto, no verías nada en pantalla. Es como "refrescar" la pantalla.

---

### ⏰ **CONTROL DE TIEMPO**

#### `pygame.time.Clock()`
**¿Qué hace?** Crea un objeto para controlar la velocidad del juego.

**En tu código:**
```python
self.clock = pygame.time.Clock()
```

#### `clock.tick(FPS)`
**¿Qué hace?** Controla que el juego corra a la velocidad correcta (FPS = Frames Per Second).

**En tu código:**
```python
def run(self):
    while self.running:
        self.clock.tick(FPS)  # Mantiene 60 FPS
```

**¿Qué es FPS?** Cuántas veces por segundo se actualiza el juego. 60 FPS = 60 veces por segundo.

#### `pygame.time.get_ticks()`
**¿Qué hace?** Devuelve el tiempo transcurrido en milisegundos desde que pygame se inició.

**En tu código:**
```python
hit.collected_at = pygame.time.get_ticks()
```

**Uso común:** Para medir tiempo, crear temporizadores, etc.

---

### 🎨 **FUENTES Y TEXTO**

#### `pygame.font.SysFont("nombre_fuente", tamaño)`
**¿Qué hace?** Crea una fuente para escribir texto en pantalla.

**En tu código:**
```python
self.font = pygame.font.SysFont("Arial", 24)
self.small_font = pygame.font.SysFont("Arial", 18)
```

**Parámetros:**
- `"nombre_fuente"`: "Arial", "Times", "Courier", etc.
- `tamaño`: Tamaño de la fuente en píxeles

#### `font.render("texto", True, color)`
**¿Qué hace?** Convierte texto en una imagen que puedes dibujar.

**En tu código:**
```python
material_text = self.font.render(f"Materiales: {self.player.materials}", True, WHITE)
```

**Parámetros:**
- `"texto"`: El texto que quieres mostrar
- `True`: Si quieres texto suave (antialiasing)
- `color`: Color del texto en RGB, ej: `(255, 255, 255)` = blanco

---

### 🎯 **EVENTOS Y ENTRADA**

#### `pygame.event.get()`
**¿Qué hace?** Obtiene todos los eventos que han ocurrido (teclas presionadas, clics, etc.).

**En tu código:**
```python
def events(self):
    for event in pygame.event.get():  # Revisa todos los eventos
        if event.type == pygame.QUIT:
            # Usuario cerró la ventana
```

**Tipos de eventos comunes:**
- `pygame.QUIT`: Usuario cerró la ventana
- `pygame.KEYDOWN`: Tecla presionada
- `pygame.KEYUP`: Tecla soltada
- `pygame.MOUSEBUTTONDOWN`: Clic del mouse

#### `pygame.key.get_pressed()`
**¿Qué hace?** Devuelve qué teclas están siendo presionadas AHORA MISMO.

**En tu código:**
```python
keys = pygame.key.get_pressed()
if keys[pygame.K_a]:  # Tecla A presionada
    self.acc.x = -PLAYER_ACC
```

**Teclas comunes:**
- `pygame.K_a`, `pygame.K_d`: Teclas A y D
- `pygame.K_w`, `pygame.K_s`: Teclas W y S
- `pygame.K_SPACE`: Barra espaciadora
- `pygame.K_UP`, `pygame.K_DOWN`: Flechas arriba/abajo

---

### 🖼️ **SUPERFICIES E IMÁGENES**

#### `pygame.Surface((ancho, alto))`
**¿Qué hace?** Crea una superficie (como una imagen) donde puedes dibujar.

**En tu código:**
```python
self.image = pygame.Surface((40, 60))  # Superficie de 40x60 píxeles
```

#### `surface.fill(color)`
**¿Qué hace?** Llena toda la superficie con un color.

**En tu código:**
```python
self.image.fill(PLAYER_COLOR)  # Llena con color azul
```

#### `surface.get_rect()`
**¿Qué hace?** Obtiene un rectángulo que representa el área de la superficie.

**En tu código:**
```python
self.rect = self.image.get_rect()
self.rect.center = (x, y)  # Centra el rectángulo en (x, y)
```

**Propiedades del rectángulo:**
- `rect.x`, `rect.y`: Posición superior izquierda
- `rect.center`: Centro del rectángulo
- `rect.left`, `rect.right`: Lados izquierdo y derecho
- `rect.top`, `rect.bottom`: Lados superior e inferior

#### `screen.blit(surface, posicion)`
**¿Qué hace?** Dibuja una superficie en la pantalla en la posición especificada.

**En tu código:**
```python
self.screen.blit(self.player.image, self.player.rect)
```

**Parámetros:**
- `surface`: La imagen/superficie que quieres dibujar
- `posicion`: Dónde dibujarla (puede ser coordenadas o rectángulo)

---

### 🎨 **DIBUJO**

#### `screen.fill(color)`
**¿Qué hace?** Llena toda la pantalla con un color (como borrar y empezar de nuevo).

**En tu código:**
```python
self.screen.fill(BLACK)  # Pantalla negra
```

#### `pygame.draw.rect(screen, color, rectangulo, grosor)`
**¿Qué hace?** Dibuja un rectángulo en pantalla.

**En tu código:**
```python
pygame.draw.rect(self.screen, MENU_TEXT_COLOR, 
                (menu_x, menu_y, menu_width, menu_height), 2)
```

**Parámetros:**
- `screen`: Dónde dibujar
- `color`: Color del rectángulo
- `rectangulo`: Posición y tamaño `(x, y, ancho, alto)`
- `grosor`: Grosor del borde (0 = relleno completo)

---

### 🎭 **SPRITES Y GRUPOS**

#### `pygame.sprite.Sprite`
**¿Qué hace?** Clase base para crear objetos que se pueden dibujar y mover.

**En tu código:**
```python
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()  # ¡Importante!
```

**¿Qué necesitas?** Siempre necesitas:
- `self.image`: La imagen del sprite
- `self.rect`: El rectángulo que define su posición

#### `pygame.sprite.Group()`
**¿Qué hace?** Crea un grupo para manejar múltiples sprites juntos.

**En tu código:**
```python
self.all_sprites = pygame.sprite.Group()
self.platforms = pygame.sprite.Group()
```

#### `group.add(sprite)`
**¿Qué hace?** Añade un sprite al grupo.

**En tu código:**
```python
self.all_sprites.add(self.player)
```

#### `group.draw(screen)`
**¿Qué hace?** Dibuja todos los sprites del grupo en pantalla.

**En tu código:**
```python
self.platforms.draw(self.screen)
```

#### `pygame.sprite.spritecollide(sprite, grupo, dokill)`
**¿Qué hace?** Detecta colisiones entre un sprite y un grupo de sprites.

**En tu código:**
```python
hits = pygame.sprite.spritecollide(self.player, self.platforms, False)
for plat in hits:
    # El jugador chocó con esta plataforma
```

**Parámetros:**
- `sprite`: El sprite que está chocando
- `grupo`: El grupo contra el que choca
- `dokill`: Si eliminar los sprites que chocan (True/False)

---

### 🧮 **MATEMÁTICAS**

#### `pygame.Vector2(x, y)`
**¿Qué hace?** Crea un vector 2D para posiciones y velocidades.

**En tu código:**
```python
self.pos = pygame.Vector2(x, y)  # Posición
self.vel = pygame.Vector2(0, 0)  # Velocidad
self.acc = pygame.Vector2(0, 0)  # Aceleración
```

**Operaciones útiles:**
```python
vel += acc          # Sumar vectores
vel *= 0.5          # Multiplicar por escalar
next_pos = pos + vel  # Nueva posición
```

---

## 🎯 **PATRONES COMUNES EN TU JUEGO**

### 1. **Bucle Principal del Juego**
```python
def run(self):
    while self.running:
        self.clock.tick(FPS)      # Control de velocidad
        self.events()             # Manejar entrada
        self.update()             # Actualizar lógica
        self.draw()               # Dibujar en pantalla
```

### 2. **Manejo de Eventos**
```python
def events(self):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            self.running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Hacer algo cuando se presiona espacio
```

### 3. **Movimiento con Física**
```python
def update(self):
    # Aplicar gravedad
    self.acc = pygame.Vector2(0, GRAVITY)
    
    # Entrada del usuario
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        self.acc.x = -PLAYER_ACC
    
    # Actualizar velocidad y posición
    self.vel += self.acc
    self.pos += self.vel
```

### 4. **Detección de Colisiones**
```python
def update(self):
    # Mover sprite
    self.rect.x += self.vel.x
    
    # Verificar colisiones
    hits = pygame.sprite.spritecollide(self, platforms, False)
    for hit in hits:
        if self.vel.x > 0:  # Moviéndose hacia la derecha
            self.rect.right = hit.rect.left
        elif self.vel.x < 0:  # Moviéndose hacia la izquierda
            self.rect.left = hit.rect.right
        self.vel.x = 0  # Parar movimiento
```

---

## 🚀 **CONSEJOS PARA APRENDER**

### 1. **Empieza Simple**
- Crea una ventana vacía
- Dibuja un rectángulo
- Haz que se mueva con las teclas

### 2. **Experimenta**
- Cambia colores, tamaños, velocidades
- Prueba diferentes valores para entender qué hacen

### 3. **Lee la Documentación**
- `pygame.org/docs/` tiene ejemplos excelentes
- Cada función tiene ejemplos de uso

### 4. **Orden Importante**
```python
pygame.init()                    # 1. Inicializar
screen = pygame.display.set_mode()  # 2. Crear pantalla
clock = pygame.time.Clock()      # 3. Crear reloj

while running:                   # 4. Bucle principal
    clock.tick(FPS)             # 5. Control velocidad
    # manejar eventos            # 6. Eventos
    # actualizar juego           # 7. Lógica
    # dibujar                   # 8. Dibujar
    pygame.display.flip()       # 9. Mostrar pantalla
```

---

## 📝 **EJERCICIOS PRÁCTICOS**

### Ejercicio 1: Ventana Básica
```python
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mi Primer Juego")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((0, 0, 255))  # Pantalla azul
    pygame.display.flip()

pygame.quit()
```

### Ejercicio 2: Rectángulo que se Mueve
```python
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Crear rectángulo
rect = pygame.Rect(100, 100, 50, 50)
vel_x = 2

running = True
while running:
    clock.tick(60)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Mover rectángulo
    rect.x += vel_x
    if rect.right > 800 or rect.left < 0:
        vel_x = -vel_x  # Cambiar dirección
    
    # Dibujar
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), rect)
    pygame.display.flip()

pygame.quit()
```

---

¡Con esta guía tienes todo lo que necesitas para entender y mejorar tu juego! Recuerda: la práctica hace al maestro. 🎮✨

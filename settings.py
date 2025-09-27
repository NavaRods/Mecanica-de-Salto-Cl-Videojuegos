# settings.py

# Configuración de la pantalla
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60
TITLE = "Juego de Plataformas Modular"

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PLAYER_COLOR = (50, 150, 255)
PLATFORM_COLOR = (50, 200, 50)
TRAMPOLINE_COLOR = (255, 150, 50)
PROPULSOR_COLOR = (100, 50, 255)  # Azul eléctrico
MATERIAL_COLOR = (255, 255, 0)

# Físicas del Jugador
PLAYER_ACC = 0.8
PLAYER_FRICTION = -0.12
GRAVITY = 0.7
JUMP_STRENGTH = -16
MAX_FALL_SPEED = 10 # Límite de aceleración en caída

# Propiedades de los Bloques
BLOCK_WIDTH = 80
BLOCK_HEIGHT = 20
PLATFORM_LIFESPAN_MS = 3000 # 3 segundos

# Crafteo y Materiales
SOLID_BLOCK_COST = 3
TRAMPOLINE_COST = 4
PROPULSOR_COST = 5
TRAMPOLINE_MULTIPLIER = 1.2 # Salto 1.2 veces más fuerte
PROPULSOR_STRENGTH = 12 # Fuerza del impulso horizontal
MATERIAL_RESPAWN_TIME_MS = 5000 # 5 segundos

# Sistema de Inventario
INVENTORY_KEY = 101  # pygame.K_e (tecla E)
MENU_BG_COLOR = (50, 50, 50)
MENU_TEXT_COLOR = (255, 255, 255)
MENU_SELECTED_COLOR = (100, 150, 255)
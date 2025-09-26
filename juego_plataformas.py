import pygame
import sys
from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum, auto

# --- Inicialización de Pygame ---
pygame.init()

# --- Enumeración para los Tipos de Bloque ---
class BlockType(Enum):
    SOLID = auto()
    TRAMPOLINE = auto()

# --- Constantes del Juego ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PLAYER_COLOR = (50, 150, 255)
PLATFORM_COLOR = (50, 200, 50)
TEMP_PLATFORM_COLOR = (150, 250, 150)
TRAMPOLINE_COLOR = (255, 150, 50)
UI_BG_COLOR = (30, 30, 30)
UI_BORDER_COLOR = (200, 200, 200)
HEALTH_BAR_BG = (100, 0, 0)
HEALTH_BAR_FG = (0, 200, 0)
MATERIAL_COLOR = (255, 255, 0) # <-- AÑADIDO: Color para los materiales

# Físicas del Jugador
GRAVITY = 0.6
PLAYER_SPEED = 5
JUMP_STRENGTH = -14
TRAMPOLINE_BOUNCE_STRENGTH = JUMP_STRENGTH * 1.2

# Propiedades de los Bloques
BLOCK_WIDTH = 80
BLOCK_HEIGHT = 20
PLATFORM_LIFESPAN_MS = 2500

# Daño por Caída
FALL_DAMAGE_THRESHOLD_MS = 650
FALL_DAMAGE_AMOUNT = 10

# <-- AÑADIDO: Constantes de Crafteo y Materiales -->
SOLID_BLOCK_COST = 3
TRAMPOLINE_COST = 4
MATERIAL_RESPAWN_TIME_MS = 5000 # 5 segundos

# --- Clases de Datos (Dataclasses) ---

@dataclass
class Player:
    rect: pygame.Rect
    velocity: pygame.Vector2 = field(default_factory=lambda: pygame.Vector2(0, 0))
    is_grounded: bool = False
    can_place_block: bool = True
    is_jumping: bool = False
    selected_block_type: BlockType = BlockType.SOLID
    health: int = 100
    fall_start_time: Optional[int] = None
    materials: int = 0 # <-- AÑADIDO: Inventario de materiales

@dataclass
class Platform:
    rect: pygame.Rect
    block_type: BlockType = BlockType.SOLID
    is_temporary: bool = False
    creation_time: int = 0

# <-- AÑADIDO: Dataclass para los materiales recolectables -->
@dataclass
class Collectible:
    rect: pygame.Rect
    is_visible: bool = True
    collected_at: int = 0

# --- Clase Principal del Juego ---

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Sistema de Crafteo y Recursos")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 18)
        self.running = True

        player_rect = pygame.Rect(
            SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT - 100, 40, 60
        )
        self.player = Player(rect=player_rect)

        self.platforms: List[Platform] = [
            Platform(rect=pygame.Rect(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40)),
            Platform(rect=pygame.Rect(100, 450, 150, BLOCK_HEIGHT)),
            Platform(rect=pygame.Rect(500, 350, 150, BLOCK_HEIGHT)),
        ]
        
        # <-- AÑADIDO: Lista de materiales recolectables -->
        self.collectibles: List[Collectible] = [
            Collectible(rect=pygame.Rect(200, 420, 15, 15)),
            Collectible(rect=pygame.Rect(550, 320, 15, 15)),
            Collectible(rect=pygame.Rect(350, 250, 15, 15)),
            Collectible(rect=pygame.Rect(650, 500, 15, 15)),
        ]

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and self.player.is_grounded:
                    self.player.velocity.y = JUMP_STRENGTH
                    self.player.is_grounded = False
                    self.player.can_place_block = True
                    self.player.is_jumping = True
                
                # <-- MODIFICADO: Ahora la tecla de colocar bloque llama a una función de intento -->
                if event.key == pygame.K_DOWN and not self.player.is_grounded and self.player.can_place_block:
                    self.try_place_block()
                
                if event.key == pygame.K_1:
                    self.player.selected_block_type = BlockType.SOLID
                if event.key == pygame.K_2:
                    self.player.selected_block_type = BlockType.TRAMPOLINE
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE and self.player.is_jumping:
                    self.player.is_jumping = False
                    if self.player.velocity.y < 0:
                        self.player.velocity.y *= 0.5
    
    # <-- AÑADIDO: Nueva función para verificar costos antes de colocar -->
    def try_place_block(self):
        """Verifica si el jugador tiene suficientes materiales y los gasta."""
        cost = 0
        if self.player.selected_block_type == BlockType.SOLID:
            cost = SOLID_BLOCK_COST
        elif self.player.selected_block_type == BlockType.TRAMPOLINE:
            cost = TRAMPOLINE_COST
        
        # Si tiene suficientes materiales, los gasta y coloca el bloque
        if self.player.materials >= cost:
            self.player.materials -= cost
            self.place_block()
            self.player.can_place_block = False # Evita colocar múltiples bloques en un salto
            print(f"Bloque colocado. Costo: {cost}. Materiales restantes: {self.player.materials}")
        else:
            print(f"Materiales insuficientes. Necesitas {cost}, tienes {self.player.materials}")

    def place_block(self):
        """Crea la plataforma en el mundo (esta función ya no gasta recursos)."""
        block_x = self.player.rect.centerx - (BLOCK_WIDTH // 2)
        block_y = self.player.rect.bottom + 10
        new_platform_rect = pygame.Rect(block_x, block_y, BLOCK_WIDTH, BLOCK_HEIGHT)
        self.platforms.append(
            Platform(
                rect=new_platform_rect,
                block_type=self.player.selected_block_type,
                is_temporary=True,
                creation_time=pygame.time.get_ticks()
            )
        )

    def update(self):
        # Actualización de movimiento del jugador... (sin cambios)
        keys = pygame.key.get_pressed()
        self.player.velocity.x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: self.player.velocity.x = -PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: self.player.velocity.x = PLAYER_SPEED
        self.player.velocity.y += GRAVITY

        if self.player.velocity.y > 0 and not self.player.is_grounded and self.player.fall_start_time is None:
            self.player.fall_start_time = pygame.time.get_ticks()

        self.player.rect.x += self.player.velocity.x
        self.player.rect.y += self.player.velocity.y
        self.player.is_grounded = False

        # Actualización de colisiones con plataformas... (sin cambios)
        for plat in self.platforms:
            if self.player.rect.colliderect(plat.rect):
                if self.player.velocity.y > 0 and self.player.rect.bottom < plat.rect.centery + 10:
                    if plat.block_type == BlockType.TRAMPOLINE:
                        self.player.velocity.y = TRAMPOLINE_BOUNCE_STRENGTH
                        self.player.is_grounded = False
                        self.player.is_jumping = True
                        self.player.can_place_block = True
                        self.player.fall_start_time = None
                    else:
                        self.player.rect.bottom = plat.rect.top
                        self.player.velocity.y = 0
                        self.player.is_grounded = True
                        self.player.is_jumping = False
                        if self.player.fall_start_time is not None:
                            fall_duration = pygame.time.get_ticks() - self.player.fall_start_time
                            if fall_duration > FALL_DAMAGE_THRESHOLD_MS:
                                self.player.health -= FALL_DAMAGE_AMOUNT
                                self.player.health = max(0, self.player.health)
                            self.player.fall_start_time = None
        
        # <-- AÑADIDO: Lógica de recolección y reaparición de materiales -->
        current_time = pygame.time.get_ticks()
        for item in self.collectibles:
            # Reaparición
            if not item.is_visible and current_time - item.collected_at > MATERIAL_RESPAWN_TIME_MS:
                item.is_visible = True

            # Recolección
            if item.is_visible and self.player.rect.colliderect(item.rect):
                item.is_visible = False
                item.collected_at = current_time
                self.player.materials += 1
                print(f"Material recolectado. Total: {self.player.materials}")
        
        # Limpieza de plataformas temporales... (sin cambios)
        self.platforms = [
            p for p in self.platforms 
            if not p.is_temporary or (current_time - p.creation_time < PLATFORM_LIFESPAN_MS)
        ]

    def draw(self):
        self.screen.fill(BLACK)
        pygame.draw.rect(self.screen, PLAYER_COLOR, self.player.rect)
        for plat in self.platforms:
            color = PLATFORM_COLOR
            if plat.is_temporary: color = TEMP_PLATFORM_COLOR
            if plat.block_type == BlockType.TRAMPOLINE: color = TRAMPOLINE_COLOR
            pygame.draw.rect(self.screen, color, plat.rect)
        
        # <-- AÑADIDO: Dibujar los materiales recolectables -->
        for item in self.collectibles:
            if item.is_visible:
                pygame.draw.circle(self.screen, MATERIAL_COLOR, item.rect.center, item.rect.width // 2)

        self.draw_ui()
        pygame.display.flip()

    def draw_ui(self):
        ui_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 50)
        pygame.draw.rect(self.screen, UI_BG_COLOR, ui_rect)
        
        # <-- MODIFICADO: UI de selección de bloques ahora muestra el costo -->
        # Opción 1: Bloque Sólido
        slot1_rect = pygame.Rect(10, 5, 40, 40)
        pygame.draw.rect(self.screen, TEMP_PLATFORM_COLOR, slot1_rect.inflate(-4, -4))
        text1 = self.font.render(f"1", True, WHITE)
        cost1 = self.font.render(f"x{SOLID_BLOCK_COST}", True, WHITE)
        self.screen.blit(text1, (slot1_rect.left, slot1_rect.bottom - 15))
        self.screen.blit(cost1, (slot1_rect.right - 20, slot1_rect.bottom - 15))

        # Opción 2: Trampolín
        slot2_rect = pygame.Rect(60, 5, 40, 40)
        pygame.draw.rect(self.screen, TRAMPOLINE_COLOR, slot2_rect.inflate(-4, -4))
        text2 = self.font.render(f"2", True, WHITE)
        cost2 = self.font.render(f"x{TRAMPOLINE_COST}", True, WHITE)
        self.screen.blit(text2, (slot2_rect.left, slot2_rect.bottom - 15))
        self.screen.blit(cost2, (slot2_rect.right - 20, slot2_rect.bottom - 15))

        # Borde de selección
        if self.player.selected_block_type == BlockType.SOLID:
            pygame.draw.rect(self.screen, UI_BORDER_COLOR, slot1_rect, 2)
        else:
            pygame.draw.rect(self.screen, UI_BORDER_COLOR, slot2_rect, 2)

        # <-- AÑADIDO: UI para mostrar la cantidad de materiales -->
        material_icon_pos = (120, 25)
        pygame.draw.circle(self.screen, MATERIAL_COLOR, material_icon_pos, 10)
        material_text = self.font.render(f"x {self.player.materials}", True, WHITE)
        self.screen.blit(material_text, (material_icon_pos[0] + 15, material_icon_pos[1] - 8))
        
        # Barra de vida... (sin cambios)
        health_bar_width = 200
        health_bar_height = 20
        health_bar_x = SCREEN_WIDTH - health_bar_width - 10
        health_bar_y = 15
        current_health_width = (self.player.health / 100) * health_bar_width
        pygame.draw.rect(self.screen, HEALTH_BAR_BG, (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
        pygame.draw.rect(self.screen, HEALTH_BAR_FG, (health_bar_x, health_bar_y, current_health_width, health_bar_height))
        pygame.draw.rect(self.screen, WHITE, (health_bar_x, health_bar_y, health_bar_width, health_bar_height), 2)


if __name__ == "__main__":
    game = Game()
    game.run()
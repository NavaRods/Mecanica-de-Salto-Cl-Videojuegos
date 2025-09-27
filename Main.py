# main.py

import pygame
import sys
from settings import *
from player import Player
from platform_base import Platform
from collectible import Collectible

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)
        self.selected_block = "solid"
        self.crafting_menu_open = False
        self.menu_selection = 0  # 0 = sólido, 1 = trampolín, 2 = propulsor

    def new_game(self):
        # Grupos de sprites
        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()
        self.collectibles = pygame.sprite.Group()

        # Crear jugador y plataformas iniciales
        self.player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.all_sprites.add(self.player)

        # Suelo
        p_suelo = Platform(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40)
        self.all_sprites.add(p_suelo)
        self.platforms.add(p_suelo)
        
        # Plataforma alta (necesita un trampolín o construir)
        p_alta = Platform(SCREEN_WIDTH - 200, SCREEN_HEIGHT - 250, 150, BLOCK_HEIGHT)
        self.all_sprites.add(p_alta)
        self.platforms.add(p_alta)

        # Plataformas para un gran abismo (necesita salto con bloque en medio del aire)
        p_abismo1 = Platform(250, SCREEN_HEIGHT - 350, 100, BLOCK_HEIGHT)
        p_abismo2 = Platform(550, SCREEN_HEIGHT - 350, 100, BLOCK_HEIGHT)
        self.all_sprites.add(p_abismo1, p_abismo2)
        self.platforms.add(p_abismo1, p_abismo2)

        # Pequeña plataforma flotante
        p_flotante = Platform(50, SCREEN_HEIGHT - 450, 80, BLOCK_HEIGHT)
        self.all_sprites.add(p_flotante)
        self.platforms.add(p_flotante)

        # --- NUEVA DISTRIBUCIÓN DE MATERIALES ---
        # Material en la plataforma alta
        c1 = Collectible(SCREEN_WIDTH - 150, SCREEN_HEIGHT - 280)
        
        # Materiales en el suelo
        c2 = Collectible(300, SCREEN_HEIGHT - 70)
        c3 = Collectible(700, SCREEN_HEIGHT - 70)

        # Material en la plataforma del abismo
        c4 = Collectible(600, SCREEN_HEIGHT - 380)
        
        self.collectibles.add(c1, c2, c3, c4)
        self.all_sprites.add(c1, c2, c3, c4) # Los añadimos a all_sprites solo para que se creen, pero no los usaremos para dibujar

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.events()
            self.update()
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            
            # Eventos de salto
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    self.player.jump()
                    self.player.can_place_block = True
                # Colocar bloque
                if event.key == pygame.K_SPACE:
                    self.place_block()
                # Abrir/cerrar menú de creación
                if event.key == INVENTORY_KEY:
                    self.crafting_menu_open = not self.crafting_menu_open
                    if self.crafting_menu_open:
                        print("Menú de creación abierto")
                    else:
                        print("Menú de creación cerrado")
                # Navegación en el menú de creación
                if self.crafting_menu_open:
                    if event.key == pygame.K_UP:
                        self.menu_selection = (self.menu_selection - 1) % 3
                    elif event.key == pygame.K_DOWN:
                        self.menu_selection = (self.menu_selection + 1) % 3
                    elif event.key == pygame.K_RETURN:  # Enter para crear
                        if self.menu_selection == 0:
                            block_type = "solid"
                        elif self.menu_selection == 1:
                            block_type = "trampoline"
                        else:
                            block_type = "propulsor"
                        self.player.craft_block(block_type)
                # Cambiar tipo de bloque seleccionado (solo si el menú está cerrado)
                if not self.crafting_menu_open:
                    if event.key == pygame.K_1:
                        self.selected_block = "solid"
                        print("Bloque Sólido seleccionado")
                    if event.key == pygame.K_2:
                        self.selected_block = "trampoline"
                        print("Trampolín seleccionado")
                    if event.key == pygame.K_3:
                        self.selected_block = "propulsor"
                        print("Propulsor seleccionado")

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    self.player.cut_jump()

    def update(self):
        self.player.update(self.platforms)
        self.collectibles.update()
        
        # Eliminar bloques temporales que han expirado
        current_time = pygame.time.get_ticks()
        blocks_to_remove = []
        
        for platform in self.platforms:
            if hasattr(platform, 'is_temporary') and platform.is_temporary:
                if current_time - platform.created_at > PLATFORM_LIFESPAN_MS:
                    blocks_to_remove.append(platform)
        
        # Remover bloques expirados
        for block in blocks_to_remove:
            self.platforms.remove(block)
            self.all_sprites.remove(block)
            print(f"Bloque {block.block_type} eliminado por tiempo")

        # Colisión con materiales
        hits = pygame.sprite.spritecollide(self.player, self.collectibles, False)
        for hit in hits:
            if hit.is_visible:
                hit.is_visible = False
                hit.collected_at = pygame.time.get_ticks()
                self.player.collect_material()
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Dibuja los sprites de forma controlada
        current_time = pygame.time.get_ticks()
        for platform in self.platforms:
            # Dibujar plataforma normal
            self.screen.blit(platform.image, platform.rect)
            
            # Efecto visual para bloques temporales que están a punto de desaparecer
            if hasattr(platform, 'is_temporary') and platform.is_temporary:
                time_left = PLATFORM_LIFESPAN_MS - (current_time - platform.created_at)
                if time_left < 1000:  # Último segundo
                    # Parpadeo rojo cuando está a punto de desaparecer
                    if (current_time // 200) % 2:  # Parpadea cada 200ms
                        pygame.draw.rect(self.screen, (255, 0, 0), platform.rect, 3)
        
        self.player.image.fill(PLAYER_COLOR) # Asegura que el jugador tenga color si lo cambiamos después
        self.screen.blit(self.player.image, self.player.rect)

        # Dibuja los coleccionables solo si son visibles
        for item in self.collectibles:
            if item.is_visible:
                self.screen.blit(item.image, item.rect)

        # UI para mostrar materiales
        material_text = self.font.render(f"Materiales: {self.player.materials}", True, WHITE)
        self.screen.blit(material_text, (10, 10))
        
        # UI para mostrar inventario - Barra visual
        self.draw_inventory_bar()
        
        # UI para mostrar bloque seleccionado
        selected_text = self.font.render(f"Seleccionado: {self.selected_block.capitalize()}", True, WHITE)
        self.screen.blit(selected_text, (10, 120))
        
        # Dibujar menú de creación si está abierto
        if self.crafting_menu_open:
            self.draw_crafting_menu()

        pygame.display.flip()
    
    def draw_inventory_bar(self):
        """Dibuja una barra de inventario visual con iconos y cantidades"""
        # Posición y tamaño de la barra
        bar_x = 10
        bar_y = 40
        bar_width = 280
        bar_height = 80
        
        # Fondo de la barra
        pygame.draw.rect(self.screen, (40, 40, 40), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Título de la barra
        title_text = self.small_font.render("Inventario", True, WHITE)
        self.screen.blit(title_text, (bar_x + 5, bar_y + 5))
        
        # Espaciado entre elementos
        item_width = 80
        item_height = 45
        start_x = bar_x + 10
        start_y = bar_y + 25
        
        # Datos de cada tipo de bloque
        block_types = [
            ("solid", "Sólido", PLATFORM_COLOR, self.player.inventory['solid_blocks']),
            ("trampoline", "Tramp", TRAMPOLINE_COLOR, self.player.inventory['trampoline_blocks']),
            ("propulsor", "Prop", PROPULSOR_COLOR, self.player.inventory['propulsor_blocks'])
        ]
        
        for i, (block_type, name, color, count) in enumerate(block_types):
            item_x = start_x + i * (item_width + 5)
            item_y = start_y
            
            # Fondo del elemento
            element_rect = (item_x, item_y, item_width, item_height)
            pygame.draw.rect(self.screen, (60, 60, 60), element_rect)
            pygame.draw.rect(self.screen, WHITE, element_rect, 1)
            
            # Icono del bloque (rectángulo pequeño con el color del bloque)
            icon_size = 15
            icon_x = item_x + 5
            icon_y = item_y + 5
            pygame.draw.rect(self.screen, color, (icon_x, icon_y, icon_size, icon_size))
            
            # Nombre del bloque
            name_text = self.small_font.render(name, True, WHITE)
            self.screen.blit(name_text, (icon_x + icon_size + 5, icon_y))
            
            # Cantidad
            count_text = self.small_font.render(f"x{count}", True, WHITE)
            self.screen.blit(count_text, (icon_x + icon_size + 5, icon_y + 15))
    
    def draw_crafting_menu(self):
        """Dibuja el menú de creación de bloques"""
        # Fondo del menú
        menu_width = 350
        menu_height = 300
        menu_x = SCREEN_WIDTH // 2 - menu_width // 2
        menu_y = SCREEN_HEIGHT // 2 - menu_height // 2
        
        # Dibujar fondo más opaco para evitar superposición visual
        menu_surface = pygame.Surface((menu_width, menu_height))
        menu_surface.fill(MENU_BG_COLOR)
        menu_surface.set_alpha(240)  # Más opaco
        self.screen.blit(menu_surface, (menu_x, menu_y))
        
        # Dibujar borde del menú
        pygame.draw.rect(self.screen, MENU_TEXT_COLOR, 
                        (menu_x, menu_y, menu_width, menu_height), 2)
        
        # Título del menú
        title_text = self.font.render("Crear Bloques", True, MENU_TEXT_COLOR)
        title_rect = title_text.get_rect(center=(menu_x + menu_width // 2, menu_y + 30))
        self.screen.blit(title_text, title_rect)
        
        # Opciones del menú
        options = [
            f"Bloque Sólido (Costo: {SOLID_BLOCK_COST})",
            f"Trampolín (Costo: {TRAMPOLINE_COST})",
            f"Propulsor (Costo: {PROPULSOR_COST})"
        ]
        
        for i, option in enumerate(options):
            y_pos = menu_y + 70 + i * 45  # Más espacio entre opciones
            
            # Color de la opción seleccionada
            color = MENU_SELECTED_COLOR if i == self.menu_selection else MENU_TEXT_COLOR
            
            # Dibujar fondo de la opción seleccionada
            if i == self.menu_selection:
                pygame.draw.rect(self.screen, (100, 100, 100), 
                               (menu_x + 15, y_pos - 8, menu_width - 30, 35))
            
            option_text = self.small_font.render(option, True, color)
            option_rect = option_text.get_rect(x=menu_x + 25, y=y_pos)
            self.screen.blit(option_text, option_rect)
        
        # Instrucciones
        instructions = [
            "↑↓ Navegar",
            "Enter Crear",
            "E Cerrar"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = self.small_font.render(instruction, True, MENU_TEXT_COLOR)
            self.screen.blit(inst_text, (menu_x + 25, menu_y + menu_height - 80 + i * 20))
        
    def place_block(self):
        # Primero, comprueba si el jugador puede colocar un bloque
        if not self.player.can_place_block:
            print("Ya has colocado un bloque en este salto.")
            return

        # Verificar si tiene bloques en el inventario
        if self.player.use_block(self.selected_block):
            x = self.player.rect.centerx - (BLOCK_WIDTH // 2)
            y = self.player.rect.bottom + 5
            
            p = Platform(x, y, BLOCK_WIDTH, BLOCK_HEIGHT, self.selected_block, is_temporary=True)
            self.all_sprites.add(p)
            self.platforms.add(p)
            
            # Gasta la habilidad de colocar bloque
            self.player.can_place_block = False
            print(f"Bloque {self.selected_block} colocado!")
        else:
            print(f"No tienes bloques {self.selected_block} en el inventario.")

# --- Ejecutar el juego ---
if __name__ == "__main__":
    g = Game()
    g.new_game()
    g.run()
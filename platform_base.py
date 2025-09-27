# platform.py

import pygame
from settings import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, block_type="solid", is_temporary=False):
        super().__init__()
        self.block_type = block_type
        self.is_temporary = is_temporary
        
        # Tiempo de creación para bloques temporales
        if self.is_temporary:
            self.created_at = pygame.time.get_ticks()
        
        # ... (el resto del código de la plataforma sin cambios)
        if self.block_type == "solid":
            self.image = pygame.Surface((width, height))
            self.image.fill(PLATFORM_COLOR)
        elif self.block_type == "trampoline":
            self.image = pygame.Surface((width, height))
            self.image.fill(TRAMPOLINE_COLOR)
        elif self.block_type == "propulsor":
            self.image = pygame.Surface((width, height))
            self.image.fill(PROPULSOR_COLOR)
            
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
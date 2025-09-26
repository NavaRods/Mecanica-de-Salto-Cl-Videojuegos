# platform.py

import pygame
from settings import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, block_type="solid"):
        super().__init__()
        self.block_type = block_type
        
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
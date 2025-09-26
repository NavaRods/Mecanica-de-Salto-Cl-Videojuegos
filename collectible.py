# collectible.py

import pygame
from settings import *

class Collectible(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(MATERIAL_COLOR)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.pos = pygame.Vector2(x, y)
        self.is_visible = True
        self.collected_at = 0

    def update(self):
        # Lógica de reaparición
        if not self.is_visible:
            current_time = pygame.time.get_ticks()
            if current_time - self.collected_at > MATERIAL_RESPAWN_TIME_MS:
                self.is_visible = True
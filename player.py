# player.py

import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 60))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(0, 0)
        self.acc = pygame.Vector2(0, 0)

        self.is_grounded = False
        self.materials = 5 # Empezamos con algunos materiales
        self.can_place_block = True
        
        # Sistema de inventario
        self.inventory = {
            "solid_blocks": 0,
            "trampoline_blocks": 0,
            "propulsor_blocks": 0
        }

    def jump(self):
        # Solo puede saltar si está en el suelo
        if self.is_grounded:
            self.vel.y = JUMP_STRENGTH

    def cut_jump(self):
        # Corta el impulso del salto si se suelta la tecla
        if self.vel.y < 0:
            self.vel.y *= 0.5

    def update(self, platforms):
        # 1) Entrada y física básica
        self.acc = pygame.Vector2(0, GRAVITY)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.acc.x = -PLAYER_ACC
        if keys[pygame.K_d]:
            self.acc.x = PLAYER_ACC

        self.acc.x += self.vel.x * PLAYER_FRICTION
        self.vel += self.acc

        if self.vel.y > MAX_FALL_SPEED:
            self.vel.y = MAX_FALL_SPEED

        # 2) Movimiento y colisiones por eje (X luego Y) con subpíxel en self.pos
        next_pos = pygame.Vector2(self.pos)

        # --- Eje X ---
        next_pos.x += self.vel.x
        self.rect.midbottom = (round(next_pos.x), round(self.pos.y))
        hits_x = pygame.sprite.spritecollide(self, platforms, False)
        for plat in hits_x:
            if self.vel.x > 0:
                self.rect.right = plat.rect.left
            elif self.vel.x < 0:
                self.rect.left = plat.rect.right
            self.vel.x = 0
        next_pos.x = self.rect.midbottom[0]

        # --- Eje Y ---
        self.is_grounded = False
        next_pos.y += self.vel.y
        self.rect.midbottom = (round(next_pos.x), round(next_pos.y))
        hits_y = pygame.sprite.spritecollide(self, platforms, False)
        for plat in hits_y:
            if self.vel.y > 0:  # cayendo
                self.rect.bottom = plat.rect.top
                self.vel.y = 0
                self.is_grounded = True

                block_type = getattr(plat, "block_type", "solid")
                if block_type == "trampoline":
                    self.vel.y = JUMP_STRENGTH * TRAMPOLINE_MULTIPLIER
                    self.is_grounded = False
                    self.can_place_block = True
                elif block_type == "propulsor":
                    if self.vel.x > 0:
                        self.vel.x = PROPULSOR_STRENGTH
                    elif self.vel.x < 0:
                        self.vel.x = -PROPULSOR_STRENGTH
                    else:
                        self.vel.x = PROPULSOR_STRENGTH
                    self.vel.y = JUMP_STRENGTH * 0.9
                    self.is_grounded = False
                    self.can_place_block = True
            elif self.vel.y < 0:  # golpeando desde abajo
                self.rect.top = plat.rect.bottom
                self.vel.y = 0

        # 3) Consolidar posición subpíxel desde rect
        self.pos.x = self.rect.midbottom[0]
        self.pos.y = self.rect.midbottom[1]

    def collect_material(self, amount=1):
        self.materials += amount
        print(f"Materiales: {self.materials}")
    
    def craft_block(self, block_type):
        """Crea un bloque del tipo especificado si tiene materiales suficientes"""
        if block_type == "solid":
            if self.materials >= SOLID_BLOCK_COST:
                self.materials -= SOLID_BLOCK_COST
                self.inventory["solid_blocks"] += 1
                print(f"Bloque sólido creado! Inventario: {self.inventory['solid_blocks']}")
                return True
        elif block_type == "trampoline":
            if self.materials >= TRAMPOLINE_COST:
                self.materials -= TRAMPOLINE_COST
                self.inventory["trampoline_blocks"] += 1
                print(f"Trampolín creado! Inventario: {self.inventory['trampoline_blocks']}")
                return True
        elif block_type == "propulsor":
            if self.materials >= PROPULSOR_COST:
                self.materials -= PROPULSOR_COST
                self.inventory["propulsor_blocks"] += 1
                print(f"Propulsor creado! Inventario: {self.inventory['propulsor_blocks']}")
                return True
        print("Materiales insuficientes para crear el bloque")
        return False
    
    def use_block(self, block_type):
        """Usa un bloque del inventario"""
        if block_type == "solid" and self.inventory["solid_blocks"] > 0:
            self.inventory["solid_blocks"] -= 1
            return True
        elif block_type == "trampoline" and self.inventory["trampoline_blocks"] > 0:
            self.inventory["trampoline_blocks"] -= 1
            return True
        elif block_type == "propulsor" and self.inventory["propulsor_blocks"] > 0:
            self.inventory["propulsor_blocks"] -= 1
            return True
        return False
import pygame

class Enemy:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.velocidad = 2
        self.direccion = 1

    def mover(self):
        self.rect.x += self.velocidad * self.direccion

        # Cambia de dirección
        if self.rect.x > 700 or self.rect.x < 100:
            self.direccion *= -1

    def dibujar(self, ventana):
        pygame.draw.rect(ventana, (200, 0, 0), self.rect)

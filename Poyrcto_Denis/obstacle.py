import pygame

class Obstacle:
    def __init__(self, x, y, ancho, alto):
        self.rect = pygame.Rect(x, y, ancho, alto)

    def dibujar(self, ventana):
        pygame.draw.rect(ventana, (120, 120, 120), self.rect)

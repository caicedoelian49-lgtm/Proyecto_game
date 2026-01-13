import pygame
import sys
from player import Player
from enemy import Enemy
from obstacle import Obstacle

pygame.init()

ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego con Enemigos y Obstáculos")

reloj = pygame.time.Clock()

# Jugador
jugador = Player(100, 500)

# Enemigos
enemigos = [
    Enemy(300, 500),
    Enemy(550, 500)
]

# Obstáculos
obstaculos = [
    Obstacle(200, 540, 100, 20),
    Obstacle(450, 500, 120, 20)
]

# Bucle principal
while True:
    reloj.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    jugador.movimiento()
    rect_jugador = jugador.obtener_rect()

    # Enemigos
    for enemigo in enemigos:
        enemigo.mover()

        # Colisión jugador - enemigo
        if rect_jugador.colliderect(enemigo.rect):
            print("¡Colisión con enemigo!")

    # Dibujar
    ventana.fill((255, 255, 255))

    for obstaculo in obstaculos:
        obstaculo.dibujar(ventana)

        # Colisión con obstáculo
        if rect_jugador.colliderect(obstaculo.rect):
            print("¡Colisión con obstáculo!")

    for enemigo in enemigos:
        enemigo.dibujar(ventana)

    jugador.dibujar(ventana)
    pygame.display.update()

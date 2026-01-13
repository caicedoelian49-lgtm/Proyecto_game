import pygame

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        # Tamaño normal
        self.ancho = 50
        self.alto = 50
        self.alto_agachado = 30

        # Movimiento
        self.velocidad = 6
        self.velocidad_salto = 15
        self.gravedad = 1

        # Estados
        self.saltando = False
        self.agachado = False
        self.atacando = False

        self.velocidad_y = 0

        # Suelo
        self.suelo = 500

    def obtener_rect(self):
        altura = self.alto_agachado if self.agachado else self.alto
        return pygame.Rect(self.x, self.y, self.ancho, altura)
    
    def movimiento(self):
        teclas = pygame.key.get_pressed()

        # Correr izquierda / derecha (no corre si está agachado)
        if not self.agachado:
            if teclas[pygame.K_RIGHT]:
                self.x += self.velocidad
            if teclas[pygame.K_LEFT]:
                self.x -= self.velocidad

        # Agacharse (flecha abajo)
        if teclas[pygame.K_DOWN] and not self.saltando:
            if not self.agachado:
                self.y += (self.alto - self.alto_agachado)
            self.agachado = True
        else:
            if self.agachado:
                self.y -= (self.alto - self.alto_agachado)
            self.agachado = False

        # Salto (Z) – no puede saltar agachado
        if teclas[pygame.K_z] and not self.saltando and not self.agachado:
            self.saltando = True
            self.velocidad_y = -self.velocidad_salto

        # Ataque (X)
        self.atacando = teclas[pygame.K_x]

        # Física del salto
        if self.saltando:
            self.y += self.velocidad_y
            self.velocidad_y += self.gravedad

            if self.y >= self.suelo:
                self.y = self.suelo
                self.saltando = False
                self.velocidad_y = 0

    def dibujar(self, ventana):
        # Altura según estado
        altura = self.alto_agachado if self.agachado else self.alto

        # Color por estado
        if self.atacando:
            color = (255, 0, 0)
        elif self.agachado:
            color = (0, 0, 255)
        else:
            color = (0, 0, 0)
        
        
        pygame.draw.rect(
            ventana,
            color,
            (self.x, self.y, self.ancho, altura) 
            
           )

import pygame
import random
import sys

# Configuración básica - Valores del juego
ANCHO = 800
ALTO = 600
TITULO = "Space Shooter"
NUM_ENEMIGOS = 8
COLOR_ENEMIGO = (255, 0, 0)

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
AZUL = (0, 200, 255)
ROJO = (255, 0, 0)
AMARILLO = (255, 255, 0)
VELOCIDAD_BALA = 7

VEL_JUGADOR = 5
VEL_ENEMIGO = 2
VEL_BALA = 7

FPS = 60

# Juego
def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO)
    reloj = pygame.time.Clock()

    # Jugador
    jugador = pygame.Rect(ANCHO//2 - 25, ALTO - 60, 50, 40)
    balas = []
    enemigos = [pygame.Rect(random.randint(0, ANCHO-40), random.randint(-150, -40), 40, 30) for _ in range(NUM_ENEMIGOS)]
    puntuacion = 0
    pausado = False
    juego_terminado = False

    fuente = pygame.font.SysFont('arial', 32)

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pausado = not pausado
                if not pausado and not juego_terminado and evento.key == pygame.K_SPACE:
                    balas.append(pygame.Rect(jugador.centerx-2, jugador.top, 5, 15))

        teclas = pygame.key.get_pressed()
        if not pausado and not juego_terminado:
            if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
                jugador.x -= VEL_JUGADOR
            if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
                jugador.x += VEL_JUGADOR
            jugador.x = max(0, min(ANCHO-50, jugador.x))

            # Mover balas
            for bala in balas[:]:
                bala.y -= VEL_BALA
                if bala.bottom < 0:
                    balas.remove(bala)

            # Mover enemigos
            for enemigo in enemigos:
                enemigo.y += VEL_ENEMIGO
                if enemigo.top > ALTO:
                    enemigo.x = random.randint(0, ANCHO-40)
                    enemigo.y = random.randint(-100, -40)

            # Colisiones bala-enemigo
            for bala in balas[:]:
                for enemigo in enemigos:
                    if bala.colliderect(enemigo):
                        balas.remove(bala)
                        enemigo.x = random.randint(0, ANCHO-40)
                        enemigo.y = random.randint(-100, -40)
                        puntuacion += 10
                        break

            # Colisión jugador-enemigo
            for enemigo in enemigos:
                if jugador.colliderect(enemigo):
                    juego_terminado = True

        pantalla.fill(NEGRO)
        # Dibujar jugador
        pygame.draw.polygon(pantalla, AZUL, [(jugador.centerx, jugador.top), (jugador.left, jugador.bottom), (jugador.right, jugador.bottom)])
        
        # Dibujar balas
        for bala in balas:
            pygame.draw.rect(pantalla, AMARILLO, bala)
        
        # Dibujar enemigos
        for enemigo in enemigos:
            pygame.draw.rect(pantalla, ROJO, enemigo)
        
        # Puntuación
        texto = fuente.render(f"Puntos: {puntuacion}", True, BLANCO)
        pantalla.blit(texto, (10, 10))
        
        # Pausa
        if pausado:
            texto_pausa = fuente.render("PAUSA - ESC para continuar", True, BLANCO)
            pantalla.blit(texto_pausa, (ANCHO//2 - texto_pausa.get_width()//2, ALTO//2 - 40))
            
        # Fin de juego
        if juego_terminado:
            texto_fin = fuente.render("FIN DEL JUEGO", True, ROJO)
            pantalla.blit(texto_fin, (ANCHO//2 - texto_fin.get_width()//2, ALTO//2 - 40))
            texto_reiniciar = fuente.render("Cierra la ventana para salir", True, BLANCO)
            pantalla.blit(texto_reiniciar, (ANCHO//2 - texto_reiniciar.get_width()//2, ALTO//2 + 10))

        pygame.display.flip()
        reloj.tick(FPS)

if __name__ == "__main__":
    main()
    pygame.display.flip()

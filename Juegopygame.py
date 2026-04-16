import pygame, sys
from pygame.locals import *

def main():
    pygame.init()
    ANCHO = 800
    ALTO = 500
    screen = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Mi primer juego en python")
    clock = pygame.time.Clock()

    BLANCO = (255, 255, 255)
    MARRON = (59, 13, 13)

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill(BLANCO)

        font = pygame.font.SysFont("Arial", 30)
        mitexto = font.render("Prueba de primer juego", True, MARRON)

        text_rect = mitexto.get_rect()
        text_rect.center = (ANCHO // 2, ALTO // 2)

        screen.blit(mitexto, text_rect)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
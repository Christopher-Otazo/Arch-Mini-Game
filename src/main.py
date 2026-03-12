import pygame
import sys

# Constantes

WIDTH, HEIGHT = 800, 448 
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Proyecto Plataforma")
        self.clock = pygame.time.Clock()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            #Renderizado
            self.screen.fill((30, 30, 30))

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__=="__main__":
    game = Game()
    game.run()

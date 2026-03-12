import pygame
import sys

# Constantes

WIDTH, HEIGHT = 800, 448 
FPS = 60

LEVEL_MAP = [
    '                            ',
    '                            ',
    '                            ',
    '      XXXXX                 ',
    '                            ',
    '          XXXXX             ',
    '                            ',
    'XXXXXXXXXXXXXXXXXXXXXXXXXXXX',
]
TILE_SIZE = 64 #64x64 Pixeles por cuadro

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill('grey') #Color provicional para el suelo
        self.rect = self.image.get_rect(topleft = pos)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.tiles = pygame.sprite.Group()
        self.setup_level(LEVEL_MAP)

    def setup_level(self, layout):
        for row_index, row in enumerate(layout):
            for col_index, cell in enumerate(row):
                if cell == 'X'
                    x = col_index * TILE_SIZE
                    y = row_index * TILE_SIZE
                    tile = Tile((x, y), TILE_SIZE)
                    self.tiles.add(tile)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            #Renderizado
            self.screen.fill((30, 30, 30))

            self.tiles.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__=="__main__":
    game = Game()
    game.run()

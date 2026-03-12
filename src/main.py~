import pygame
import sys

# Constantes

WIDTH, HEIGHT = 800, 600
FPS = 60

LEVEL_MAP = [
    '                            ',
    '     P                      ',
    '                            ',
    '      XXXXX                 ',
    '                            ',
    '          XXXXX             ',
    '                            ',
    'XXXXXXXXXXXXXXXXXXXXXXXXXXXX',
]
TILE_SIZE = 32 

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
        self.image = pygame.Surface((size, size))
        self.image.fill('grey') #Color provicional para el suelo
        self.rect = self.image.get_rect(topleft = pos)

    def update(self, x_shift):
        self.rect.x += x_shift #Mueve el bloque horizontalmente

class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.Surface((32, 64)) #Rectangulo de 32x64 px
        self.image.fill('red') #Rojo de momento
        self.rect = self.image.get_rect(topleft = pos)
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = 5

    def get_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.direction.x = 1
        elif keys[pygame.K_LEFT]:
            self.direction.x = -1
        else:
            self.direction.x = 0

    def update(self):
        self.get_input()
        self.rect.x += self.direction.x * self.speed

class Game:
    def __init__(self):
        pygame.init()
        self.player = pygame.sprite.GroupSingle()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.tiles = pygame.sprite.Group()
        self.setup_level(LEVEL_MAP)
        self.world_shift = 0

    def setup_level(self, layout):
        for row_index, row in enumerate(layout):
            for col_index, cell in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if cell == 'X':
                    tile = Tile((x, y), TILE_SIZE)
                    self.tiles.add(tile)

                if cell == 'P':
                    player_sprite = Player((x, y))
                    self.player.add(player_sprite)
        pass
        
    def scroll_x(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.world_shift = -5
        elif keys[pygame.K_LEFT]:
            self.world_shift = 5
        else:
            self.world_shift = 0

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.player.update()
            self.player.draw(self.screen)

            #Renderizado
            self.screen.fill((30, 30, 30))

            #Scroll
            self.scroll_x()
            self.tiles.update(self.world_shift)

            self.tiles.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__=="__main__":
    game = Game()
    game.run()

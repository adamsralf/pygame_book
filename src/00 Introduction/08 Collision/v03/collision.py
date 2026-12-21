import pygame


class Player(pygame.sprite.Sprite):

    def __init__(self, pos):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((50, 200, 50))
        self.rect : pygame.Rect = self.image.get_rect(center=pos)

    def update(self, keys):
        speed = 4
        if keys[pygame.K_LEFT]:
            self.rect.x -= speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += speed
        if keys[pygame.K_UP]:
            self.rect.y -= speed
        if keys[pygame.K_DOWN]:
            self.rect.y += speed


class Block(pygame.sprite.Sprite):

    def __init__(self, pos, color=(200, 50, 50)):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(color)
        self.rect : pygame.Rect = self.image.get_rect(center=pos)

class Game:

    def __init__(self):
        pygame.init()
        self.window = pygame.Window(size=(640, 480), title = "Collision Example")
        self.screen = self.window.get_surface()
        self.clock = pygame.time.Clock()

        self.player = Player((320, 240))
        self.blocks = pygame.sprite.Group()
        for x in range(100, 541, 80):
            for y in (120, 200, 280):
                self.blocks.add(Block((x, y)))

        self.all_sprites = pygame.sprite.Group(self.player, *self.blocks.sprites())
        self.font = pygame.font.SysFont(None, 24)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

            keys = pygame.key.get_pressed()
            self.player.update(keys)

            pygame.sprite.spritecollide(self.player, self.blocks, True)   #§\label{srcCollision05a}§

            self.screen.fill((30, 30, 30))
            self.all_sprites.draw(self.screen)
            text = self.font.render(f"Blocks remaining: {len(self.blocks)}", True, (200, 200, 200))
            self.screen.blit(text, (10, 10))

            self.window.flip()
            self.clock.tick(60)



def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

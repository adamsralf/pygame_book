import pygame


class Game:

    WINDOW = pygame.Rect(0, 0, 600, 400)
    FPS = 60

    def __init__(self) -> None:
        pygame.init()
        self.window = pygame.Window(size=Game.WINDOW.size, title="Drag & Drop")
        self.screen = self.window.get_surface()
        self.clock = pygame.time.Clock()

        self.rect = pygame.Rect(240, 160, 120, 80)
        self.dragging = False
        self.drag_offset = (0, 0)
        self.running = True

    def run(self) -> None:
        while self.running:
            self.watch_for_events()
            if self.running:
                self.draw()
            self.clock.tick(Game.FPS)
        pygame.quit()

    def watch_for_events(self) -> None:
        for event in pygame.event.get():
            if event.type in (pygame.QUIT, pygame.WINDOWCLOSE):
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:  # Drag§\label{srcMouse0301}§
                if event.button == pygame.BUTTON_LEFT:
                    if self.rect.collidepoint(event.pos):
                        self.dragging = True            # Start dragging§\label{srcMouse0302}§
                        self.drag_offset = (event.pos[0] - self.rect.left,
                                            event.pos[1] - self.rect.top)
            elif event.type == pygame.MOUSEMOTION:
                if self.dragging:
                    self.move_to(event.pos)             # Move rectangle to mouse position§\label{srcMouse0303}§
            elif event.type == pygame.MOUSEBUTTONUP:    # Drop§\label{srcMouse0304}§
                if event.button == pygame.BUTTON_LEFT and self.dragging:
                    self.move_to(event.pos)
                    self.dragging = False
            elif event.type == pygame.WINDOWFOCUSLOST:
                self.dragging = False

    def move_to(self, position: tuple[int, int]) -> None:
        self.rect.topleft = (position[0] - self.drag_offset[0],
                             position[1] - self.drag_offset[1])

    def draw(self) -> None:
        self.screen.fill("navy")
        color = "orange" if self.dragging else "dodgerblue"
        pygame.draw.rect(self.screen, color, self.rect)
        self.window.flip()


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

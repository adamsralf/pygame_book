from random import choice, randint
from time import time
from typing import Any

import config as cfg
import pygame
from config import MyEvents


class Background(pygame.sprite.Sprite):

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        super().__init__(*groups)
        self.image = pygame.Surface(cfg.WINDOW.size).convert()
        self.rect = self.image.get_rect()
        self.image.fill("darkred")
        self.paint_net()

    def paint_net(self) -> None:
        net_rect = pygame.Rect(0, 0, 0, 0)
        net_rect.centerx = cfg.WINDOW.centerx
        net_rect.top = 50
        net_rect.size = (3, 30)
        while net_rect.bottom < cfg.WINDOW.bottom:
            pygame.draw.rect(self.image, "grey", net_rect, 0)
            net_rect.move_ip(0, 40)


class Pause(pygame.sprite.Sprite):

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        super().__init__(*groups)
        self.rect = pygame.Rect(cfg.WINDOW.topleft, cfg.WINDOW.size)
        self.image = pygame.Surface(self.rect.size).convert_alpha()
        self.image.fill([120, 120, 120, 200])       # Transparent Grey§\label{srcPong0801}§


class Help(pygame.sprite.Sprite):

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        super().__init__(*groups)
        self.rect = pygame.Rect(cfg.WINDOW.topleft, cfg.WINDOW.size)
        self.image = pygame.Surface(self.rect.size).convert_alpha()
        self.image.fill([20, 20, 20, 200])          # Transparent Grey§\label{srcPong0802}§
        font = pygame.font.Font(pygame.font.get_default_font(), 20)
        text_l = "h\np\nESC\n\nF2\n1\n2\n\nUP\nDOWN\nw\ns"
        text_r = "- toogle help modus\n- toogle pause modus\n- quit\n\n- toogle sound modus\n"
        text_r += "- toogle left paddle KI modus\n- toogle right paddle KI modus\n\n"
        text_r += "- right paddle move up\n- right paddle move down\n- left paddle move up\n- left paddle move down"
        lines = font.render(text_l, True, "white")
        self.image.blit(lines, (10, 10))
        lines = font.render(text_r, True, "white")
        self.image.blit(lines, (10 + 70, 10))


class Paddle(pygame.sprite.Sprite):

    BORDERDISTANCE = {"horizontal": 50, "vertical": 10}
    DIRECTION = {"up": -1, "down": 1, "halt": 0}

    def __init__(self, player: str, *groups: pygame.sprite.AbstractGroup) -> None:
        super().__init__(*groups)
        self.rect : pygame.FRect = pygame.FRect(0, 0, 15, cfg.WINDOW.height // 10)
        self.rect.centery = cfg.WINDOW.centery
        self.images = {
            "byhand": pygame.Surface(self.rect.size).convert(),
            "byki": pygame.Surface(self.rect.size).convert(),
        }
        self.images["byhand"].fill("yellow")
        self.images["byki"].fill("deepskyblue2")
        self.player = player
        if self.player == "left":
            self.rect.left = Paddle.BORDERDISTANCE["horizontal"]
        else:
            self.rect.right = cfg.WINDOW.right - Paddle.BORDERDISTANCE["horizontal"]
        self.speed = cfg.WINDOW.height // 2
        self.direction = Paddle.DIRECTION["halt"]
        self.select_image()

    def update(self, *args: Any, **kwargs: Any) -> None:
        if "action" in kwargs:
            if kwargs["action"] == "move":
                self.move()
            elif kwargs["action"] in Paddle.DIRECTION:
                self.direction = Paddle.DIRECTION[kwargs["action"]]
        self.select_image()
        return super().update(*args, **kwargs)

    def move(self) -> None:
        if self.direction != Paddle.DIRECTION["halt"]:
            self.rect.move_ip(0, self.speed * self.direction * cfg.DELTATIME)
            if self.direction == Paddle.DIRECTION["up"]:
                self.rect.top = max(self.rect.top, Paddle.BORDERDISTANCE["vertical"])
            elif self.direction == Paddle.DIRECTION["down"]:
                self.rect.bottom = min(self.rect.bottom, cfg.WINDOW.height - Paddle.BORDERDISTANCE["vertical"])

    def select_image(self) -> None:
        if self.player == "left":
            if cfg.AI["left"]:
                self.image = self.images["byki"]
            else:
                self.image = self.images["byhand"]
        else:
            if cfg.AI["right"]:
                self.image = self.images["byki"]
            else:
                self.image = self.images["byhand"]


class Ball(pygame.sprite.Sprite):

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        super().__init__(*groups)
        self.sounds: dict[str, pygame.mixer.Sound] = {}
        self.sounds["left"] = pygame.mixer.Sound(cfg.get_sound("playerl.mp3"))
        self.sounds["right"] = pygame.mixer.Sound(cfg.get_sound("playerr.mp3"))
        self.sounds["bounce"] = pygame.mixer.Sound(cfg.get_sound("bounce.mp3"))
        self.channel = pygame.mixer.find_channel()
        self.rect : pygame.FRect = pygame.FRect(0, 0, 20, 20)
        self.image = pygame.Surface(self.rect.size).convert()
        self.image.set_colorkey("black")
        pygame.draw.circle(self.image, "green", self.rect.center, self.rect.width // 2)
        self.speed = cfg.WINDOW.width // 3
        self.speedxy : pygame.Vector2 = pygame.Vector2()
        self.service()

    def update(self, *args: Any, **kwargs: Any) -> None:
        if "action" in kwargs:
            if kwargs["action"] == "move":
                self.move()
            elif kwargs["action"] == "hflip":
                self.horizontal_flip()
            elif kwargs["action"] == "vflip":
                self.vertical_flip()
            elif kwargs["action"] == "reset":
                self.service()
        return super().update(*args, **kwargs)

    def move(self) -> None:
        self.rect.move_ip(self.speedxy * cfg.DELTATIME)
        if self.rect.top <= 0:
            self.vertical_flip()
            self.rect.top = 0
        elif self.rect.bottom >= cfg.WINDOW.bottom:
            self.vertical_flip()
            self.rect.bottom = cfg.WINDOW.bottom
        elif self.rect.right < 0:
            MyEvents.MYEVENT.player = 2
            pygame.event.post(MyEvents.MYEVENT)
            self.service()
        elif self.rect.left > cfg.WINDOW.right:
            MyEvents.MYEVENT.player = 1
            pygame.event.post(MyEvents.MYEVENT)
            self.service()

    def service(self) -> None:
        self.rect.center = cfg.WINDOW.center
        self.speedxy = pygame.Vector2(choice([-1, 1]), choice([-1, 1])) * self.speed

    def horizontal_flip(self) -> None:
        if cfg.SOUNDFLAG:
            if self.speedxy.x < 0:
                self.channel.set_volume(0.9, 0.1)
                self.channel.play(self.sounds["left"])
            else:
                self.channel.set_volume(0.1, 0.9)
                self.channel.play(self.sounds["right"])
        self.speedxy.x *= -1
        self.respeed()

    def vertical_flip(self) -> None:
        if cfg.SOUNDFLAG:
            rel_pos = self.rect.centerx / cfg.WINDOW.width
            self.channel.set_volume(1.0 - rel_pos, rel_pos)
            self.channel.play(self.sounds["bounce"])
        self.speedxy.y *= -1

    def respeed(self) -> None:
        self.speedxy.x += randint(0, self.speed // 4)
        self.speedxy.y += randint(0, self.speed // 4)


class Score(pygame.sprite.Sprite):

    def __init__(self, *groups: pygame.sprite.AbstractGroup):
        super().__init__(*groups)
        self.font = pygame.font.SysFont(None, 30)
        self.score = {1: 0, 2: 0}
        self.render()

    def update(self, *args: Any, **kwargs: Any) -> None:
        if "player" in kwargs:
            self.score[kwargs["player"]] += 1
            self.render()
        return super().update(*args, **kwargs)

    def render(self):
        self.image : pygame.Surface = self.font.render(f"{self.score[1]} : {self.score[2]}", True, "white")
        self.rect : pygame.Rect = self.image.get_rect(centerx=cfg.WINDOW.centerx, top=15)


class Game:
    
    def __init__(self):
        pygame.init()
        self.window = pygame.Window(size=cfg.WINDOW.size, 
                                    title="My Kind of Pong", 
                                    position=pygame.WINDOWPOS_CENTERED)
        self.screen = self.window.get_surface()
        self.clock = pygame.time.Clock()
        self.background = pygame.sprite.GroupSingle(Background())
        self.all_sprites = pygame.sprite.Group()
        self.paddle = {}
        self.paddle["left"] = Paddle("left", self.all_sprites)
        self.paddle["right"] = Paddle("right", self.all_sprites)
        self.ball = Ball(self.all_sprites)
        self.score = Score(self.all_sprites)
        self.running = True
        self.pausing = False                        # Pause Flag§\label{srcPong0803}§
        self.helping = False                        # Help Flag§\label{srcPong0804}§
        self.pause = pygame.sprite.GroupSingle(Pause())
        self.help = pygame.sprite.GroupSingle(Help())

    def run(self):
        time_previous = time()
        while self.running:
            self.watch_for_events()
            self.update()
            self.draw()
            self.clock.tick(cfg.FPS)
            time_current = time()
            cfg.DELTATIME = time_current - time_previous
            time_previous = time_current
        pygame.quit()

    def update(self):
        if not (self.pausing or self.helping):      # §\label{srcPong0805}§
            self.check_collision()
            for i in cfg.AI:
                if cfg.AI[i]:
                    self.paddlecontroler(self.paddle[i])
            self.all_sprites.update(action="move")

    def draw(self):
        self.background.draw(self.screen)
        self.all_sprites.draw(self.screen)
        if self.pausing:                            # §\label{srcPong0806}§
            self.pause.draw(self.screen)
        elif self.helping:                          # §\label{srcPong0807}§
            self.help.draw(self.screen)
        self.window.flip()

    def watch_for_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_UP:
                    if not cfg.AI["right"]:
                        self.paddle["right"].update(action="up")
                elif event.key == pygame.K_DOWN:
                    if not cfg.AI["right"]:
                        self.paddle["right"].update(action="down")
                elif event.key == pygame.K_F2:
                    cfg.SOUNDFLAG = not cfg.SOUNDFLAG
                elif event.key == pygame.K_w:
                    if not cfg.AI["left"]:
                        self.paddle["left"].update(action="up")
                elif event.key == pygame.K_s:
                    if not cfg.AI["left"]:
                        self.paddle["left"].update(action="down")
                elif event.key == pygame.K_1:
                    cfg.AI["left"] = not cfg.AI["left"]
                    if not cfg.AI["left"]:
                        self.paddle["left"].update(action="halt")
                elif event.key == pygame.K_2:
                    cfg.AI["right"] = not cfg.AI["right"]
                    if not cfg.AI["right"]:
                        self.paddle["right"].update(action="halt")
                elif event.key == pygame.K_p:
                    if not self.helping:
                        self.pausing = not self.pausing  # Toogle pause mode§\label{srcPong0805}§
                elif event.key == pygame.K_h:
                    if not self.pausing:
                        self.helping = not self.helping  # Toogle help mode§\label{srcPong0806}§
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                    if not cfg.AI["right"]:
                        self.paddle["right"].update(action="halt")
                elif event.key == pygame.K_w or event.key == pygame.K_s:
                    if not cfg.AI["left"]:
                        self.paddle["left"].update(action="halt")
            elif event.type == MyEvents.POINT_FOR:
                self.score.update(player=event.player)

    def check_collision(self):
        if pygame.sprite.collide_rect(self.ball, self.paddle["left"]):
            self.ball.update(action="hflip")
            self.ball.rect.left = self.paddle["left"].rect.right + 1
        elif pygame.sprite.collide_rect(self.ball, self.paddle["right"]):
            self.ball.update(action="hflip")
            self.ball.rect.right = self.paddle["right"].rect.left - 1

    def paddlecontroler(self, paddle: pygame.sprite.Sprite) -> None:
        if paddle.rect.centery > self.ball.rect.centery and paddle.rect.top > 10:
            paddle.update(action="up")
        elif paddle.rect.centery < self.ball.rect.centery and paddle.rect.bottom < cfg.WINDOW.bottom - 10:
            paddle.update(action="down")
        else:
            paddle.update(action="halt")


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

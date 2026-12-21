from os.path import abspath, dirname, join

import pygame

WINDOW = pygame.Rect((0, 0), (120, 650))
FPS = 60 # 10 30 60 120 240 300 600
LIMIT = 500
DELTATIME = 1.0 / FPS  # §\label{srcInvader05f01}§

PATH: dict[str, str] = {}
PATH["file"] = dirname(abspath(__file__))
PATH["assets"] = join(dirname(dirname(PATH["file"])), "assets")
PATH["image"] = join(PATH["assets"], "images")


def imagepath(name: str) -> str:
    return join(PATH["image"], name)

from os.path import abspath, dirname, join

import pygame

WINDOW = pygame.Rect((0, 0), (600, 100))           # Rect object§\label{srcInvader0504a}§
FPS = 60

PATH: dict[str, str] = {}
PATH["file"] = dirname(abspath(__file__))
PATH["assets"] = join(PATH["file"], "assets")
PATH["image"] = join(PATH["assets"], "images")


def imagepath(name: str) -> str:
    return join(PATH["image"], name)

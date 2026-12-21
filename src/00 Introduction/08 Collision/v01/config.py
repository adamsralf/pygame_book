from os import path

import pygame

WINDOW = pygame.Rect((0, 0), (700, 200))
FPS = 60
TITLE = "Collision Types"
PATH: dict[str, str] = {}
PATH["file"] = path.dirname(path.abspath(__file__))
PATH["assets"] = path.join(PATH["file"], "assets")
PATH["image"] = path.join(PATH["assets"], "images")
MODE = "rect"
BOUNDCOLOR = (0, 0, 255)

@staticmethod
def filepath(name: str) -> str:
    return path.join(PATH["file"], name)

@staticmethod
def imagepath(name: str) -> str:
    return path.join(PATH["image"], name)


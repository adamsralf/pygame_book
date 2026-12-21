import os

import pygame

WINDOW = pygame.Rect((0, 0), (700, 650))
PATH: dict[str, str] = {}
PATH["file"] = os.path.dirname(os.path.abspath(__file__))
PATH["assets"] = os.path.join(PATH["file"], "assets")
PATH["image"] = os.path.join(PATH["assets"], "images")
FPS = 60

def filepath(name: str) -> str:
    return os.path.join(PATH["file"], name)

def imagepath(name: str) -> str:
    return os.path.join(PATH["image"], name)

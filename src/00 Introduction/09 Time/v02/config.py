from os import path

import pygame

WINDOW = pygame.Rect((0, 0), (700, 200))
FPS = 60
DELTATIME = 1.0 / FPS
TITLE = "Fireball Using Counter-based Movement"
PATH: dict[str, str] = {}
PATH["file"] = path.dirname(path.abspath(__file__))
PATH["assets"] = path.join(PATH["file"], "assets")
PATH["image"] = path.join(PATH["assets"], "images")

def filepath(name: str) -> str:
    return path.join(PATH["file"], name)

def imagepath(name: str) -> str:
    return path.join(PATH["image"], name)

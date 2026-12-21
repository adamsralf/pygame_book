from os import path

import pygame

WINDOW: pygame.Rect = pygame.Rect(0, 0, 800, 224)
FPS = 60
DELTATIME = 1.0 / FPS
PATH: dict[str, str] = {}
PATH["file"] = path.dirname(path.abspath(__file__))
PATH["assets"] = path.join(PATH["file"], "assets")
PATH["image"] = path.join(PATH["assets"], "images")
PATH["sound"] = path.join(PATH["file"], "sounds")
START_DISTANCE = 20
VOLUME_STEP = 0.05

def get_file(filename: str) -> str:
    return path.join(PATH["file"], filename)

def imagepath(name: str) -> str:
    return path.join(PATH["image"], name)

def get_sound(filename: str) -> str:
    return path.join(PATH["sound"], filename)

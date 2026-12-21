import os

import pygame

WINDOW = pygame.Rect(0, 0, 1220, 1002)
FPS = 60
DELTATIME = 1.0 / FPS
PATH: dict[str, str] = {}
PATH["file"] = os.path.dirname(os.path.abspath(__file__))
PATH["assets"] = os.path.join(PATH["file"], "assets")
PATH["image"] = os.path.join(PATH["assets"], "images")
PATH["sound"] = os.path.join(PATH["file"], "sounds")
CAPTION = 'Bubbles'
RADIUS = {"min": 15}                            # Radius to start with§\label{srcBubble0201}§
DISTANCE = 50                                   # Border-/Bubbledistance§\label{srcBubble0202}§
PLAYGROUND = pygame.Rect(90, 90, 1055, 615)     # Rect inside aquarium§\label{srcBubble0203}§

def get_file(filename: str) -> str:
    return os.path.join(PATH["file"], filename)

def imagepath(name: str) -> str:
    return os.path.join(PATH["image"], name)

def get_sound(filename: str) -> str:
    return os.path.join(PATH["sound"], filename)


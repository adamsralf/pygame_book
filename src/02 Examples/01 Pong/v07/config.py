import os

import pygame

WINDOW : pygame.Rect = pygame.Rect(0, 0, 1000, 600)
FPS : int = 60
DELTATIME : float = 1.0 / FPS
AI : dict[str, bool] = {"left": False, "right": False}
SOUNDFLAG : bool = True                                # Sound flag§\label{srcPong0701}§
PATH : dict[str, str] = {}
PATH["file"] = os.path.dirname(os.path.abspath(__file__))
PATH["sound"] = os.path.join(PATH["file"], "sounds")

def get_sound(filename: str) -> str:
    return os.path.join(PATH["sound"], filename)

class MyEvents:
    POINT_FOR = pygame.event.custom_type()
    MYEVENT = pygame.event.Event(POINT_FOR, player=0)


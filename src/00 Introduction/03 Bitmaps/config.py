from os.path import abspath, dirname, join

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
FPS = 60
ALIENS_NOF = 7

PATH: dict[str, str] = {}
PATH["file"] = dirname(abspath(__file__))
PATH["assets"] = join(PATH["file"], "assets")
PATH["image"] = join(PATH["assets"], "images")

def filepath(name: str) -> str:
    return join(PATH["file"], name)

def imagepath(name: str) -> str:
    return join(PATH["image"], name)
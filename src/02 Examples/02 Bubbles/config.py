from os.path import abspath, dirname, join

PATH: dict[str, str] = {}
PATH["file"] = dirname(abspath(__file__))
PATH["assets"] = join(PATH["file"], "assets")
PATH["image"] = join(PATH["assets"], "images")


def imagepath(name: str) -> str:
    return join(PATH["image"], name)

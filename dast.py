import json
from math import pi
import sys
import os
from PIL import Image

class Size:
    width: int
    height: int
    def __init__(self, sizeDict: dict):
        if ("width" not in sizeDict) or ("height" not in sizeDict):
            print("Invalid dast file. The Size object is invalid!")
            return

        self.width = sizeDict["width"]
        self.height = sizeDict["height"]

    def as_tuple(self) -> tuple[int, int]:
        return (self.width, self.height)

class Color:
    r: int
    g: int
    b: int
    def __init__(self, colorDict: dict):
        if ("r" not in colorDict) or ("g" not in colorDict) or ("b" not in colorDict):
            print("Invalid dast file. The Color object is invalid!")
            return
        
        self.r = colorDict["r"]
        self.g = colorDict["g"]
        self.b = colorDict["b"]

    def as_tuple(self) -> tuple[int, int]:
        return (self.r, self.g, self.b)

class Palette:
    colors: list[Color]

    def __init__(self, paletteObject: list):
        self.colors = list()
        for colorDict in paletteObject:
            color = Color(colorDict)
            self.colors.append(color)

class Dot:
    x: int
    y: int
    colorId: int

    def __init__(self, dotDict: dict):
        if ("x" not in dotDict) or ("y" not in dotDict) or ("colorId" not in dotDict):
            print("Invalid dast file. The Dot object is invalid!")
            return
        self.x = dotDict["x"]
        self.y = dotDict["y"]
        self.colorId = dotDict["colorId"]
        

def main():
    if len(sys.argv) < 3:
        print("please specify the path of dast file! \"python dast.py <path of dast file> <destination path>\"")

    dastPath: str = sys.argv[1]

    if not os.path.exists(dastPath):
        print("dast file doesn't exist at: " + dastPath)

    with open(dastPath, 'r') as dastFile:
        dastDict: dict = json.load(dastFile)

    if ("size" not in dastDict) or ("palette" not in dastDict) or ("dots" not in dastDict):
        print("Invalid dast file. There is no required object!")
        return

    size: Size = Size(dastDict["size"])
    palette: Palette = Palette(dastDict["palette"])
    dots: list[Dot] = list()
    for dotDict in dastDict["dots"]:
        dots.append(Dot(dotDict))
    
    if "pixelPerDot" in dastDict:
        pixelPerDot: int = dastDict["pixelPerDot"]
    else:
        pixelPerDot: int = 1

    backgroundTransparent:bool = "backgroundTransparent" in dastDict

    size.width *= pixelPerDot
    size.height *= pixelPerDot

    colorCount = len(palette.colors)
    if colorCount == 0:
        print("Invalid dast file. At least one color should exist in the Palette object.")
        return

    if backgroundTransparent:
        alpha = 0
    else:
        alpha = 255
    img = Image.new('RGBA', size.as_tuple(), (*palette.colors[0].as_tuple(), alpha))

    for dot in dots:
        x = dot.x
        y = dot.y
        colorId = dot.colorId

        if x < 0 or size.width <= x or y < 0 or size.height <= y:
            print("Invalid dast file. The position of a Dot object ({}, {}) is invalid.".format(x, y))
            return
        if colorId < 0 or colorCount <= colorId:
            print("Invalid dast file. The colorId of a Dot object {} is invalid.".format(colorId))
            return

        for dx in range(x * pixelPerDot, x * pixelPerDot + pixelPerDot):
            for dy in range(y * pixelPerDot, y * pixelPerDot + pixelPerDot):
                alpha = 255
                if backgroundTransparent and colorId == 0:
                    alpha = 0
                img.putpixel((dx, dy), (*palette.colors[colorId].as_tuple(), alpha))

    imagePath = sys.argv[2]
    img.save(imagePath, "png")

if __name__ == "__main__":
    main()
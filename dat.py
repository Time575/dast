import json;
import sys;
import os;

class Size:
    width: int
    height: int

class Color:
    r: int
    g: int
    b: int

class Palette:
    colors: list[Color]

class Drawing:
    dotCount: Size
    palette: Palette
    pixelPerDot: int
    dots: list[int]

def main() -> None:
    if len(sys.argv) < 2:
        print("please specify the path of .dat file!. \"python dat.py <path of .dat file>\"")

    json_path: str = sys.argv[1]

    if not os.path.exists(json_path):
        print("")

if __name__ == "__main__":
    main()
import argparse
from rembg import remove
from PIL import Image
from pathlib import Path



def main():
    parser = argparse.ArgumentParser("Background Remove using rembg")
    parser.add_argument("input", help="Provide an input file", type=str)
    parser.add_argument("output", help="Provide an output file", type=str, default="output.png")
    args = parser.parse_args()
    inputPath = Path(args.input)
    outputPath = Path(args.output)

    try:
        input = Image.open(inputPath)
        output = remove(input)
        output.save(outputPath)
    except FileNotFoundError as e:
        print(f"The path {e.filename} doesn't exists")


if __name__=="__main__":
    main()


import argparse
from numpy import single
from rembg import new_session, remove
from PIL import Image
from pathlib import Path

from rembg.bg import sessions

def single_process(inputPath, outputPath):
    try:
        input = Image.open(inputPath)
        output = remove(input)
        output.save(outputPath)
    except FileNotFoundError as e:
        print(f"The path {e.filename} doesn't exists")

def batch_process(inputPath):
    session = new_session()

    try:
        for file in Path(inputPath).glob("*.png"):
            input_path = str(file)
            output_path = str(file.parent / (file.stem + ".out.png"))
    
            input = Image.open(input_path)
            output = remove(input, sessions=session)
            output.save(output_path)
    except Exception as e:
        print(f"Error: {e}")
    
def main():
    parser = argparse.ArgumentParser("Background Remove using rembg")
    parser.add_argument("input", help="Provide an input file", type=str)
    parser.add_argument("output", help="Provide an output file", type=str, default="output.png")
    args = parser.parse_args()
    inputPath = Path(args.input)
    outputPath = Path(args.output)

    single_process(inputPath, outputPath)


if __name__=="__main__":
    main()


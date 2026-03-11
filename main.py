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
    parser.add_argument("-b", "--batch", help="Batch processing. (only PNG support)", type=bool)
    args = parser.parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)
    batch_path = Path(args.batch)

    if args.batch:
        batch_process(batch_path)
    else:
        single_process(input_path, output_path)


if __name__=="__main__":
    main()


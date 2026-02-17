import os
import json
import argparse
from extractor.preprocessing import clean_text
from extractor.parser import InvoiceParser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "patterns.json")

def process_file(file_path, output_dir):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    text = clean_text(text)
    parser = InvoiceParser(CONFIG_PATH)
    result = parser.parse(text)

    filename = os.path.basename(file_path).replace(".txt", ".json")
    output_path = os.path.join(output_dir, filename)

    with open(output_path, "w") as f:
        json.dump(result, f, indent=4)

    print(f"Processed {file_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input file or folder")
    parser.add_argument("--output", default=os.path.join(BASE_DIR, "output"), help="Output folder")

    args = parser.parse_args()
    os.makedirs(args.output, exist_ok=True)

    if os.path.isdir(args.input):
        for file in os.listdir(args.input):
            if file.endswith(".txt"):
                process_file(os.path.join(args.input, file), args.output)
    else:
        process_file(args.input, args.output)

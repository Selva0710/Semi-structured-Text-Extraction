# Invoice Extractor

A modular, regex-based invoice extraction system designed for IT invoices.
This system extracts key fields such as Invoice ID, Date, Total Amount, Client ID, and more from semi-structured text files.

## Features

- **No LLMs/ML**: Purely algorithmic extraction for deterministic results.
- **Config-Driven**: All regex patterns are defined in `config/patterns.json`.
- **Validation & Normalization**: Data is validated and normalized (e.g., dates to YYYY-MM-DD).
- **Evaluation**: Built-in script to measure field-level accuracy against ground truth.
- **Logging**: Detailed logging of missing fields or errors.

## Project Structure

- `config/`: Configuration files (patterns).
- `dataset/`: Input invoices and ground truth JSONs.
- `extractor/`: Core logic (preprocessing, pattern matching, validation).
- `tests/`: Unit tests.
- `output/`: Processed JSON files.
- `main.py`: CLI entry point for processing files.
- `evaluation.py`: Script to calculate accuracy.

## 🎥 Project Demonstration

This video demonstrates:

- Project structure overview
- Running invoice extraction
- Generated JSON output
- Accuracy evaluation
- Unit test execution

🔗 **Demo Link:**  
https://drive.google.com/file/d/1d7Wje5hXspINf_dlJPc6g3OEFVWJC_8x/view?usp=sharing

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Process a single file

```bash
python main.py --input dataset/invoices/it_invoice_001.txt
```

### Process a directory

```bash
python main.py --input dataset/invoices/
```

### Run Tests

```bash
python -m pytest tests/
```

### Evaluate Accuracy

```bash
python evaluation.py
```

## Development

- Add new patterns in `config/patterns.json`.
- Add new validation logic in `extractor/validator.py`.

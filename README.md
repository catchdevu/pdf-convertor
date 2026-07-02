# PDF Converter Utility

A lightweight, high-performance Python script to convert PDF files to text, extract pages as images (PNG/JPG), and combine multiple images back into a single PDF.

Powered by [PyMuPDF](https://github.com/pymupdf/PyMuPDF).

## Requirements

- Python 3.x
- `pymupdf` library

## Installation

Install the required library using:
```bash
pip install -r requirements.txt
```

## Usage

### 1. Extract Text from a PDF
Extracts text content and saves it to a `.txt` file.
```bash
python converter.py to-text input.pdf
```
*Optional: Specify custom output path:*
```bash
python converter.py to-text input.pdf -o output_text.txt
```

### 2. Convert PDF Pages to Images
Converts each page of a PDF to a separate image.
```bash
python converter.py to-images input.pdf
```
*Optional: Customize directory, image format, and DPI:*
```bash
python converter.py to-images input.pdf -o my_images -f jpg -d 300
```

### 3. Combine Images to a PDF
Combines multiple image files into a single PDF document in the specified order.
```bash
python converter.py to-pdf img1.png img2.png -o output.pdf
```

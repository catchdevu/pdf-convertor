import os
import sys
import argparse

# Check and import PyMuPDF (fitz)
try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF is not installed. Installing it now...")
    import subprocess
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf"])
        import fitz
        print("PyMuPDF installed successfully!\n")
    except Exception as e:
        print(f"Error installing PyMuPDF: {e}")
        print("Please run: pip install pymupdf")
        sys.exit(1)

def pdf_to_text(pdf_path, txt_path=None):
    """Extracts text from a PDF file and saves it to a text file."""
    if not os.path.exists(pdf_path):
        print(f"Error: File not found: {pdf_path}")
        return

    print(f"Extracting text from: {pdf_path}")
    if not txt_path:
        txt_path = os.path.splitext(pdf_path)[0] + ".txt"
    
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += f"--- Page {page_num + 1} ---\n"
            text += page.get_text() + "\n"
            
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Success! Text successfully saved to: {txt_path}")
    except Exception as e:
        print(f"Error processing PDF: {e}")

def pdf_to_images(pdf_path, output_dir=None, image_format="png", dpi=150):
    """Converts PDF pages to images (PNG/JPEG)."""
    if not os.path.exists(pdf_path):
        print(f"Error: File not found: {pdf_path}")
        return

    print(f"Converting PDF pages to images: {pdf_path}")
    if not output_dir:
        output_dir = os.path.splitext(pdf_path)[0] + "_pages"
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        doc = fitz.open(pdf_path)
        zoom = dpi / 72  # 72 is standard PDF DPI
        mat = fitz.Matrix(zoom, zoom)
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pix = page.get_pixmap(matrix=mat)
            output_path = os.path.join(output_dir, f"page_{page_num + 1}.{image_format}")
            pix.save(output_path)
            print(f"Saved: {output_path}")
        print(f"Success! All pages saved as images in: {output_dir}")
    except Exception as e:
        print(f"Error converting PDF to images: {e}")

def images_to_pdf(image_paths, pdf_path):
    """Combines multiple images into a single PDF."""
    print(f"Combining {len(image_paths)} images into PDF: {pdf_path}")
    try:
        doc = fitz.open()
        for img_path in image_paths:
            if not os.path.exists(img_path):
                print(f"Warning: Image file not found, skipping: {img_path}")
                continue
            imgdoc = fitz.open(img_path)
            pdfbytes = imgdoc.convert_to_pdf()
            imgpdf = fitz.open("pdf", pdfbytes)
            doc.insert_pdf(imgpdf)
            
        doc.save(pdf_path)
        doc.close()
        print(f"Success! PDF successfully created: {pdf_path}")
    except Exception as e:
        print(f"Error creating PDF: {e}")

def main():
    parser = argparse.ArgumentParser(description="PDF Conversion Utility Tool")
    subparsers = parser.add_subparsers(dest="command", help="Conversion commands")

    # PDF to Text
    text_parser = subparsers.add_parser("to-text", help="Extract text from PDF")
    text_parser.add_argument("pdf", help="Path to input PDF file")
    text_parser.add_argument("-o", "--output", help="Path to output text file (optional)")

    # PDF to Images
    img_parser = subparsers.add_parser("to-images", help="Convert PDF pages to images")
    img_parser.add_argument("pdf", help="Path to input PDF file")
    img_parser.add_argument("-o", "--output-dir", help="Output directory for images (optional)")
    img_parser.add_argument("-f", "--format", default="png", choices=["png", "jpg", "jpeg"], help="Output image format (default: png)")
    img_parser.add_argument("-d", "--dpi", type=int, default=150, help="Image resolution DPI (default: 150)")

    # Images to PDF
    pdf_parser = subparsers.add_parser("to-pdf", help="Combine images into a single PDF")
    pdf_parser.add_argument("images", nargs="+", help="Paths to input image files")
    pdf_parser.add_argument("-o", "--output", required=True, help="Path to output PDF file")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "to-text":
        pdf_to_text(args.pdf, args.output)
    elif args.command == "to-images":
        pdf_to_images(args.pdf, args.output_dir, args.format, args.dpi)
    elif args.command == "to-pdf":
        images_to_pdf(args.images, args.output)

if __name__ == "__main__":
    main()

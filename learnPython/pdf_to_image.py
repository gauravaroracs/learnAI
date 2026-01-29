from pathlib import Path
import zipfile
import fitz  # PyMuPDF

# ================================
# 👇 EDIT THIS PATH MANUALLY
PDF_PATH = "/Users/gauravarora/Library/CloudStorage/GoogleDrive-gauravaroraofficial00@gmail.com/My Drive/imp documents  gaurav(id,cv)/Personal Docs/Germany Application Docs/German Post Admission/TU darmstadt/W25:26/Subjects Taken this semseter/Intro to LLM/2_SlideCL NLP Basics.pdf"
# Example:
# PDF_PATH = "/Users/gaurav/Downloads/sample.pdf"
# ================================

DPI = 200  # change if you want higher / lower quality


def clean(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name).strip("_")


def main():
    pdf_path = Path(PDF_PATH).expanduser().resolve()
    print("DEBUG PDF_PATH =", repr(PDF_PATH))
    print("DEBUG resolved =", pdf_path)

    if not pdf_path.exists() or pdf_path.suffix.lower() != ".pdf":
        raise FileNotFoundError(f"Invalid PDF path: {pdf_path}")

    folder = pdf_path.parent
    base = clean(pdf_path.stem)

    images_dir = folder / f"{base}_images"
    images_dir.mkdir(exist_ok=True)

    doc = fitz.open(pdf_path)
    matrix = fitz.Matrix(DPI / 72, DPI / 72)

    image_files = []

    for i in range(len(doc)):
        page = doc.load_page(i)
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        img_path = images_dir / f"{base}_page_{i+1:03d}.png"
        pix.save(img_path)
        image_files.append(img_path)

    doc.close()

    zip_path = folder / f"{base}_images.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for img in image_files:
            z.write(img, arcname=img.name)

    print("✅ DONE")
    print(f"PDF: {pdf_path.name}")
    print(f"Pages: {len(image_files)}")
    print(f"Images folder: {images_dir}")
    print(f"ZIP: {zip_path}")


if __name__ == "__main__":
    main()
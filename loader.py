import fitz
import os


def load_pdf_stream(file_path):
    doc = fitz.open(file_path)

    for page_num, page in enumerate(doc):
        text = page.get_text("text")

        if text.strip():
            yield {
                "text": text,
                "metadata": {
                    "source": os.path.basename(file_path),
                    "page": page_num
                }
            }
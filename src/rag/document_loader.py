from pathlib import Path
from pypdf import PdfReader


def load_document(file_path):

    path = Path(file_path)

    # Load TXT files
    if path.suffix.lower() == ".txt":

        with open(path, "r", encoding="utf-8") as file:
            return file.read()


    # Load PDF files
    elif path.suffix.lower() == ".pdf":

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text


    else:

        raise ValueError(
            f"Unsupported file type: {path.suffix}"
        )
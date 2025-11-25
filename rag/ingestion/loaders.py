import os
from pypdf import PdfReader

def load_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t + "\n"
    return text

def load_document(path):
    ext = path.lower().split(".")[-1]

    if ext == "txt":
        return load_txt(path)

    if ext == "pdf":
        return load_pdf(path)

    raise ValueError(f"Unsupported file type: {ext}")

def load_all_from_folder(folder):
    docs = []
    for fname in os.listdir(folder):
        fpath = os.path.join(folder, fname)
        if os.path.isfile(fpath):
            try:
                text = load_document(fpath)
                docs.append((fname, text))
            except:
                print(f"Skipped: {fname}")
    return docs

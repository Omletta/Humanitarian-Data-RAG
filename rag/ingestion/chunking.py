import nltk
from nltk.tokenize import sent_tokenize

def sentence_chunk(text, max_chars=400, overlap=80):
    sentences = sent_tokenize(text)

    chunks = []
    current = ""

    for sent in sentences:
        if len(current) + len(sent) < max_chars:
            current += " " + sent
        else:
            chunks.append(current.strip())
            current = sent

    if current:
        chunks.append(current.strip())

    # Add overlap between chunks
    overlapped = []
    for i, chunk in enumerate(chunks):
        if i == 0:
            overlapped.append(chunk)
            continue

        prev = chunks[i - 1]
        overlap_text = prev[-overlap:]
        overlapped.append(overlap_text + " " + chunk)
        

    return overlapped

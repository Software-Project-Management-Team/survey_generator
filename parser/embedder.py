from pdf_parser import extract_pdf_pages
from text_chunker import semantic_chunk
import numpy as np

def get_embedding(text):
    return np.random.rand(768).tolist()

def build_chunk(text, section, page, name):
    return {
        "text": text,
        "embedding": get_embedding(text),
        "metadata": {
            "section": section,
            "page": page,
            "pdf_name": name
        }
    }

def parse_and_embed(pdf_list, add_documents):
    chunks = []
    for path in pdf_list:
        name = path.split("/")[-1]
        pages = extract_pdf_pages(path)
        for p in pages:
            for ck in semantic_chunk(p["text"]):
                chunks.append(build_chunk(ck, p["section"], p["page"], name))
    if chunks:
        add_documents(chunks)
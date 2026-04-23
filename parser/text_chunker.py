from langchain.text_splitter import RecursiveCharacterTextSplitter

def semantic_chunk(text, chunk_size=512, chunk_overlap=51):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n","\n",". "," ",""]
    )
    return splitter.split_text(text)
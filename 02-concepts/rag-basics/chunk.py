from langchain_text_splitters import RecursiveCharacterTextSplitter

your_long_document = """
LangChain is a framework for developing applications powered by LLMs.
It provides tools for document loading, splitting, retrieval, memory,
agents, and more.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=20,        # aim for ~800 chars per chunk
    chunk_overlap=10,     # adjacent chunks share 100 chars (context glue)
)

chunks = splitter.split_text(your_long_document)
print(f"Length of chunks [Recursive Chunking] : {len(chunks)}")    # → e.g. 47 chunks ready to embed
print(f"Chunks details [Recusive Chunking]: {chunks}")

print(f"---------------------------------------------------------------------------------")

from langchain_text_splitters import HTMLHeaderTextSplitter
headers = [
    ("h1", "Section"),
    ("h2", "Subsection"),
]

splitter = HTMLHeaderTextSplitter(
    headers_to_split_on=headers
)

docs = splitter.split_text(your_long_document)
print(f"Chunks details [Structure Chunking]: {docs}")
import chromadb
from pathlib import Path

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="resumes"
)

data_folder = Path("data")

for file in data_folder.glob("*.txt"):
    content = file.read_text()

    collection.add(
        documents=[content],
        ids=[file.stem]
    )

print("Resumes loaded into ChromaDB") 

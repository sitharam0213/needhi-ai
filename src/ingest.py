from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

CHROMA_PATH     = "chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# All legal PDFs with their category tags
PDF_FILES = {
    "data/constitution.pdf":         "constitution",
    "data/motor_vehicles_act.pdf":   "traffic",
    "data/ipc.pdf":                  "criminal",
    "data/consumer_protection.pdf":  "consumer",
    "data/it_act.pdf":               "cyber",
    "data/labour_act.pdf":           "labour",
}

def load_pdfs():
    all_docs = []
    for pdf_path, category in PDF_FILES.items():
        if not os.path.exists(pdf_path):
            print(f"⚠️  Skipping {pdf_path} — file not found")
            continue
        print(f"📄 Loading {pdf_path}...")
        loader = PyPDFLoader(pdf_path)
        docs   = loader.load()
        # Tag each chunk with its legal category
        for doc in docs:
            doc.metadata["category"] = category
            doc.metadata["source"]   = pdf_path
        all_docs.extend(docs)
        print(f"   ✅ {len(docs)} pages loaded")
    return all_docs

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " "]
    )
    chunks = splitter.split_documents(docs)
    print(f"\n✅ Total chunks created: {len(chunks)}")
    return chunks

def create_vector_store(chunks):
    print("\n🧠 Creating embeddings — please wait...")
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )
    print(f"✅ Stored {len(chunks)} chunks in ChromaDB!")
    return vector_store

def ingest():
    print("🚀 Starting Legal Knowledge Base ingestion...\n")
    docs   = load_pdfs()
    if not docs:
        print("❌ No PDFs found! Please add PDFs to the data/ folder.")
        return
    chunks = split_documents(docs)
    create_vector_store(chunks)
    print("\n🎉 Legal Knowledge Base is ready!")
    print(f"   Total documents ingested: {len(docs)} pages")
    print(f"   Total chunks stored: {len(chunks)}")

if __name__ == "__main__":
    ingest()
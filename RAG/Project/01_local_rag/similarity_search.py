from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Load document

loader = TextLoader(
    "../data/college.txt",
    encoding="utf-8"
)
docs = loader.load()


# 2. Split document

splitter = RecursiveCharacterTextSplitter(
    chunk_size=80,
    chunk_overlap=10
)

chunks = splitter.split_documents(docs)


# 3. Create embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Create Vector DB

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./college_db"
)


# 5. User Query

query = "What is attendance fee?"


# 6. Search Similar Chunks

results = db.similarity_search(
    query,
    k=1
)


# 7. Print Retrieved Knowledge

print("Question:")
print(query)

print("\nRelevant Information:")

for result in results:
    print("----------------")
    print(result.page_content)
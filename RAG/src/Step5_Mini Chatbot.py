documents = {
    "hostel fee": "Hostel fee is ₹50,000",
    "exam": "Exam fee is ₹2,000",
    "admission": "Admission fee is ₹20,000"
}

question = input("Ask a question: ")

for key in documents:
    if key in question.lower():
        print(documents[key])


# Flow of RAG:
# PDF
# ↓
# Chunking
# ↓
# Embeddings
# ↓
# Vector Database
# ↓
# Retriever
# ↓
# LLM
# ↓
# Answer
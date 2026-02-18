from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text = 'Delhi is capital of India'
documents = [
    "Delhi is capital of India",
    "Washington is capital of the USA",
    "Amsterdam is capital of the Netherlands"
]

vector = embedding.embed_query(text)
vector_docs = embedding.embed_documents(documents)

print(vector)
print(vector_docs)
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)
documents = [
    "Delhi is capital of India",
    "Washington is capital of the USA",
    "Amsterdam is capital of the Netherlands"
]

result = embedding.embed_documents(documents)

print(result)
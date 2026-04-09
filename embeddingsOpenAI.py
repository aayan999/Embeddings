from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text = "What is the capital of India"

model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

embedded_query = model.embed_query(text)

print(embedded_query)
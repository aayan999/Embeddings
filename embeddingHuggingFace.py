# If used by using API Key
# from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

# model = HuggingFaceEndpointEmbeddings(
#     model="sentence-transformers/all-MiniLM-L6-v2",
# )

# vector = model.embed_query("Whats the weather Today?")
# print(vector)


# Runs locally
from langchain_huggingface import HuggingFaceEmbeddings

model_name = "sentence-transformers/all-MiniLM-L6-v2"

embedding_model = HuggingFaceEmbeddings(
    model_name=model_name
)

vector = embedding_model.embed_query("Whats the Weather Today?")
print(vector)

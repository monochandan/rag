from dotenv import load_dotenv
import os
from openai import OpenAI

from google import genai

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

google_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# conversation = client.chat.completions.create(
#     model = "gpt-4o-mini",
#     messages = [
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "What is the capital of France?"}
#     ]
# )

# print(conversation.choices[0].message.content)


# response = client.embeddings.create(
#     input="Your text string goes here",
#     model="text-embedding-3-small"
# )

# print(response)


# gemini embeddings (free)
# https://ai.google.dev/gemini-api/docs/models/gemini-embedding-001
result = google_client.models.embed_content(
        model="gemini-embedding-2",
        contents="What is the meaning of life?"
)

# [ContentEmbedding(
#   values=[
#     -0.016332133,
#     -0.0043764366,
#     -0.0011324773,
#     -0.011240026,
#     0.00029597108,
#     <... 3067 more items ...>,
#   ]
# )]

print(result.embeddings[0].values)
# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Explicitly load from a .env file or environment
# load_dotenv() 

# # Debug: Print the first 4 characters to verify it exists (never print the whole key!)
# api_key = os.getenv("GOOGLE_API_KEY")
# if api_key:
#     print(f"Key found: {api_key[:4]}****")
# else:
#     print("CRITICAL: No API key found in environment!")

# # Pass the key EXPLICITLY to the model to avoid any lookup issues
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3-flash-preview",
#     google_api_key=api_key, # Explicitly pass the variable
#     temperature=0
# )
from google import genai
import os

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="Explain how AI works in a few words"
)
print(response.text)

# curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent" \
#   -H 'Content-Type: application/json' \
#   -H 'X-goog-api-key: AIzaSyD_22JOmYHb4zbsWwWYRnaspmZjZs5iVZg' \
#   -X POST \
#   -d '{
#     "contents": [
#       {
#         "parts": [
#           {
#             "text": "Explain how AI works in a few words"
#           }
#         ]
#       }
#     ]
#   }'
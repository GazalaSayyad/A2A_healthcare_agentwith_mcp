import os
import base64
from google import genai
from dotenv import load_dotenv

# 1. Load your .env file
load_dotenv()

class PolicyAgent:
    def __init__(self) -> None:
        pdf_path = "data/2026AnthemgHIPSBC.pdf"
        
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF not found at {pdf_path}")
        self.pdf_path = pdf_path
        
        # 2. Initialize using the working syntax
        # It will pull GOOGLE_API_KEY from your .env
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        
        # Using the specific model you requested
        self.model_id = "gemini-3-flash-preview"
        print(f"--- {self.model_id} Agent Ready ---")
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    def answer_query(self, prompt: str) -> str:
        # 3. Read and encode the PDF
        with open(self.pdf_path, "rb") as f:
            pdf_bytes = f.read()
            pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

        # 4. Construct the multimodal prompt
        # We pass the PDF as inline_data so the model sees charts/tables
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[
                "You are an expert insurance agent. Use the provided PDF to answer the question. "
                "If the information is not in the document, say 'I don't know'.",
                {
                    "inline_data": {
                        "mime_type": "application/pdf",
                        "data": pdf_base64
                    }
                },
                f"User Question: {prompt}"
            ]
        )

        # 5. Return the text and escape $ for LaTeX
        return response.text.replace("$", r"\$")

# if __name__ == "__main__":
#     # Ensure this file exists in your data folder
#     agent = PolicyAgent("data/2026AnthemgHIPSBC.pdf")
    
#     query = "What is the primary coverage for mental health?"
#     answer = agent.answer_query(query)
    
#     print(f"\nQ: {query}")
#     print(f"A: {answer}")
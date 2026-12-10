from pathlib import Path

from dotenv import load_dotenv
from google import genai

from llm_extract.models import EmailExtraction

load_dotenv()
client = genai.Client()


def extract(email_text: str) -> str:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=f"Extract the support ticket details from this customer email:\n\n{email_text}",
        config={
            "response_mime_type": "application/json",
            "response_json_schema": EmailExtraction.model_json_schema(),
        },
    )
    return response.text


if __name__ == "__main__":
    print(extract(Path("samples/08_not_delivered_no_order_number.txt").read_text()))

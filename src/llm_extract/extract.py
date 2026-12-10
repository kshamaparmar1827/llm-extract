import logging
from pathlib import Path

from pydantic import ValidationError


from dotenv import load_dotenv
from google import genai
from google.genai import types

from llm_extract.models import EmailExtraction

load_dotenv()
client = genai.Client()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _call_model(prompt: str, config: dict) -> types.GenerateContentResponse:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=config,
    )
    return response


def extract(email_text: str) -> EmailExtraction | None:
    prompt = (
        f"Extract the support ticket details from this customer email:\n\n{email_text}"
    )
    config = {
        "response_mime_type": "application/json",
        "response_json_schema": EmailExtraction.model_json_schema(),
    }
    try:
        raw = _call_model(prompt, config).text
        return EmailExtraction.model_validate_json(raw)
    except ValidationError as e:
        logger.warning(f"Error string is: {e} , Error Output is: {raw}")
        retry_prompt = f"{prompt} \n 'the previous answer was invalid' \n {str(e)} 'Return corrected JSON.'"
        try:
            retry_raw = _call_model(retry_prompt, config).text
            return EmailExtraction.model_validate_json(retry_raw)
        except ValidationError as retry_e:
            logger.error(f"Error string is: {retry_e} , Error Output is: {retry_raw}")
            return None


if __name__ == "__main__":
    print(extract(Path("samples/08_not_delivered_no_order_number.txt").read_text()))

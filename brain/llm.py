import json
import re
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL_NAME = os.getenv("MODEL")
BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


def get_intent(user_input):

    prompt = f"""
Return ONLY valid JSON.

If user wants to open an app:
{{"tool":"open_app","parameters":{{"app_name":"name"}}}}

If user wants to search something:
{{"tool":"browser_search","parameters":{{"query":"text"}}}}

If user just wants to talk:
{{"tool":"chat","parameters":{{"response":"your reply"}}}}

User: {user_input}
"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            max_tokens=60
        )

        raw_output = response.choices[0].message.content.strip()
        print("RAW LLM OUTPUT:", raw_output)

        # Extract JSON safely
        json_match = re.search(r'\{.*\}', raw_output, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())

        return None

    except Exception as e:
        print("LLM Exception:", e)
        return None
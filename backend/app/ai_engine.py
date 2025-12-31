from openai import OpenAI
from backend.app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_text():
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You write short, engaging social media posts."},
            {"role": "user", "content": "Generate a creative tweet."}
        ],
    )

    return response.choices[0].message.content.strip()

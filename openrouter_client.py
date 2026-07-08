import os

from openai import OpenAI


client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def ask_openrouter(prompt):

    try:

        completion = client.chat.completions.create(

            model="google/gemini-3.5-flash",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            max_tokens=300

        )

        return completion.choices[0].message.content

    except Exception as e:

        return f"OpenRouter Error: {str(e)}"
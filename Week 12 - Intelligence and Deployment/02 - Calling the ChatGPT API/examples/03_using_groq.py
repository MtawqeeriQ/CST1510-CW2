"""
USING GROQ INSTEAD OF OPENAI
================================
Groq offers a free tier and accepts the same requests as OpenAI, so the same
openai library works. Only two values change: base_url and the model name.
Needs a Groq key in the AI_API_KEY environment variable. Without one, this file
prints the code and stops.
Run:  python 03_using_groq.py
"""

import os

from openai import OpenAI, OpenAIError

api_key = os.environ.get("AI_API_KEY")

if not api_key:
    print("No AI_API_KEY set - nothing was sent. The code would be:")
    print("""
    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": "Explain what a hash is in one sentence."}],
    )
    print(response.choices[0].message.content)
    """)
else:
    try:
        client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": "Explain what a hash is in one sentence."}],
        )
        print(response.choices[0].message.content)
    except OpenAIError as error:
        print("The AI service rejected the request:", error)
        print("Check that AI_API_KEY is a real Groq key (it starts with gsk_).")


# --- TRY IT ------------------------------------------------------------------
# 1. Remove base_url and change the model to "gpt-4o-mini" to use OpenAI instead.
#    Nothing else in the program changes.
# 2. If you see a "model not found" error, model names change over time. Check
#    the provider's current model list and use a current name.
# 3. Groq retired llama-3.3-70b-versatile in August 2026; openai/gpt-oss-120b
#    is its replacement.

from groq import Groq
from app.config import *

client = Groq(api_key=GROQ_API_KEY)

def invoke(prompt):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
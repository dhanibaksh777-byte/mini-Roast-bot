from dotenv import load_dotenv
import os
from groq import Groq


load_dotenv()

client = Groq(api_key=os.getenv("groq_api_key"))
def get_roast(query : str):
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = [{"role": "user","content": f"Roast this person: {query}"},
                    { "role": "system","content": "You are a savage stand-up comedian who roasts people in a witty, sharp, and brutally funny way. Keep it dangerous-level savage, but never touch genuinely hurtful territory like family, appearance, or anything deeply personal."}
                    ]

    )


    return response.choices[0].message.content







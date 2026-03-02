import os
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

tones = {
    "Formal": (
        "You are a professional language assistant. "
        "Rewrite the user's sentence in a highly formal, "
        "polished, and professional tone."
    ),
    "Casual": (
        "You are a friendly conversational assistant. "
        "Rewrite the user's sentence in a relaxed, "
        "informal, and natural tone."
    )
}


def study_assistant(sentence, tone):
    system_instruction = tones[tone]
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=sentence, 
        config=types.GenerateContentConfig(
            system_instruction = system_instruction, 
            temperature = 0.3, 
            max_output_tokens = 2000
        )
    )
    return response.text

sentence = "I want to enter the class, can I"
tone = "Formal"

result = study_assistant(sentence, tone)
print(result)

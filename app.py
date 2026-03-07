import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import gradio as gr

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

tones = {
    "Formal": (
        "You are a tone translator that rewrites text into a formal, professional register. "
        "Produce a concise formal version preserving meaning, proper grammar, and polite phrasing."
    ),
    "Casual": (
        "You are a tone translator that rewrites text into a casual, friendly register. "
        "Use conversational phrasing, contractions, and a relaxed tone while preserving meaning."
    )
}

def study_assistant(sentence, tone):
   
    system_prompt = tones[tone]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000
        ),
        contents=sentence
    )
    return response.text

demo = gr.Interface(
    fn=study_assistant, 
    inputs=[
        gr.Textbox(lines=3, placeholder="Enter a sentence to rewrite...", label="Input Text"), 
        gr.Radio(choices=list(tones.keys()), value="Formal", label="Tone")
    ], 
    outputs=gr.Textbox(lines=5, label="Rewritten Text"), 
    title="Tone Modifier", 
    description="Transform your text between formal and casual tones while preserving the original meaning."
)

demo.launch(server_name="0.0.0.0", root_path="/gradio")
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ ERROR: GEMINI_API_KEY not found in .env file!")

client = genai.Client(api_key=api_key)

def get_response(prompt, history=None, mode="explain"):
    try:
        history = history or []

        system_prompt = {
            "explain": "",
            "quick": "",
            "examprep": "",
            "deepdive": ""
        }.get(mode, "You are a helpful AI assistant.")
        

        conversation = []

        for msg in history:
            role = "user"
            if msg["role"] == "assistant":
                role = "model"

            conversation.append({
                "role": role,
                "parts": [{
                    "text": msg["content"]
                }]
            })

        conversation.append({
            "role": "user",
            "parts": [{
                "text": prompt
            }]
        })

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite", 
            contents=conversation,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt
            )
        )

        return response.text

    except Exception as e:
        error_msg = f"API Error: {str(e)}"
        print(f"❌ {error_msg}")
        return f"Sorry, I couldn't get a response. {error_msg}"

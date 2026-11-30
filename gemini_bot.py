import os
from io import BytesIO
from dotenv import load_dotenv
from google import genai
from google.genai import types



load_dotenv() 

def get_api_key():

    api_key = os.getenv("GOOGLE_API_KEY")    
    if not api_key:        
        raise ValueError(            
            "GEMINI_API_KEY was not found. Add it to your .env file."        
            )    
    return api_key


def create_gemini_client():
    return genai.Client(api_key=get_api_key())

def build_conversation(prompt, chat_history):
    conversation = []
    for message in chat_history:
        role = "user" if message["role"] == "user" else "model"
        conversation.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=message["content"])]
            )
        )
    conversation.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)]
        )
    )
    return conversation


def get_gemini_response(prompt, image=None, chat_history=None):
    
    if not prompt or not prompt.strip():
        raise ValueError("Please enter a message.")
    
    if chat_history is None:
        chat_history = []
        
    client = create_gemini_client()
    contents = build_conversation(prompt, chat_history)
    

    if image is not None:
        image_buffer = BytesIO()
        image.convert("RGB").save(image_buffer, format="JPEG", quality=90)
        image_part = types.Part.from_bytes(
            data=image_buffer.getvalue(),
            mime_type="image/jpeg"
        )
        contents[-1].parts.append(image_part)
        
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful, clear, beginner-friendly assistant. "
                "Answer accurately. If an image is provided, describe only "
                "what can reasonably be observed and explain uncertainty."
            ),
            temperature=0.7,
            max_output_tokens=2048
        )
    )
    
    if not response.text:
        return "Gemini did not return text. Please try a different prompt."
    return response.text

def test_text_chat():
    question = input("Ask Gemini: ")
    print("\nGemini:", get_gemini_response(question))

if __name__ == "__main__":
    test_text_chat()
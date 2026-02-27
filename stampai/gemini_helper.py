import os
from dotenv import load_dotenv
from google import genai

# Load environment variable
load_dotenv(dotenv_path='../.env')

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

def format_legal_document(user_text):
    prompt = f"""
Convert the following speech into a properly formatted legal document.
Use formal legal language.
Add headings, date, and signature section.
Do not include any Markdown formatting blocks (e.g. ```text or ```md) around your response.

***CRITICAL INSTRUCTION FOR LANGUAGE***: 
You MUST generate the ENTIRE document natively in the exact language the user used or requested in their speech (e.g., if they ask for "Hindi language", write the entire output in Hindi script. Do NOT just output English). If no specific language is mentioned, default to English.

Content:
{user_text}
"""
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text.replace('```', '')
    except Exception as e:
        print(f"Error generating content: {e}")
        return "Error: Could not format document. Please try again."

import google.generativeai as genai
import re
import os
from typing import List
from config import Parameters

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def get_completion(complete_prompt: str) -> str:
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(complete_prompt)
        return response.text
    except Exception as e:
        print(f"Encountered an error: {e}")
        return f"Error: {str(e)}"

def get_questions(text_questions: str) -> List[str]:
    question_list = re.findall(r'\d[.:\s]*(.*)', text_questions)
    return question_list
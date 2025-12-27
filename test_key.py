from dotenv import load_dotenv
load_dotenv()

import os
import google.generativeai as genai

print("KEY:", os.getenv("GOOGLE_API_KEY"))

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-pro")
response = model.generate_content("Say hello")
print(response.text)

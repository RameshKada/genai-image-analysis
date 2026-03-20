import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Correct model (from your list)
model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_image(image_path):
    image = Image.open(image_path)

    prompt = """
    Analyze this image and provide:
    1. Description
    2. Objects detected
    3. Scene type
    4. Use case
    """

    response = model.generate_content(
        contents=[prompt, image]
    )

    return response.text
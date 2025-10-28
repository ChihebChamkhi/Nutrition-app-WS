"""List available Gemini models."""
import google.generativeai as genai
from config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

print("Fetching available models...")
for model in genai.list_models():
    print(f"Model: {model.name}")
    print(f"  Display Name: {model.display_name}")
    print(f"  Supported Methods: {model.supported_generation_methods}")
    print()



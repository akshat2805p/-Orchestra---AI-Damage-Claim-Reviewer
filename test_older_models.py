import os
from google import genai
import PIL.Image

API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
client = genai.Client(api_key=API_KEY)

img_path = r"c:\Users\aksha\OneDrive\Desktop\orchestra\claims\images\test\case_001\img_1.jpg"
import pillow_avif
img = PIL.Image.open(img_path)

models_to_test = [
    'gemini-1.5-flash',
    'gemini-1.5-pro',
    'gemini-2.0-flash-exp'
]

for m in models_to_test:
    print(f"Testing {m}...")
    try:
        response = client.models.generate_content(
            model=m,
            contents=["What is in this image?", img]
        )
        print(f"SUCCESS: {m}")
    except Exception as e:
        print(f"FAIL: {m} - {e}")

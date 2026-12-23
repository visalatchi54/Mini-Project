import sys
sys.stdout.reconfigure(encoding="utf-8")
import os
from dotenv import load_dotenv
from google import genai
from PIL import Image

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

print("AI ART AND CRAFT ASSISTANT")

while True:
    
    image_path = input("\nEnter image path: ").strip().strip('"').strip("'")

    print("\n1. English")
    print("2. Tamil")

    lang = input("Select language: ")

    if lang == "1":
        language = "English"
    elif lang == "2":
        language = "Tamil"
    else:
        print("Invalid choice")
        continue

    print("\n1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    level = input("Select level: ")

    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    if level not in levels:
        print("Invalid level")
        continue

    try:
        image = Image.open(image_path)

        prompt = f"""
        You are an AI Art and Craft Assistant.

        Analyse the given image.

        Provide:
        1. Name of the craft
        2. Type of art
        3. Materials required
        4. Colour combinations
        5. Step-by-step instructions
        6. Difficulty level

        Language: {language}
        Difficulty: {levels[level]}

        Explain in simple {language}.
        IMPORTANT:
        If Tamil is selected, respond entirely in Tamil script.
        Do not use English words or English headings.
        Do not use Romanized Tamil.
        Use simple, natural and understandable Tamil.

        If English is selected, respond entirely in English.

        Adjust the instructions according to the selected level.
    
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[prompt, image]
        )

        print("\nAI RESPONSE")
        print(response.text)

        with open("output.txt", "w", encoding="utf-8") as file:
          file.write(response.text or "")

    except Exception as e:
        print("Error:", e)

    again = input("\nContinue? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you!")
        break

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")
    exit()

client = Groq(api_key=api_key)

print("\n====================================")
print("     GENAI CAPTION GENERATOR")
print("====================================")

while True:

    topic = input("\nEnter your topic (or type quit): ").strip()

    if topic.lower() == "quit":
        print("\nThank you for using Caption Generator!")
        break

    if not topic:
        print("Please enter a valid topic.")
        continue

    tone = input(
        "Choose a tone (professional/funny/casual): "
    ).strip().lower()

    if tone not in ["professional", "funny", "casual"]:
        print("Invalid tone! Please choose professional, funny, or casual.")
        continue

    prompt = f"""
    Generate exactly 3 short and creative social media captions
    about: {topic}

    Use this tone: {tone}

    Requirements:
    1. Each caption should be 1–2 sentences.
    2. Follow the selected tone carefully.
    3. Add suitable emojis.
    4. Do not include extra headings or explanations.
    5. Number the captions from 1 to 3.
    """

    try:
        print("\nGenerating captions... Please wait.")

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            timeout=30
        )

        print("\n========== YOUR CAPTIONS ==========")
        print(response.choices[0].message.content)
        print("===================================")

    except Exception as e:
        print("\nOops! Something went wrong.")
        print("Error details:", e)

print("\nProgram closed.")


import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables
load_dotenv()

# 2. Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")
    exit()

# 3. Connect to Groq
client = Groq(api_key=api_key)

print("\n====================================")
print("     GENAI CAPTION GENERATOR")
print("====================================")

# 4. Continuous loop
while True:

    # Get topic from user
    topic = input("\nEnter your topic (or type quit): ").strip()

    # Exit condition
    if topic.lower() == "quit":
        print("\nThank you for using Caption Generator!")
        break

    if not topic:
        print("Please enter a valid topic.")
        continue

    # Get tone from user
    tone = input(
        "Choose a tone (professional/funny/casual): "
    ).strip().lower()

    # Validate tone
    if tone not in ["professional", "funny", "casual"]:
        print("Invalid tone! Please choose professional, funny, or casual.")
        continue

    # 5. Create AI prompt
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

    # 6. Send request to AI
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

        # 7. Display AI response
        print("\n========== YOUR CAPTIONS ==========")
        print(response.choices[0].message.content)
        print("===================================")

    except Exception as e:
        print("\nOops! Something went wrong.")
        print("Error details:", e)

# 8. Program termination
print("\nProgram closed.")

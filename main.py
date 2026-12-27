import os

from groq import Groq
from dotenv import load_dotenv

import prompts
import content_calendar
from history import ContentHistory

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")
    exit()

client = Groq(api_key=api_key)

# Initialize history
content_history = ContentHistory()

# Store the last successful request
last_request = None


def generate_content(prompt):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": prompts.SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            timeout=30
        )

        return response.choices[0].message.content

    except Exception as e:
        print("Something went wrong:", e)
        return None


# Main program
print("\n====================================")
print("          CONTENTFORGE")
print("====================================")

while True:
    print("\n1. Caption")
    print("2. Tweet")
    print("3. Blog Outline")
    print("4. View History")
    print("5. Regenerate Last Content")
    print("6. Generate Weekly Calendar")
    print("7. View Calendar")
    print("8. Quit")

    choice = input("\nChoose an option: ").strip()

    # Quit
    if choice == "8":
        content_history.save_history()
        print("Thank you for using ContentForge!")
        break

    # View history
    if choice == "4":
        content_history.view_history()
        continue

    # Regenerate last content
    if choice == "5":

        if last_request is None:
            print("No previous content available to regenerate.")
            continue

        modified_prompt = (
            last_request["prompt"]
            + "\nMake the content shorter, more engaging "
              "and slightly different from the previous output."
        )

        print("\nRegenerating content...")

        result = generate_content(modified_prompt)

        if result:
            print("\n========== REGENERATED CONTENT ==========")
            print(result)
            print("=========================================")

            content_history.add_content(
                last_request["type"] + " (Regenerated)",
                last_request["topic"],
                result
            )

        continue
    
    # Generate Weekly Calendar
    if choice == "6":

        days = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]

        print("\nEnter 7 topics separated by commas.")

        topic_input = input("Topics: ").strip()

        topics = [
            topic.strip()
            for topic in topic_input.split(",")
            if topic.strip()
        ]

        if len(topics) != 7:
            print("Please enter exactly 7 topics.")
            continue

        try:
            calendar = content_calendar.generate_calendar(
                client, topics, days
            )

            content_calendar.save_calendar(calendar)

        except Exception as e:
            print("Calendar generation failed:", e)

        continue

    # View Weekly Calendar
    if choice == "7":
        content_calendar.view_calendar()
        continue

    # Validate choice
    if choice not in ["1", "2", "3","6","7"]:
        print("Invalid choice. Try again.")
        continue

    # Get topic
    topic = input("\nEnter your topic: ").strip()

    if not topic:
        print("Please enter a valid topic.")
        continue

    # Generate prompt based on choice
    if choice == "1":

        tone = input(
            "Choose tone (professional/funny/casual): "
        ).strip().lower()

        if tone not in ["professional", "funny", "casual"]:
            print("Invalid tone!")
            continue

        prompt = prompts.caption(topic, tone)
        content_type = "Caption"

    elif choice == "2":

        prompt = prompts.tweet(topic, use_examples=True)
        content_type = "Tweet"

    elif choice == "3":

        prompt = prompts.blog_outline(topic)
        content_type = "Blog Outline"

    # Save the last request for regeneration
    last_request = {
        "prompt": prompt,
        "type": content_type,
        "topic": topic
    }

    # Generate content
    print("\nGenerating content... Please wait.")

    result = generate_content(prompt)

    if result:
        print(f"\n========== {content_type.upper()} ==========")
        print(result)
        print("====================================")

        # Add generated content to history
        content_history.add_content(
            content_type,
            topic,
            result
        )

print("\nProgram closed.")

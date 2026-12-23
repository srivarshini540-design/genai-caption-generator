
import json
import prompts

# Required fields for every calendar item
REQUIRED_FIELDS = [
    "day",
    "type",
    "topic",
    "text",
    "hashtags"
]


def parse_and_validate(response_text):

    # Remove markdown code fences if present
    response_text = response_text.strip()

    if response_text.startswith("```"):
        response_text = response_text.split("\n", 1)[1]
        response_text = response_text.rsplit("```", 1)[0].strip()

    # Convert JSON text into Python objects
    try:
        calendar = json.loads(response_text)

    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format: {e}")

    # Check whether output is a list
    if not isinstance(calendar, list):
        raise ValueError("Calendar must be a JSON array.")

    # Validate every calendar item
    for index, item in enumerate(calendar):

        if not isinstance(item, dict):
            raise ValueError(f"Item {index + 1} must be a JSON object.")

        for field in REQUIRED_FIELDS:

            if field not in item:
                raise ValueError(
                    f"Item {index + 1} is missing required field: {field}"
                )

        if not isinstance(item["hashtags"], list):
            raise ValueError(
                f"Item {index + 1}: hashtags must be a list."
            )

        if not all(isinstance(tag, str) for tag in item["hashtags"]):
            raise ValueError(
                f"Item {index + 1}: every hashtag must be a string."
            )

    return calendar

def generate_calendar(client, topics, days):

    # Create the initial prompt
    prompt = prompts.calendar_prompt(topics, days)

    # Allow 1 initial attempt + 2 retries
    for attempt in range(3):

        print(f"\nGenerating calendar... Attempt {attempt + 1}/3")

        # Send request to Groq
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

        response_text = response.choices[0].message.content

        try:
            # Parse and validate the AI response
            calendar = parse_and_validate(response_text)

            # Check number of generated items
            if len(calendar) != len(days):
                raise ValueError(
                    f"Expected {len(days)} items, "
                    f"but received {len(calendar)}."
                )

            print("Calendar generated successfully!")
            return calendar

        except ValueError as e:

            print("Invalid response:", e)

            if attempt < 2:

                print("Asking AI to correct its response...")

                prompt = f"""
                Your previous response was not valid according
                to the required JSON format.

                Error: {e}

                Previous response:
                {response_text}

                Please fix the errors and return only valid JSON.
                Follow the original requirements:
                {prompts.calendar_prompt(topics, days)}
                """

    raise ValueError(
        "Failed to generate a valid calendar after 3 attempts."
    )

    
def save_calendar(calendar, filename="calendar.json"):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(calendar, file, indent=4, ensure_ascii=False)

    print(f"Calendar saved successfully to {filename}!")

def load_calendar(filename="calendar.json"):

    try:
        with open(filename, "r", encoding="utf-8") as file:

            calendar = json.load(file)

        # Validate the loaded calendar too
        calendar = parse_and_validate(json.dumps(calendar))

        print("Calendar loaded successfully!")
        return calendar

    except FileNotFoundError:
        print("No saved calendar found!")
        return None

    except (json.JSONDecodeError, ValueError) as e:
        print("Could not load calendar:", e)
        return None

def view_calendar():

    calendar = load_calendar()

    if not calendar:
        return

    print("\n" + "=" * 70)
    print("                 CONTENTFORGE WEEKLY CALENDAR")
    print("=" * 70)

    for item in calendar:

        print(f"\nDay      : {item['day']}")
        print(f"Type     : {item['type']}")
        print(f"Topic    : {item['topic']}")
        print(f"Caption  : {item['text']}")
        print(f"Hashtags : {' '.join(item['hashtags'])}")

        print("-" * 70)


if __name__ == "__main__":

    sample_json = """
    [
        {
            "day": "Monday",
            "type": "caption",
            "topic": "Robotics",
            "text": "Robots are shaping our future!",
            "hashtags": ["#Robotics", "#AI"]
        }
    ]
    """

    result = parse_and_validate(sample_json)

    print("JSON validation successful!")
    print(result)

    print("\nTesting invalid JSON...")

    try:
        parse_and_validate('{"day": "Monday"')

    except ValueError as e:
        print("Error caught:", e)

    print("\nTesting missing field...")

    try:
        bad_json = """
        [
            {
                "day": "Monday",
                "type": "caption",
                "topic": "Robotics",
                "hashtags": ["#AI"]
            }
        ]
        """

        parse_and_validate(bad_json)

    except ValueError as e:
        print("Error caught:", e)

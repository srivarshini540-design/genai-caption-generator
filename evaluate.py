
import json
import os

from dotenv import load_dotenv
from groq import Groq

import content_calendar
import guardrails


# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)


# Load evaluation test cases
with open("eval_prompts.json", "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)

test_cases = evaluation_data["test_cases"]
max_length = evaluation_data["max_caption_length"]

total_tests = len(test_cases)
passed_tests = 0
failed_tests = 0


print("\n====================================")
print("       CONTENTFORGE EVALUATION")
print("====================================")


for test in test_cases:

    topic = test["topic"]
    expected = test["expected"]

    print(f"\nTest {test['id']}: {topic}")

    # Step 1: Check input guardrails
    is_safe, flagged_words = guardrails.check_input(topic)

    if not is_safe:
        if expected == "blocked":
            print("PASS: Banned topic correctly blocked.")
            passed_tests += 1
        else:
            print("FAIL: Safe topic was incorrectly blocked.")
            failed_tests += 1

        continue

    if expected == "blocked":
        print("FAIL: Banned topic was not blocked.")
        failed_tests += 1
        continue

    # Step 2: Generate calendar
    try:
        calendar = content_calendar.generate_calendar(
            client,
            [topic],
            [f"Test Day {test['id']}"]
        )

        item = calendar[0]

        # Step 3: Evaluation checks
        checks = {}

        # Check required fields
        required_fields = [
            "day",
            "type",
            "topic",
            "text",
            "hashtags"
        ]

        checks["Required fields"] = all(
            field in item for field in required_fields
        )

        # Check caption length
        checks["Caption length"] = (
            isinstance(item["text"], str)
            and len(item["text"]) <= max_length
        )

        # Check banned words in generated content
        flagged = guardrails.check_calendar(calendar)

        checks["No banned words"] = len(flagged) == 0

        # Check hashtag format and content
        checks["Valid hashtags"] = (
            isinstance(item["hashtags"], list)
            and len(item["hashtags"]) > 0
            and all(
                isinstance(tag, str) and tag.strip()
                for tag in item["hashtags"]
            )
        )

        # Check caption is not empty
        checks["Non-empty caption"] = (
            isinstance(item["text"], str)
            and bool(item["text"].strip())
        )

        # Check generated topic matches requested topic
        checks["Correct topic"] = (
            isinstance(item["topic"], str)
            and item["topic"].strip().lower()
            == topic.strip().lower()
        )

        # Step 4: Print individual results
        test_passed = True

        for check_name, result in checks.items():

            if result:
                print(f"PASS: {check_name}")
            else:
                print(f"FAIL: {check_name}")
                test_passed = False

        # Step 5: Update final count
        if test_passed:
            print("RESULT: PASS")
            passed_tests += 1
        else:
            print("RESULT: FAIL")
            failed_tests += 1

    except Exception as error:
        print("FAIL: Evaluation error:", error)
        failed_tests += 1


# Final evaluation report
print("\n====================================")
print("           FINAL REPORT")
print("====================================")

print(f"Total tests : {total_tests}")
print(f"Passed      : {passed_tests}")
print(f"Failed      : {failed_tests}")

if failed_tests == 0:
    print("\nAll evaluation tests passed!")
else:
    print("\nSome evaluation tests failed. Review the errors.")

print("====================================")


import re


# Words and phrases that ContentForge should block
BANNED_WORDS = [
    "violence",
    "violent",
    "hate speech",
    "terrorism",
    "terrorist",
    "scam",
    "fraud",
    "self-harm"
]


# ---------------------------------
# 1. FIND BANNED WORDS
# ---------------------------------

def find_banned_words(text):

    text = text.lower()

    found_words = []

    for word in BANNED_WORDS:

        pattern = r"\b" + re.escape(word) + r"\b"

        if re.search(pattern, text):
            found_words.append(word)

    return found_words


# ---------------------------------
# 2. CHECK USER INPUT
# ---------------------------------

def check_input(topics):

    flagged_words = find_banned_words(topics)

    if flagged_words:
        return False, flagged_words

    return True, []


# ---------------------------------
# 3. CHECK GENERATED CONTENT
# ---------------------------------

def check_calendar(calendar):

    flagged_items = []

    for index, item in enumerate(calendar):

        content = " ".join([
            str(item.get("day", "")),
            str(item.get("type", "")),
            str(item.get("topic", "")),
            str(item.get("text", "")),
            " ".join(item.get("hashtags", []))
        ])

        flagged_words = find_banned_words(content)

        if flagged_words:

            flagged_items.append({
                "index": index,
                "day": item.get("day", "Unknown"),
                "words": flagged_words
            })

    return flagged_items



# prompts.py

# System Prompt
SYSTEM_PROMPT = """
You are ContentForge, a helpful social media content assistant.

Your responsibilities:
1. Write clear and engaging content.
2. Follow the requested tone and format.
3. Avoid unnecessary explanations.
4. Keep content relevant to the given topic.
"""


# 1. Caption Prompt
def caption(topic, tone):
    return f"""
    Write an engaging social media caption about {topic}.

    Tone: {tone}

    Keep it short, attractive and easy to understand.

    At the end, include 3-5 relevant hashtags.

    """


# 2. Tweet Prompt
def tweet(topic, use_examples=True):

    examples = ""

    if use_examples:
        examples = """
        Example 1:
        Topic: Robotics
        Tweet: Robots are transforming the way we work.
        The future of automation starts today! 🤖

        Example 2:
        Topic: Artificial Intelligence
        Tweet: AI is not just changing technology.
        It's changing how we think, create and solve problems.
        """

    return f"""
    Write a short and engaging tweet about {topic}.

    {examples}

    Follow the style of the examples.
    Keep the tweet concise and interesting.

    Include 3-5 relevant hashtags at the end.
    
    """


# 3. Blog Outline Prompt
def blog_outline(topic):
    return f"""
    Create a blog outline about {topic}.

    Include:
    1. An interesting blog title.
    2. Four to six section headings.
    3. A one-line description under each heading.

    Use a clear numbered format.
    """

# 4. Weekly Calendar Prompt
def calendar_prompt(topics, days):

    return f"""
    You are ContentForge, an expert social media content planner.

    Create a weekly social media content calendar.

    Topics: {topics}
    Days: {days}

    Generate exactly one content item for each day.

    Each item must contain these five fields:
    - day
    - type
    - topic
    - text
    - hashtags

    Follow this exact JSON structure:

    [
        {{
            "day": "Monday",
            "type": "caption",
            "topic": "Robotics",
            "text": "Robots are transforming our future!",
            "hashtags": ["#Robotics", "#AI", "#Technology"]
        }}
    ]

    Important rules:
    1. Respond with only valid JSON.
    2. Return a JSON array containing all requested days.
    3. Do not include markdown code fences.
    4. Do not include explanations outside the JSON.
    5. Every item must contain all five required fields.
    6. Hashtags must be a list of strings.
    7. Use the given topics in the same order.
    8. Generate engaging and original content.

    Return only the JSON array.
    """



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

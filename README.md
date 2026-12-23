# ContentForge – AI-Powered Content Generator

## About the Project

ContentForge is a Python-based AI content generation application that uses the Groq API and GPT-OSS-120B model to generate engaging social media content.

It allows users to create captions, tweets, and blog outlines based on their topics and preferred tone.

The application also supports content history, regeneration, structured JSON output, and automatic error handling.

## Features

- **Caption Generation:** Generate captions with professional, funny, or casual tones.
- **Tweet Generation:** Generate short and engaging tweets using few-shot prompting.
- **Blog Outline Generation:** Create blog titles and structured outlines with section descriptions.
- **Few-Shot Prompting:** Use example-based prompting to improve output consistency.
- **Content History:** View previously generated content.
- **Regenerate Content:** Modify and regenerate the previous request.
- **Hashtag Generation:** Generate relevant hashtags for captions and tweets.
- **Weekly Content Calendar:** Generate a 7-day content calendar based on user-provided topics.
- **Structured JSON Output:** Generate and store calendar data in a structured JSON format.
- **JSON Validation:** Validate AI-generated responses before saving them.
- **Automatic Retry Mechanism:** Retry generation up to 3 attempts when the AI returns invalid JSON.
- **Data Persistence:** Save and load content history and weekly calendars using JSON files.

## Technologies Used

- Python
- Groq API
- GPT-OSS-120B model
- JSON
- python-dotenv

## Project Structure

```text
genai-caption-generator/
│
├── main.py
├── prompts.py
├── history.py
├── content_calendar.py
├── test_retry.py
├── history.json
├── calendar.json
├── requirements.txt
├── README.md
├── .gitignore
└── .env (local file – not uploaded to GitHub)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd genai-caption-generator
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project directory:

```text
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
py main.py
```

## Application Menu

1. Generate Caption
2. Generate Tweet
3. Generate Blog Outline
4. View History
5. Regenerate Last Content
6. Generate Weekly Calendar
7. View Calendar
8. Quit

## Testing the Retry Mechanism

Run the retry test using:

```bash
py test_retry.py
```

The test simulates an invalid JSON response followed by a valid response.

It verifies that:

- Invalid JSON is detected.
- The error is handled without crashing.
- The application retries generation.
- Valid JSON is accepted.
- The weekly calendar contains 7 posts.

## Learning Outcomes

Through this project, I explored:

- Python functions, classes, and modules.
- Generative AI and prompt engineering.
- Few-shot prompting.
- API integration with Groq.
- JSON parsing and validation.
- Structured AI outputs.
- Exception handling and automatic retries.
- JSON-based data persistence.
- Building an interactive command-line application.

## Author

Developed as part of a Generative AI Internship – Week 3.
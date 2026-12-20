# ContentForge – AI-Powered Content Generator

## About the Project

ContentForge is a Python-based AI content generation application that uses the Groq API to generate engaging social media content.

It allows users to create captions, tweets, and blog outlines based on their topics and preferred tone.

The application also supports content history, regeneration, and JSON-based data storage.

## Features

- **Caption Generation:** Generate captions with professional, funny, or casual tones.
- **Tweet Generation:** Generate short and engaging tweets using few-shot prompting.
- **Blog Outline Generation:** Create blog titles and structured outlines with section descriptions.
- **Few-Shot Prompting:** Use example-based prompting to improve output consistency.
- **Content History:** View previously generated content.
- **Regenerate Content:** Modify and regenerate the previous request.
- **JSON Storage:** Save and load content history using `history.json`.
- **Hashtag Generation:** Generate relevant hashtags for captions and tweets.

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
├── history.json
├── .env
├── .gitignore
├── requirements.txt
└── README.md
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

1. Caption
2. Tweet
3. Blog Outline
4. View History
5. Regenerate Last Content
6. Quit

## Learning Outcomes

Through this project, I explored:

- Python functions, classes, and modules.
- Generative AI and prompt engineering.
- Few-shot prompting.
- API integration with Groq.
- JSON-based data persistence.
- Building an interactive command-line application.

## Author

Developed as part of a Generative AI Internship – Week 2.

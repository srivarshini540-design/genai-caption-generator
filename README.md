# GenAI Social Media Caption Generator 🤖

A Python-based Generative AI application that creates three creative social media captions based on a user-provided topic and selected writing tone.

## Features

- Generates exactly 3 social media captions per request.
- Supports three tones: Professional, Funny, and Casual.
- Accepts user-provided topics.
- Allows repeated caption generation without restarting the application.
- Validates user input.
- Handles API errors gracefully.
- Uses environment variables to protect API credentials.

## Technologies Used

- Python
- Groq API
- Large Language Model (LLM): `openai/gpt-oss-120b`
- Groq Python SDK
- python-dotenv

## Project Structure

```text
genai-caption-generator/
│
├── main.py
├── .env
├── .gitignore
├── README.md
└── .venv/
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd genai-caption-generator
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the virtual environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install groq python-dotenv
```

### 5. Configure the API key

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own Groq API key.

### 6. Run the application

```bash
py main.py
```

## How to Use

1. Enter a topic.
2. Select a tone: `professional`, `funny`, or `casual`.
3. Receive three AI-generated captions.
4. Enter another topic to generate more captions.
5. Type `quit` to exit.

## Example

**Topic:** My first robotics project

**Tone:** Professional

The application generates three short captions tailored to the selected topic and tone.

## Security

API credentials are stored in a local `.env` file. The `.env` file and virtual environment are excluded from version control through `.gitignore`.

**Never upload your API key to GitHub.**

## Future Improvements

- Add more caption tones and languages.
- Support different social media platforms.
- Add a graphical user interface.
- Allow users to save their favourite captions.

## Author

Developed as a Generative AI internship project.
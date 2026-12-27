
# ContentForge – AI-Powered Social Media Content Generator

ContentForge is an AI-powered application that helps users generate, manage, and organize social media content.

It uses the Groq API and Streamlit to generate captions and weekly content calendars based on user-provided topics.

## Features

### 1. AI Content Generation
- Generate social media captions.
- Generate tweets.
- Generate blog outlines.
- Generate weekly content calendars.

### 2. Interactive Dashboard
- Built using Streamlit.
- Simple and user-friendly interface.
- Enter topics and select the number of days.
- View generated content in an editable table.

### 3. Content Regeneration
- Regenerate content for an individual day.
- Preserve the selected day, content type, and topic.
- Generate fresh captions and hashtags.

### 4. Guardrails
- Block restricted topics before AI generation.
- Scan generated content for banned words.
- Prevent unsafe edited content from being saved or downloaded.

### 5. Content Management
- Edit generated content before saving.
- Save calendars as JSON.
- Download the final calendar.

### 6. Evaluation System
- Automated evaluation using `evaluate.py`.
- Checks required fields.
- Checks caption length.
- Checks banned words.
- Validates hashtags.
- Checks for empty captions.
- Verifies topic preservation.

## Technologies Used

- Python
- Streamlit
- Groq API
- Large Language Models
- JSON
- Pandas
- Python-dotenv

## Project Structure

```text
genai-caption-generator/
│
├── app.py
├── main.py
├── prompts.py
├── content_calendar.py
├── guardrails.py
├── evaluate.py
├── eval_prompts.json
├── history.py
├── calendar.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/srivarshini540-design/genai-caption-generator.git
```

### 2. Navigate to the project folder

```bash
cd genai-caption-generator
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project directory.

Add your API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Do not upload your API key to GitHub.

## Run the Application

Start the Streamlit dashboard:

```bash
streamlit run app.py
```

To run the terminal version:

```bash
py main.py
```

## Run Evaluation Tests

Execute:

```bash
py evaluate.py
```

The evaluation system tests content generation and guardrail functionality using predefined test cases.

## Evaluation Results

Latest evaluation:

- Total test cases: 8
- Passed: 8
- Failed: 0

All evaluation tests passed successfully.

## Future Improvements

- Brand voice customization.
- More advanced content moderation.
- Social media platform integration.
- Automatic content scheduling.
- Support for additional content formats.

## Author

Sri Varshini S A

B.Tech – Robotics and Artificial Intelligence

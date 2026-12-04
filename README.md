# CHATBOT_1
# OpenAI API – Application

## Project Description
This is a beginner-level project that demonstrates how to integrate the OpenAI API with Python using the OpenAI Python SDK.

The application sends a prompt to an OpenAI model and receives an AI-generated response.

## Technologies Used
- Python
- OpenAI API
- OpenAI Python SDK
- python-dotenv

## Project Structure

```text
OpenAI-API/
│
├── .env
├── .gitignore
├── main.py
└── README.md
```

## Installation

**Step 1: Install Required Libraries**

```bash
pip install openai python-dotenv
```

**Step 2: Configure API Key**

Create a `.env` file in your project folder.

```env
OPENAI_API_KEY=your_api_key_here
```

Note: Never upload your API key or `.env` file to GitHub.

**Step 3: Python Code**

```python
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load variables from .env
load_dotenv()

# Create OpenAI client using the API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.responses.create(
    model="gpt-5-mini",
    input="Explain artificial intelligence to a beginner in 5 sentences."
)

print(response.output_text)
```

## Code Explanation

| Code | Description |
|---|---|
| `from openai import OpenAI` | Imports the OpenAI client. |
| `from dotenv import load_dotenv` | Imports the function to load environment variables. |
| `import os` | Imports Python's operating system module. |
| `load_dotenv()` | Loads variables from the `.env` file. |
| `OpenAI(api_key=...)` | Creates an OpenAI client using the API key. |
| `client.responses.create()` | Sends a prompt to the OpenAI API. |
| `model="gpt-5-mini"` | Specifies the AI model to use. |
| `input="..."` | Provides the prompt to the model. |
| `response.output_text` | Extracts the generated text response. |

## How It Works

1. Load the API key from the `.env` file.
2. Initialize the OpenAI client.
3. Send a prompt to the OpenAI model.
4. The model processes the prompt.
5. Receive and print the AI-generated response.

## Run the Application

```bash
python main.py
```

## Expected Output

The application generates a five-sentence beginner-friendly explanation of Artificial Intelligence.

## Key Learning Outcomes

- Understanding OpenAI API integration.
- Using the OpenAI Python SDK.
- Managing API keys using environment variables.
- Sending prompts to an AI model.
- Extracting responses from the OpenAI API.

## Future Improvements

- Accept user input dynamically.
- Build a simple AI chatbot.
- Explore prompt engineering.
- Experiment with different OpenAI models.

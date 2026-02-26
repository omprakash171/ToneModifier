# ToneModifier

A Python application that uses Google's Gemini AI to modify the tone of text. This tool can transform text into different tones such as formal, casual, professional, friendly, and more.

## Features

- Text tone modification using Google Gemini 2.5 Flash
- Easy-to-use Python function interface
- Environment-based API key management for security

## Prerequisites

- Python 3.7 or higher
- Google Gemini API key

## Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
cd ToneModifier
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:
   - On Windows (PowerShell):
     ```powershell
     venv\Scripts\Activate.ps1
     ```
   - On Windows (Git Bash):
     ```bash
     source venv/Scripts/activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root and add your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```

## Usage

### Basic Usage

Run the application:

```bash
python app.py
```

### Using the modify_tone function

```python
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def modify_tone(user_prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt
    )
    return response

# Example usage
output = modify_tone("Translate its tone to formal: 'Knowledge is power.'")
print(output.text)
```

### Example Prompts

- `"Translate its tone to formal: 'Hey, what's up?'"`
- `"Make this casual: 'I would like to request your assistance.'"`
- `"Convert to professional: 'This is awesome!'"`
- `"Make it friendly: 'Your request has been denied.'"`

## Project Structure

```
ToneModifier/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked by git)
├── .gitignore         # Git ignore rules
└── README.md          # Documentation
```

## Dependencies

- `google-genai` - Google Gemini AI SDK
- `python-dotenv` - Environment variable management

## Getting a Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Create a new API key
4. Copy the key and add it to your `.env` file

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Notes

- Keep your `.env` file secure and never commit it to version control
- The `.gitignore` file is configured to exclude sensitive files automatically
- Make sure to activate the virtual environment before running the application

# Invoice Extractor (Gemini Image Demo)

A small Streamlit app demonstrating image-based Q&A using Google Generative AI (Gemini) for invoice understanding. Upload an invoice image, type a question, and the app shows the image alongside your question and the model's response in a styled UI.

**Features**
- Upload image (JPG/PNG)
- Ask invoice-related questions
- Displays image on the left and question/answer on the right
- Purple modern theme with high-contrast readable cards

## Prerequisites
- Python 3.10+ installed
- A Google API key or Application Default Credentials with access to the Generative AI API
- `pip` and virtual environment tools (recommended)

## Setup
1. Create and activate a virtual environment (optional but recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Configure credentials (one of these):
- Set an API key in `.env` or environment variable `GOOGLE_API_KEY`.
- Or set `GOOGLE_APPLICATION_CREDENTIALS` to the path of a service-account JSON file.
- Or run `gcloud auth application-default login` to provide Application Default Credentials.

Example `.env` (create at project root):

```
GOOGLE_API_KEY=YOUR_API_KEY_HERE
# or
#GOOGLE_APPLICATION_CREDENTIALS=C:\path\to\service-account.json
```

> Important: Do NOT commit credentials or service-account JSON files to version control.

## Run
Start the Streamlit app:

```powershell
streamlit run vision.py
```

Open the URL shown in the terminal (usually http://localhost:8501).

## Troubleshooting
- If you see a DefaultCredentialsError: ensure `GOOGLE_API_KEY` or `GOOGLE_APPLICATION_CREDENTIALS` is set and valid.
- If you get a 404 about a model (e.g., `models/gemini-pro-vision is not found`), run the app to list available models or check the Generative AI docs for the correct model name for image generation/vision.

## Notes
- The app intentionally avoids showing credential warnings in the UI. Credential errors are printed to the console for debugging.
- The UI uses a modern purple gradient theme and presents results in a two-column layout for readability.

## License
This project is provided as-is for demonstration purposes.

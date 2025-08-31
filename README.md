# Startup Logo Generator (GenAI)

A web app for generating startup logos using GenAI (DALL·E, Stable Diffusion, etc.) with a modern HTML/CSS frontend and Python Flask backend.

## Features
- User form: Company Name, Industry, Style, Color Palette
- Multiple logo variations (PNG, transparent background)
- Responsive gallery grid, download logos
- Loading spinner during generation
- Secure API keys with `.env` and `python-dotenv`

## Project Structure
```
├── app.py            # Flask backend
├── .env              # API keys and secrets
├── static/           # CSS, JS, images
│   ├── style.css
│   └── script.js
├── templates/        # HTML templates
│   └── index.html
└── README.md
```

## Setup
1. Clone the repo and install dependencies:
   ```sh
   pip install flask python-dotenv requests
   ```
2. Add your GenAI API key and endpoint to `.env`:
   ```env
   GENAI_API_KEY=your_genai_api_key_here
   GENAI_API_URL=https://api.openai.com/v1/images/generations
   ```
3. Run the app:
   ```sh
   python app.py
   ```
4. Open `http://localhost:5000` in your browser.

## Deployment
- **Render**: Add build/run commands, set environment variables in dashboard.
- **Vercel**: Use Vercel's Python support or deploy as a serverless function.
- **Hugging Face Spaces**: Use the Flask template, set secrets in the UI.

## Notes
- For production, use HTTPS and never expose API keys in frontend code.
- You can swap GenAI providers by updating the API endpoint and payload in `app.py`.
- UI is fully responsive and modern (CSS Grid/Flexbox).

import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
import google.genai as genai

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Validate API configuration
if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_genai_api_key_here':
    print("WARNING: GEMINI_API_KEY not set in .env file")

app = Flask(__name__)

INDUSTRIES = [
    'Technology', 'Finance', 'Healthcare', 'Education', 'Retail', 'Food & Beverage', 'Real Estate', 'Travel', 'Entertainment', 'Other'
]
STYLES = [
    'Minimalist', 'Modern', 'Playful', 'Corporate', 'Futuristic', 'Classic', 'Elegant', 'Bold', 'Friendly', 'Techy'
]

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', industries=INDUSTRIES, styles=STYLES)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.form
    company = data.get('company')
    industry = data.get('industry')
    style = data.get('style')
    color = data.get('color')
    if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_genai_api_key_here':
        return jsonify({'error': 'Please set your GEMINI_API_KEY in the .env file'}), 500

    prompt = f"Logo for a {style.lower()} {industry.lower()} startup called '{company}' with color palette {color}. Transparent background."

    try:
        import mimetypes
        from google.genai import types
        client = genai.Client(api_key=GEMINI_API_KEY)
        model = "gemini-2.0-flash-preview-image-generation"
        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=prompt),
                ],
            ),
        ]
        generate_content_config = types.GenerateContentConfig(
            response_modalities=["IMAGE", "TEXT"],
        )
        images = []
        file_index = 0
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
        ):
            if (
                chunk.candidates is None
                or chunk.candidates[0].content is None
                or chunk.candidates[0].content.parts is None
            ):
                continue
            part = chunk.candidates[0].content.parts[0]
            if hasattr(part, 'inline_data') and part.inline_data and part.inline_data.data:
                file_extension = mimetypes.guess_extension(part.inline_data.mime_type) or '.jpg'
                filename = f"logo_{file_index}{file_extension}"
                filepath = os.path.join('static', filename)
                with open(filepath, "wb") as f:
                    f.write(part.inline_data.data)
                images.append(f"/static/{filename}")
                file_index += 1
        if not images:
            return jsonify({'error': 'No logos were generated'}), 500
        return jsonify({'images': images})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)

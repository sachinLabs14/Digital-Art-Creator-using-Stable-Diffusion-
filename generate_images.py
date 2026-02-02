# app.py
# Simple frontend + backend for Stability AI image generation

import os
import base64
import requests
from io import BytesIO
from PIL import Image
from flask import Flask, request, render_template_string, send_file
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("STABILITY_API_KEY")
if not API_KEY:
    raise RuntimeError("STABILITY_API_KEY not set in .env")

API_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Accept": "application/json"
}

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Image Generator</title>
    <style>
        body { font-family: Arial; background: #0f172a; color: #e5e7eb; display: flex; justify-content: center; }
        .box { margin-top: 40px; background: #020617; padding: 20px; border-radius: 12px; width: 420px; }
        textarea { width: 100%; height: 80px; border-radius: 8px; padding: 10px; }
        button { margin-top: 10px; width: 100%; padding: 10px; border-radius: 8px; background: #6366f1; color: white; border: none; }
        img { margin-top: 20px; width: 100%; border-radius: 12px; }
    </style>
</head>
<body>
    <div class="box">
        <h2>Stability AI Image Generator</h2>
        <form method="POST">
            <textarea name="prompt" placeholder="Enter your prompt...">{{prompt}}</textarea>
            <button type="submit">Generate</button>
        </form>
        {% if image %}
            <img src="/image" />
        {% endif %}
    </div>
</body>
</html>
"""

last_image = None

@app.route('/', methods=['GET', 'POST'])
def index():
    global last_image
    prompt = ""
    if request.method == 'POST':
        prompt = request.form['prompt']

        response = requests.post(
            API_URL,
            headers=HEADERS,
            files={"none": ''},
            data={
                "prompt": prompt,
                "negative_prompt": "blurry, low quality, distorted, watermark",
                "cfg_scale": 8,
                "steps": 40,
                "output_format": "png"
            }
        )

        if response.status_code == 200:
            img_base64 = response.json()["image"]
            last_image = base64.b64decode(img_base64)

    return render_template_string(HTML, image=last_image is not None, prompt=prompt)

@app.route('/image')
def image():
    return send_file(BytesIO(last_image), mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)

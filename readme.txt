# Digital Art Creator using Stable Diffusion

## Project Flow
1. **User Input**: The user enters a text prompt into the web interface.
2. **Backend Processing**: The Flask server receives the prompt and sends a request to the Stability AI API.
3. **Image Generation**: Stability AI generates an image based on the prompt using the Stable Diffusion model.
4. **Display**: The generated image is decoded from base64 and displayed back to the user on the web page.

## Technologies Used
- **Python**: Core programming language.
- **Flask**: Web framework for the frontend and backend.
- **Stability AI API**: For image generation.
- **Pillow (PIL)**: For image handling.
- **python-dotenv**: For managing environment variables.

## User Information
- **Developer**: Sachin (sachinLabs14)
- **Token Usage**: Requires a valid Stability AI API key in a `.env` file.
- **GitHub Repository**: [Digital Art Creator](https://github.com/sachinLabs14/Digital-Art-Creator-using-Stable-Diffusion-)

## Setup Instructions
1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file with `STABILITY_API_KEY=your_api_key_here`
3. Run the application: `python generate_images.py`
4. Open your browser at `http://127.0.0.1:5000`

import base64
import os
import io
from fastapi import FastAPI, File, UploadFile, Query, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
import requests
from dotenv import load_dotenv
from pydantic import BaseModel

# Load environment variables from a .env file
load_dotenv()
app = FastAPI()

# This middleware allows your React frontend (running on a different port)
# to make requests to this backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; in production, restrict to your frontend's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")
if not STABILITY_API_KEY:
    raise ValueError("STABILITY_API_KEY environment variable not found. Please create a .env file.")

# --- Endpoint 1: Image-to-3D ---
@app.post("/generate3d")
async def generate_3d(
    # Expects a file in a form field named "image"
    uploaded_file: UploadFile = File(..., alias="image"),
):
    """
    Accepts an image file and generates a 3D model via Stability AI.
    """
    try:
        image_bytes = await uploaded_file.read()
        files = {"image": (uploaded_file.filename, image_bytes, uploaded_file.content_type)}
        headers = {
            "Authorization": f"Bearer {STABILITY_API_KEY}",
            "Accept": "model/gltf-binary"
        }

        response = requests.post(
            "https://api.stability.ai/v2beta/3d/stable-fast-3d",
            headers=headers,
            files=files,
        )

        if response.status_code == 200:
            return StreamingResponse(
                io.BytesIO(response.content),
                media_type="model/gltf-binary",
                headers={"Content-Disposition": f"attachment; filename=generated.glb"}
            )
        else:
            return JSONResponse(
                status_code=response.status_code,
                content={"error": f"Stability AI Error: {response.text}"}
            )
            
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error", "details": str(e)}
        )

# --- Pydantic model for the new endpoint's request body ---
# This ensures the frontend sends a JSON with a 'prompt' key
class TextPrompt(BaseModel):
    prompt: str

# --- Endpoint 2: Text-to-Image ---
@app.post("/generate-image")
async def generate_image(text_prompt: TextPrompt):
    """
    Accepts a text prompt and generates a 2D image using Stability AI Ultra.
    """
    try:
        prompt = text_prompt.prompt
        if not prompt:
            return JSONResponse(status_code=400, content={"error": "Prompt cannot be empty."})

        # Call the Stability AI Text-to-Image API
        response = requests.post(
            "https://api.stability.ai/v2beta/stable-image/generate/ultra",
            headers={
                "authorization": f"Bearer {STABILITY_API_KEY}",
                "accept": "image/*"
            },
            files={"none": ''}, # Required by this specific API endpoint
            data={
                "prompt": prompt,
                "output_format": "webp",
            },
        )

        if response.status_code == 200:
            # Stream the generated image back to the frontend
            return StreamingResponse(io.BytesIO(response.content), media_type="image/webp")
        else:
            return JSONResponse(
                status_code=response.status_code,
                content={"error": f"Stability AI Error: {response.text}"}
            )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error", "details": str(e)}
        )
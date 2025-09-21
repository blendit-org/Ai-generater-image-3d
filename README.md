```markdown
# 🎨🖼️ Generate3D Backend (FastAPI + Stability AI)

This backend provides AI-powered **Text-to-Image** and **Image-to-3D** generation using the [Stability AI API](https://platform.stability.ai/).  
It is built with **FastAPI** and is designed to connect seamlessly with a React frontend (or any other client).

---

## 🚀 Features

- 🔹 **Image → 3D**: Upload a 2D image and get a `.glb` 3D model.
- 🔹 **Text → Image**: Provide a text prompt and generate an AI image in `.webp` format.
- 🔹 **CORS enabled**: Works smoothly with frontend apps (React, Vue, etc.).
- 🔹 **Streaming responses**: Large files are streamed back efficiently.
- 🔹 **Environment configuration**: Uses `.env` for secrets.

---

## 📂 Project Structure
```

Generate3D-Backend
├
├─ README.md
├─ backend
│ ├─ **init**.py
│ ├─ **pycache**
│ │ ├─ **init**.cpython-311.pyc
│ │ ├─ **init**.cpython-312.pyc
│ │ ├─ generate3d.cpython-311.pyc
│ │ └─ generate3d.cpython-312.pyc
│ └─ generate3d.py
├─ requirements.txt
├─ venv

````

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-url>
cd Generate3D-Backend/backend
````

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows PowerShell
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

> If you don’t have a `requirements.txt`, generate it:

```bash
pip freeze > requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a **.env** file inside `backend/`:

```env
STABILITY_API_KEY=your_stability_api_key_here
```

Get your API key from [Stability AI Dashboard](https://platform.stability.ai/).

### 5️⃣ Run the Server

```bash
uvicorn backend.main:app --reload
```

The API will be available at:
👉 `http://127.0.0.1:8000`

---

## 📌 API Endpoints

### 🔹 1. Image → 3D Model

**Endpoint:**

```
POST /generate3d
```

**Request:**

- Multipart form-data with field name: `image`

**Example (cURL):**

```bash
curl -X POST "http://127.0.0.1:8000/generate3d" \
  -H "Authorization: Bearer $STABILITY_API_KEY" \
  -F "image=@your_image.png" \
  --output generated.glb
```

**Response:**

- A `.glb` 3D model file (MIME type: `model/gltf-binary`)

---

### 🔹 2. Text → Image

**Endpoint:**

```
POST /generate-image
```

**Request Body (JSON):**

```json
{
  "prompt": "A futuristic city with flying cars"
}
```

**Example (cURL):**

```bash
curl -X POST "http://127.0.0.1:8000/generate-image" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A beautiful landscape with mountains and rivers"}' \
  --output generated.webp
```

**Response:**

- A `.webp` image file (MIME type: `image/webp`)

---

## 🌍 CORS Configuration

Currently, CORS is set to allow all origins (`"*"`), which is fine for development.
For production, **restrict it to your frontend domain**:

```python
allow_origins=["https://yourfrontend.com"]
```

---

## 🛠️ Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [Uvicorn](https://www.uvicorn.org/)
- [Stability AI API](https://platform.stability.ai/)

---

# Gemini Multimodal Chatbot (Text + Image)

A beginner-friendly multimodal AI chatbot built using **Python 3.13**, **Google Gemini API**, and **Streamlit**. The application allows users to interact with Gemini through text-based conversations and image uploads.

The project uses the official Google Gen AI SDK and a function-based backend architecture without defining custom classes.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Features](#2-features)
3. [Technologies Used](#3-technologies-used)
4. [Project Structure](#4-project-structure)
5. [Prerequisites](#5-prerequisites)
6. [Installation and Setup](#6-installation-and-setup)
7. [API Key Configuration](#7-api-key-configuration)
8. [Application Architecture](#8-application-architecture)
9. [Core Implementation](#9-core-implementation)
10. [Running the Application](#10-running-the-application)
11. [How It Works](#11-how-it-works)
12. [Important Notes](#12-important-notes)
13. [Troubleshooting](#13-troubleshooting)

---

## 1. Project Overview

The Gemini Multimodal Chatbot is an AI-powered application that supports both text and image inputs.

Users can ask questions, upload images, and receive AI-generated responses based on the provided information.

The application is divided into two main components:

- **Frontend:** A Streamlit interface that handles user interactions and image uploads.
- **Backend:** A Python module that manages API configuration, conversation history, and communication with the Gemini model.

## 2. Features

- Text-based conversations with Gemini.
- Image upload and image analysis.
- Multimodal input processing (text + images).
- Conversation history management.
- Beginner-friendly Streamlit interface.
- Secure API key configuration using environment variables.
- Function-based backend architecture.
- Support for PNG, JPG, JPEG, and WEBP images.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Core programming language |
| Google Gemini API | AI-powered text and image processing |
| Google Gen AI SDK | Communication with Gemini |
| Streamlit | Frontend and user interface |
| Pillow (PIL) | Image processing |
| python-dotenv | Environment variable management |
| uv | Python package and environment management |

## 4. Project Structure

The project follows a simple and organized folder structure:

```text
gemini_multimodal_chatbot/
│
├── app.py                  # Streamlit frontend
├── gemini_bot.py           # Gemini API and backend logic
├── requirements.txt        # Project dependencies
│
├── .env                    # Private Google API key
├── .env.example            # Example environment configuration
├── .gitignore              # Files excluded from Git
│
└── README.md               # Project documentation
```

**File descriptions:**

- `app.py`: Handles the Streamlit interface, user input, image uploads, and response display.
- `gemini_bot.py`: Contains backend functions for initializing Gemini, preparing conversation history, and generating responses.
- `requirements.txt`: Contains the required Python packages.
- `.env`: Stores the private Google API key.
- `.env.example`: Provides a template for environment variables.
- `.gitignore`: Prevents sensitive and unnecessary files from being committed.

## 5. Prerequisites

Before starting, make sure you have:

- Python 3.13 installed.
- An active internet connection.
- A Google Gemini API key.
- Basic knowledge of Python.

**Generate your Gemini API key:**

[Google AI Studio – Get API Key](https://aistudio.google.com/app/apikey)

## 6. Installation and Setup

Follow these steps to configure the project on your local machine.

### Step 1: Install uv

```bash
pip install uv
```

### Step 2: Create the project directory

```bash
mkdir gemini_multimodal_chatbot
cd gemini_multimodal_chatbot
```

### Step 3: Create a virtual environment

```bash
uv venv
```

### Step 4: Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install project dependencies

```bash
uv pip install -r requirements.txt
```

## 7. API Key Configuration

The application requires a Gemini API key to communicate with Google's AI model.

### Step 1: Create a `.env` file

Copy the `.env.example` file and rename the copy to `.env`.

### Step 2: Add your API key

Open the `.env` file and configure it as follows:

```env
GOOGLE_API_KEY=your_actual_api_key
```

**Important security guidelines:**

- Do not put quotation marks around the API key.
- Never share your API key publicly.
- Never upload your `.env` file to GitHub.
- Make sure `.env` is included in `.gitignore`.

## 8. Application Architecture

The application follows a frontend-backend architecture.

### System Workflow

```mermaid
flowchart TD
    A[User Input: Text / Image] --> B[app.py: Streamlit Frontend]
    B --> C[gemini_bot.py: Backend]
    C --> D[Load API Key from .env]
    D --> E[Initialize Gemini Client]
    E --> F[Build Conversation History]
    F --> G[Send Text and Image to Gemini]
    G --> H[Receive AI Response]
    H --> I[Update Streamlit Session State]
    I --> J[Display Response to User]
```

### Main Backend Functions

The backend is organized around three main operations:

1. `create_gemini_client()` – Initializes the Google Gen AI SDK client using the API key.
2. `build_conversation()` – Converts conversation history into the format expected by Gemini.
3. `get_gemini_response()` – Sends the user's text and optional image to Gemini and returns the generated response.

## 9. Core Implementation

The following snippets demonstrate the main logic behind multimodal communication.

### 9.1 Backend: Sending Text and Images to Gemini

**File: `gemini_bot.py`**

When a user uploads an image, the backend converts it into JPEG bytes and appends it to the latest user message.

```python
# Add the image to the latest user message when one is uploaded.
if image is not None:
    image_buffer = BytesIO()

    image.convert("RGB").save(
        image_buffer,
        format="JPEG",
        quality=90
    )

    image_part = types.Part.from_bytes(
        data=image_buffer.getvalue(),
        mime_type="image/jpeg"
    )

    contents[-1].parts.append(image_part)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=contents,
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful, clear, beginner-friendly assistant. "
            "Answer accurately. If an image is provided, describe only "
            "what can reasonably be observed and explain uncertainty."
        ),
        temperature=0.7,
        max_output_tokens=2048
    )
)
```

**Explanation:**

- The uploaded image is converted into RGB format.
- `BytesIO()` temporarily stores the image in memory.
- `types.Part.from_bytes()` converts the image bytes into a Gemini-compatible content part.
- The image is attached to the latest user message.
- Gemini processes the conversation and generates a response.

### 9.2 Frontend: Handling Image Uploads

**File: `app.py`**

Streamlit provides a file uploader that allows users to upload images for analysis.

```python
uploaded_file = st.file_uploader(
    "Upload an image for analysis",
    type=["png", "jpg", "jpeg", "webp"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Current Image Ready",
        use_container_width=True
    )
else:
    image = None
```

**Explanation:**

- `st.file_uploader()` allows users to select an image.
- `Image.open()` reads the uploaded file.
- `.convert("RGB")` ensures the image uses RGB color mode.
- `st.image()` displays the uploaded image in the interface.
- If no image is uploaded, the application processes the request as text-only input.

## 10. Running the Application

After completing the installation and configuration, follow these steps.

### Step 1: Test the Backend (CLI)

Run the backend Python file:

```bash
python gemini_bot.py
```

Enter a question when prompted to test the Gemini API connection.

### Step 2: Launch the Streamlit Application

Run the following command:

```bash
streamlit run app.py
```

Streamlit will launch the application in your default browser.

**Default local address:**

```text
http://localhost:8501
```

## 11. How It Works

The application supports two types of user interactions.

**Text-only interaction:**

1. The user enters a question.
2. Streamlit collects the input.
3. The backend prepares the conversation history.
4. Gemini receives the text prompt.
5. The generated response is displayed in the interface.

**Text + Image interaction:**

1. The user enters a question and uploads an image.
2. Streamlit reads and converts the image into RGB format.
3. The backend converts the image into JPEG bytes.
4. The text and image are sent together to Gemini.
5. Gemini analyzes the provided information.
6. The response is displayed in the Streamlit interface.

## 12. Important Notes

- Text-only questions are processed without image attachments.
- Image-based questions include both text and image bytes.
- Uploaded images are converted to RGB and encoded as JPEG.
- Conversation history is maintained using Streamlit session state.
- Conversation history is not permanently stored in a database.
- Recent conversation text is provided to Gemini as context.
- Images uploaded in previous turns are not automatically resent with subsequent requests.

## 13. Troubleshooting

| Error / Problem | Possible Solution |
|---|---|
| `GOOGLE_API_KEY was not found` | Check whether `.env` exists in the same directory as `gemini_bot.py` and verify the variable name. |
| `ModuleNotFoundError` | Activate the virtual environment and install dependencies again. |
| Invalid API key | Generate or verify your API key through Google AI Studio. |
| Permission error | Check whether your API key has access to the selected Gemini model. |
| Unsupported image | Upload PNG, JPG, JPEG, or WEBP files. |
| Large image upload | Resize the image before uploading if necessary. |
| Model unavailable | Check the models available to your API key and update `MODEL_NAME` in `gemini_bot.py`. |
| Streamlit application not opening | Check the terminal for errors and verify that port 8501 is available. |

---

## Future Improvements

Possible improvements for future versions include:

- Persistent conversation storage using a database.
- Support for multiple image uploads.
- Chat export functionality.
- Improved conversation management.
- Image resizing and optimization.
- Additional Gemini model configuration options.

---

## Conclusion

The Gemini Multimodal Chatbot demonstrates how Python, Streamlit, and Google's Gemini API can be integrated to build an AI-powered application that understands both text and images.

This project provides a practical introduction to multimodal AI development, API integration, image processing, and frontend-backend communication using Python.

---

**Developed using Python, Streamlit, and Google Gemini API.**

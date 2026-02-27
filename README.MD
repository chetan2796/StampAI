# StampAI - Intelligent Legal Drafting & E-Stamp Generator
StampAI is a sophisticated voice-enabled legal document generation web application designed to streamline the creation of formal legal agreements, complete with beautifully rendered realistic E-Stamp headers.

## ✨ Features
- **Voice-to-Text Drafting**: Utilize browser Web Speech APIs to dictate your contract details directly into the app.
- **AI-Powered Formatter (Gemini)**: Google's Gemini Flash model autonomously converts rough speech or bullet points into rock-solid formal legal structures.
- **Multi-Lingual Output**: Native support for generating and rendering documents in Hindi (Devanagari) and other languages natively based on the prompt.
- **Dynamic Realistic E-Stamps**: Automatically generate high-fidelity physical stamp headers (₹10, ₹100, ₹500, Affidavit, etc.) fused seamlessly with your legal draft.
- **Google OAuth Secure Login**: End-to-end user session tracking powered by local SQLite storage and "Sign In With Google" integration.
- **One-Click PDF Generation**: Server-side rendering using ReportLab dynamically combines the Stamp imagery and AI text into a beautifully formatted downloadable PDF template.

---

## 🚀 Setup Instructions
Follow these steps to deploy and run StampAI locally on your machine.

### 1. Prerequisites
Ensure you have the following installed on your system:
- Python 3.10+
- `pip` package manager

### 2. Install Dependencies
Navigate into the `stampai` directory and install the necessary Python packages.
```bash
pip install Flask google-genai reportlab Pillow python-dotenv Authlib Flask-SQLAlchemy Flask-Login Werkzeug
```

### 3. Environment Variables
To connect to Google's AI models and OAuth, you need to set up your keys. 
1. Create a `.env` file in the root directory (or copy `.env.example`).
2. Populate the `.env` file with the following keys:
```env
GEMINI_API_KEY="your_gemini_api_key_here"
GOOGLE_CLIENT_ID="your_google_oauth_client_id_here"
GOOGLE_CLIENT_SECRET="your_google_oauth_client_secret_here"
SECRET_KEY="your_random_secret_string"
```

### 4. Generate the Physical E-Stamps
Generate the base high-fidelity Stamp templates before launching:
```bash
cd stampai
python3 generate_stamps.py
```
*This command will programmatically draw the Indian Non-Judicial E-Stamp templates and save them to `static/stamps/`.*

### 5. Start the Application
Boot up the Flask application:
```bash
python3 main.py
```
The server will start locally at `http://localhost:5000/`.

---

## 📝 Usage Guide
1. **Log In**: Create a local account or log in seamlessly utilizing your Google account.
2. **Draft Content**: In the dashboard, use the "Start Recording" button or type your raw notes (e.g., "I need a rental agreement for my shop in Mumbai for 50000 rupees a month...").
3. **Format**: Click "Convert to Legal Format". The AI overlay will appear as the document is structured.
4. **Select Stamp**: Choose your desired stamp denomination from the dropdown (e.g., ₹500 Demo Stamp).
5. **Generate & Download PDF**: Instantly preview the final locked layout within the browser and click the download button inside the PDF viewer.

---
*Note: The generated E-Stamps are explicitly marked "NOT FOR LEGAL USE - HACKATHON DEMO ONLY" and are created purely for demonstration and workflow automation purposes. They are not valid for official legal execution.*

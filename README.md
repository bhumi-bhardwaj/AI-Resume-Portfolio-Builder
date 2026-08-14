# AI Resume & Portfolio Builder

<div align="center">

## 🤖 AI Resume & Portfolio Builder
### Transform your skills into a stunning career profile using Google Gemini AI

![Python](https://img.shields.io/badge/Python-3.9+-blue) 
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green) 
![AI](https://img.shields.io/badge/AI-Gemini%20%7C%20GPT-purple) 
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **AI Resume Generation** | Google Gemini generates tailored, ATS-optimized resumes |
| ✉️ **Cover Letters** | Personalized cover letters matched to job descriptions |
| 🌐 **Portfolio Websites** | Beautiful full single-page portfolio sites |
| 📊 **Resume Scoring** | ATS compatibility score with improvement suggestions |
| ⚡ **Skill Suggestions** | AI recommends skills based on your target role |
| 📄 **PDF Export** | Download print-ready PDFs instantly |
| 🎨 **4 Templates** | Modern, Classic, Creative, Minimal |
| 🎨 **6 Color Schemes** | Blue, Green, Purple, Dark, Red, Teal |
| 🌙 **4 Portfolio Themes** | Modern Dark, Purple Dark, Creative Teal, Minimal Light |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip

### 1. Clone & Setup

```bash
# Clone the project
git clone https://github.com/yourusername/ai-resume-portfolio-builder
cd "AI Resume & Portfolio Builder"

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure AI API Keys

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your API keys:
# GOOGLE_API_KEY=your_gemini_api_key
# OPENAI_API_KEY=your_openai_key (optional)
```

Get your **Google Gemini API key** free at: https://makersuite.google.com/app/apikey

### 3. Run the App

```bash
python run.py
# OR
uvicorn main:app --reload
```

Open: **http://localhost:8000**

---

## 🏗️ Project Structure

```
AI Resume & Portfolio Builder/
├── main.py                      # FastAPI application entry
├── run.py                       # Quick start script
├── requirements.txt             # Dependencies
├── .env.example                 # Environment template
│
├── app/
│   ├── core/
│   │   ├── ai_engine.py         # 🤖 Core AI (Gemini + GPT)
│   │   ├── models.py            # Pydantic models
│   │   └── config.py            # App configuration
│   │
│   ├── routers/
│   │   ├── resume.py            # Resume generation API
│   │   ├── cover_letter.py      # Cover letter API
│   │   ├── portfolio.py         # Portfolio generation API
│   │   ├── ai_enhance.py        # AI enhancement API
│   │   └── pdf_export.py        # PDF export API
│   │
│   └── services/
│       ├── resume_generator.py   # HTML resume builder
│       ├── cover_letter_generator.py # Cover letter HTML
│       └── portfolio_generator.py    # Portfolio site builder
│
├── templates/
│   ├── index.html               # Landing page
│   ├── builder.html             # Resume builder UI
│   ├── portfolio.html           # Portfolio preview page
│   └── preview.html             # Document preview
│
└── static/
    ├── css/main.css             # Global styles
    └── js/                      # Client scripts
```

---

## 🔌 API Endpoints

### Resume
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/resume/generate` | Generate AI resume |
| POST | `/api/resume/score` | Score resume for ATS |
| POST | `/api/resume/enhance-bullets` | Enhance bullet points |

### Cover Letter
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/cover-letter/generate` | Generate cover letter |

### Portfolio
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/portfolio/generate` | Generate portfolio site |

### AI Tools
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/ai/enhance` | Enhance any text |
| POST | `/api/ai/suggest-skills` | Suggest skills for a role |
| GET | `/api/ai/status` | Check AI availability |

### Export
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/export/resume/pdf` | Export resume PDF |
| POST | `/api/export/cover-letter/pdf` | Export cover letter PDF |

---

## 🤖 AI Stack

- **Google Gemini 1.5 Flash** — Primary AI model (free tier available)
- **OpenAI GPT-3.5 Turbo** — Fallback model
- **Graceful degradation** — Works with smart templates even without API keys

---

## 🎨 Resume Templates

| Template | Description |
|---|---|
| **Modern** | Two-column layout with gradient header — most popular |
| **Classic** | Traditional serif typography, suitable for all industries |
| **Creative** | Dark mode with colored accents — great for tech roles |
| **Minimal** | Ultra-clean single column for senior professionals |

---

## 🔧 Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.9 + FastAPI |
| **AI** | Google Gemini 1.5 Flash + OpenAI GPT |
| **Templates** | Jinja2 + Pure HTML/CSS |
| **PDF** | WeasyPrint / ReportLab |
| **Frontend** | Vanilla JS + CSS (no framework) |
| **Validation** | Pydantic v2 |

---

## 📝 Sample Request

```python
import requests

data = {
  "student": {
    "name": "Priya Sharma",
    "email": "priya@email.com",
    "degree": "B.Tech Computer Science",
    "university": "IIT Bangalore",
    "target_role": "Full Stack Developer",
    "skills": ["Python", "React", "Node.js", "MongoDB"],
    "template": "modern",
    "color_scheme": "blue"
  },
  "enhance_with_ai": True
}

response = requests.post("http://localhost:8000/api/resume/generate", json=data)
print(response.json()["score"])  # {"score": 85, "grade": "A", "ats_compatible": True}
```

---

## 🌟 Screenshots

- **Landing Page** — `/`  — Beautiful dark hero with feature showcase
- **Resume Builder** — `/builder` — Side-by-side form + live preview
- **Portfolio Generator** — `/portfolio` — Theme selector + live preview
- **API Docs** — `/api/docs` — Full interactive Swagger documentation

---

## 📄 License

MIT License — Feel free to use for your projects and portfolios!

---

<div align="center">
  Built with ❤️ using Python + FastAPI + Google Gemini AI
</div>

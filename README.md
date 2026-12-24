# 🚀 ResumeMatch AI

### AI-Powered Resume Analysis & Job Matching Platform

ResumeMatch AI is an intelligent resume analyzer built using Python and Streamlit. It analyzes PDF resumes, extracts technical skills, compares them with job descriptions, calculates semantic similarity using Sentence Transformers, and provides personalized skill improvement recommendations.

## ✨ Features

- 📄 **PDF Resume Upload** – Upload resumes in PDF format.
- 🧠 **Skill Extraction** – Automatically identifies technical skills from resumes.
- 🎯 **Job Matching** – Compares resume skills with job requirements.
- 🤖 **AI Semantic Similarity** – Measures text similarity using Sentence Transformers.
- 📊 **Match Dashboard** – Displays skill match percentage and AI similarity score.
- ❌ **Missing Skills Detection** – Identifies skills missing from the resume.
- 📚 **Skill Recommendations** – Provides suggestions to improve missing skills.
- 🌙 **Dark UI** – Clean and user-friendly Streamlit interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Sentence Transformers
- Scikit-learn
- PyPDF
- Regular Expressions

## 📂 Project Structure

```text
ResumeMatch-AI/
│
├── app.py
├── requirements.txt
│
└── src/
    ├── skill_extractor.py
    ├── job_matcher.py
    ├── semantic_matcher.py
    └── recommendations.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SahilKS11/ResumeMatch-AI.git
```

### 2. Navigate to the project folder

```bash
cd ResumeMatch-AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. Upload a PDF resume.
2. Extract text from the resume.
3. Identify technical skills.
4. Paste a job description.
5. Compare resume skills with job requirements.
6. Calculate semantic similarity using an AI model.
7. View matched and missing skills.
8. Get personalized skill improvement recommendations.

## 📌 Important Note

The Skill Match score is based on keyword-based skill comparison. AI Semantic Similarity measures textual similarity using Sentence Transformers. These scores do not represent hiring probability or guarantee job suitability.

## 🔮 Future Improvements

- Resume scoring improvements
- More advanced skill extraction
- Resume improvement suggestions
- Job recommendation system
- Support for additional document

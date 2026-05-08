# ML-Project
# 🎯 Resume Job Matcher

An intelligent web-based application that automates the job search process by providing **personalized job recommendations** based on your resume.

> Lab Project Report — B.Tech CSE (Data Science), 2023–2027  
> Sreenidhi Institute of Science and Technology (Autonomous), Hyderabad

---

## 📌 Overview

The Resume Job Matcher analyzes a user's resume and recommends relevant job opportunities in real time. Instead of manually browsing multiple job portals, users simply upload their PDF resume and receive ranked job matches based on skill overlap and contextual relevance.

---

## ✨ Features

- 📄 **Resume Upload** — Accepts resumes in PDF format
- 🔍 **Text & Skill Extraction** — Parses resume content and identifies technical/soft skills
- 🌐 **Real-Time Job Fetching** — Integrates with the [Adzuna Job Search API](https://developer.adzuna.com)
- 🤖 **Intelligent Job Matching** — Uses sentence transformers to calculate match scores
- 📊 **Ranked Results** — Jobs ranked by relevance score with titles, companies, and descriptions
- 🔗 **Direct Application Links** — One-click access to apply for jobs
- 📁 **Application History** — Track and save jobs you've applied to (JSON-based storage)

---

## 🛠️ Tech Stack

| Tool / Library | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| pdfplumber | PDF text extraction |
| Sentence Transformers (`all-MiniLM-L6-v2`) | Semantic job matching |
| Adzuna API | Real-time job listings |
| JSON | Application history storage |

---

## 🏗️ System Architecture

```
User Interface Layer      →  Streamlit web app
Application Layer         →  Text extraction + Skill identification
Job Matching Layer        →  Adzuna API + Similarity scoring
Output Layer              →  Ranked results + History tracking
```

### Modules

1. **Resume Upload Module** — Entry point; accepts PDF files
2. **Text Extraction Module** — Parses resume using `pdfplumber`
3. **Skill Extraction Module** — Identifies key skills from extracted text
4. **Job Fetching Module** — Retrieves listings via Adzuna API
5. **Job Matching Module** — Calculates cosine similarity scores
6. **Result Display Module** — Renders ranked jobs in the UI
7. **History Module** — Persists applied jobs to `history.json`

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.8+
- pip

### 1. Clone the repository

```bash
git clone https://github.com/your-username/resume-job-matcher.git
cd resume-job-matcher
```

### 2. Install dependencies

```bash
pip install streamlit pdfplumber sentence-transformers requests
```

### 3. Configure Adzuna API credentials

Create a free account at [developer.adzuna.com](https://developer.adzuna.com) and get your `APP_ID` and `APP_KEY`.

Open `job_fetcher.py` and replace the placeholders:

```python
APP_ID  = "your_app_id"
APP_KEY = "your_app_key"
```

### 4. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📂 Project Structure

```
resume_job_matcher/
│
├── app.py              # Main Streamlit application
├── resume_parser.py    # Skill extraction logic
├── job_fetcher.py      # Adzuna API integration
├── matcher.py          # Job matching algorithm
├── history.json        # Applied jobs history (auto-generated)
└── README.md
```

---

## 🖥️ Usage

1. Open the app in your browser
2. Upload your resume as a **PDF file**
3. The system extracts your skills automatically
4. Matched jobs are fetched and displayed ranked by relevance
5. Click **View Job** to open the application link
6. Mark jobs as applied to track them in the history section

---

## 📊 How Job Matching Works

The matcher uses the `all-MiniLM-L6-v2` sentence transformer model to encode both the resume text and job descriptions into vector embeddings. Cosine similarity is then computed between each pair, producing a match score (0–100). Jobs are sorted in descending order of this score.

```python
model = SentenceTransformer('all-MiniLM-L6-v2')
resume_emb = model.encode(resume_text, convert_to_tensor=True)
job_emb    = model.encode(job_desc,    convert_to_tensor=True)
score      = util.cos_sim(resume_emb, job_emb).item()
```

---

## 🔧 Hardware & Software Requirements

| Requirement | Minimum Spec |
|---|---|
| RAM | 8 GB |
| Processor | Modern multi-core CPU |
| OS | Windows / macOS / Linux |
| Python | 3.8+ |
| IDE (optional) | VS Code / Jupyter Notebook |

---

## 🚀 Future Enhancements

- Advanced NLP for more accurate skill extraction
- ML-based personalized job recommendations
- Resume improvement suggestions
- Integration with LinkedIn, Indeed, and other platforms
- User authentication and profile management

---

## 👩‍💻 Authors

| Name | Roll Number |
|---|---|
| Saroja Methri | 24315A6710 |
| Poojitha Muthireddy | 24315A6710 |

**Guided by:** Dr. Nadeem Divya, Dean Alumni & Relations  
**Institution:** Sreenidhi Institute of Science and Technology (Autonomous), Hyderabad

---

## 📚 References

- [Python](https://www.python.org)
- [Streamlit Docs](https://docs.streamlit.io)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [Adzuna API](https://developer.adzuna.com)
- [Sentence Transformers](https://www.sbert.net)

---

## 📄 License

This project was developed for academic purposes as part of the B.Tech CSE (Data Science) curriculum at SNIST.

# AI Resume Screening System

## Overview

The AI Resume Screening System is an intelligent recruitment application that automates the process of screening and ranking resumes based on job requirements. The system uses Natural Language Processing (NLP) and Machine Learning techniques to analyze resumes, extract skills, compare them with job descriptions, and generate a matching score.

This project helps recruiters reduce manual effort by automatically identifying the most suitable candidates for a job role.

---

## Features

### Candidate Features

* Upload Resume (PDF/DOCX)
* View Resume Score
* Skill Extraction
* Resume Analysis
* Job Description Matching
* Resume Ranking

### Recruiter Features

* Upload Multiple Resumes
* Add Job Descriptions
* Automatic Candidate Ranking
* Skill Gap Analysis
* Shortlist Top Candidates
* Download Screening Results

---

## Technology Stack

| Component        | Technology                       |
| ---------------- | -------------------------------- |
| Frontend         | HTML, CSS, Bootstrap, JavaScript |
| Backend          | Python, Django                   |
| NLP              | NLTK, SpaCy                      |
| Machine Learning | Scikit-learn                     |
| File Processing  | PyPDF2, python-docx              |
| Database         | SQLite / MySQL                   |
| Data Analysis    | Pandas                           |
| Version Control  | Git & GitHub                     |

---

## Project Architecture

```text
Recruiter
    │
    ▼
Upload Resumes & Job Description
    │
    ▼
Resume Parser
(PDF/DOCX Extraction)
    │
    ▼
NLP Processing
    │
    ▼
Skill Extraction
    │
    ▼
Similarity Calculation
    │
    ▼
Candidate Ranking
    │
    ▼
Results Dashboard
```

---

## Features Implemented

* Resume Upload (PDF & DOCX)
* Job Description Upload
* Automatic Text Extraction
* Skill Detection
* Resume Scoring
* Candidate Ranking
* Admin Dashboard
* Search and Filter Candidates
* Responsive UI

---

## Project Structure

```text
ai-resume-screening/
│
├── resume_screening/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── screening/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── utils.py
│   └── admin.py
│
├── media/
├── requirements.txt
├── manage.py
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/ai-resume-screening.git

cd ai-resume-screening
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Required Libraries

```bash
pip install django
pip install pandas
pip install scikit-learn
pip install nltk
pip install spacy
pip install PyPDF2
pip install python-docx
```

---

## Database Setup

```bash
python manage.py makemigrations

python manage.py migrate
```

Create Admin Account:

```bash
python manage.py createsuperuser
```

---

## Run the Project

```bash
python manage.py runserver
```

Open Browser:

```text
http://127.0.0.1:8000
```

Admin Panel:

```text
http://127.0.0.1:8000/admin
```

---

## Workflow

### Step 1

Recruiter uploads multiple resumes.

### Step 2

Recruiter enters job description.

### Step 3

System extracts text from resumes.

### Step 4

NLP engine identifies skills and keywords.

### Step 5

Machine learning algorithm calculates similarity score.

### Step 6

Candidates are ranked based on relevance.

### Step 7

Recruiter reviews shortlisted candidates.

---

## Machine Learning Techniques

* TF-IDF Vectorization
* Cosine Similarity
* Keyword Matching
* Skill Extraction
* Text Preprocessing
* Resume Classification

---

## Sample Output

| Candidate   | Match Score |
| ----------- | ----------- |
| Candidate A | 92%         |
| Candidate B | 87%         |
| Candidate C | 79%         |

Candidates are automatically sorted based on matching score.

---

## Learning Outcomes

* Natural Language Processing (NLP)
* Machine Learning Fundamentals
* Resume Parsing Techniques
* Text Similarity Analysis
* Django Web Development
* Database Management
* AI-Based Recruitment Automation

---

## Future Enhancements

* Deep Learning-Based Resume Ranking
* Resume Feedback Suggestions
* Interview Recommendation System
* Email Notifications
* LinkedIn Profile Analysis
* Resume Skill Gap Detection
* Multi-Language Resume Support
* Cloud Deployment on AWS

---

## Conclusion

The AI Resume Screening System automates candidate evaluation by leveraging NLP and Machine Learning techniques to analyze resumes and compare them with job requirements. The system improves recruitment efficiency, reduces manual screening effort, and helps organizations identify the most suitable candidates quickly and accurately.

---

## Author

**Sheela Sankanur**

Python Full Stack Developer | AI & Machine Learning Enthusiast

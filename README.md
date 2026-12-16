# ResumeIQ – AI Resume Analyzer 💜

An intelligent resume analysis tool built using Python and Streamlit to help users evaluate their resumes, identify missing skills, and explore suitable career opportunities.

## 🚀 Project Overview

ResumeIQ is a web-based resume analyzer that extracts information from PDF resumes and compares the candidate's skills with a given job description.

It provides a simple dashboard with resume insights, skill gap analysis, resume quality checks, and career recommendations.

## ✨ Features

- **PDF Resume Parsing:** Extracts text from uploaded PDF resumes.
- **Skill Extraction:** Identifies technical and soft skills from resume content.
- **Job Description Matching:** Calculates a basic text similarity percentage between the resume and job description.
- **Missing Skills Identification:** Highlights skills that may need improvement.
- **Resume Quality Checker:** Checks for important resume sections and basic contact details.
- **Career Recommendations:** Suggests potential job roles based on identified skills.
- **Learning Recommendations:** Provides suggestions for improving missing skills.
- **Visual Dashboard:** Displays analysis results through interactive charts.
- **PDF Report Generation:** Allows users to download a resume analysis report.

## 🛠️ Technologies Used

- Python
- Streamlit
- Plotly
- PyPDF2
- ReportLab
- Regular Expressions
- Git and GitHub

## 📁 Project Structure

```text
ResumeIQ/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── analyzer.py
├── recommendations.py
├── report_generator.py
├── resume_quality.py
├── job_recommender.py
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/rithvikachouhan03-crypto/ResumeIQ-AI-Resume-Analyzer.git
```

2. Navigate to the project folder:

```bash
cd ResumeIQ-AI-Resume-Analyzer
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install the required libraries:

```bash
python -m pip install streamlit PyPDF2 plotly reportlab
```

6. Run the application:

```bash
python -m streamlit run app.py
```

## 📊 How It Works

1. Upload a resume in PDF format.
2. Enter the target job description.
3. Click the Analyze button.
4. View extracted skills and missing skills.
5. Explore resume quality insights and recommended career roles.
6. Download the generated analysis report.

## 🧠 Analysis Method

ResumeIQ currently uses:
- Keyword-based skill extraction.
- Word-frequency cosine similarity for resume and job description comparison.
- Rule-based resume quality checks.
- Predefined skill mappings for career recommendations.

**Note:** The current version uses basic text-processing and rule-based techniques rather than a trained machine learning model. Its results are indicative and should not be treated as professional hiring assessments.

## 🔮 Future Improvements

- Integration of NLP-based resume understanding.
- Machine learning-based job matching.
- Support for DOCX resumes.
- Improved resume feedback and formatting suggestions.
- Personalized learning roadmaps.
- Expanded job role and skill database.

## 👩‍💻 Developer

**Rithvika Chouhan**

B.Tech – Artificial Intelligence

## ⭐ Acknowledgement

Built as a hands-on Python project to explore resume parsing, text analysis, visualization, and career recommendation systems.
## 📸 Application Preview

![ResumeIQ Dashboard](screenshots/resumeiq-dashboard.png)
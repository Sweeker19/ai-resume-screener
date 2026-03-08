# AI Resume Screener

An NLP-powered resume screening system that evaluates how well a resume matches a job description using semantic similarity and transformer embeddings.

This project simulates how modern Applicant Tracking Systems (ATS) analyze resumes by comparing job requirements with candidate profiles and computing a relevance score.

---

## Features

- Extracts text from PDF resumes and job descriptions
- Cleans and preprocesses text for analysis
- Uses Sentence Transformers to compute semantic embeddings
- Measures similarity using cosine similarity
- Calculates requirement coverage score
- Identifies matched and missing skills

---

## Tech Stack

- Python
- Sentence Transformers
- PyTorch
- Natural Language Processing (NLP)
- Machine Learning

---

## How It Works

The system follows this pipeline:

Resume PDF  
↓  
Extract text from PDF  
↓  
Clean and preprocess text  
↓  
Generate sentence embeddings  
↓  
Compare resume with job description  
↓  
Calculate semantic similarity  
↓  
Generate match score and skill analysis

The final score reflects how well the resume covers the job requirements.

---

## Installation

Clone the repository:

git clone https://github.com/Sweeker19/ai-resume-screener.git  
cd ai-resume-screener

Install dependencies:

pip install -r requirements.txt

---

## Running the Project

Run the main application:

python -m app.main

You will be prompted to enter:

Enter path to resume PDF  
Enter path to job description PDF

The system will then analyze the resume and output a match score and skill comparison.

---

## Future Improvements

Possible upgrades include:

- Improved skill extraction using NLP models
- Named Entity Recognition for skill detection
- Support for multiple resumes
- Ranking multiple candidates
- Web interface for easier use

---

## Author

Srichakkrika P  

Computer Science Engineering (AI & ML) student  
Interested in machine learning, NLP, and AI systems development

---

## License

This project is for educational and portfolio purposes.

from core.pdf_reader import extract_text_from_pdf
from core.text_cleaner import clean_text
from core.semantic_coverage import compute_jd_coverage
from app.skill_extractor import extract_skills
from app.skill_matcher import compare_skills

if __name__ == "__main__":
    resume_path = input("Enter path to resume PDF: ")
    jd_path = input("Enter path to job description PDF: ")

    resume_raw = extract_text_from_pdf(resume_path)
    jd_raw = extract_text_from_pdf(jd_path)

    resume_text = clean_text(resume_raw)
    jd_text = clean_text(jd_raw)
    jd_skills = extract_skills(jd_text)
    resume_skills = extract_skills(resume_text)

    print("\n========= RESUME (PREVIEW) =========\n")
    print(resume_text[:1000])

    print("\n========= JOB DESCRIPTION (PREVIEW) =========\n")
    print(jd_text[:1000])

    score = compute_jd_coverage(resume_text, jd_text)

    skill_report = compare_skills(jd_skills, resume_skills)

    print("\n=== SKILL ANALYSIS ===")
    print("Matched:", skill_report["matched"])
    print("Missing:", skill_report["missing"])
    print("Extra:", skill_report["extra"])
    print("Skill Coverage:", skill_report["coverage"], "%")


    print("\n===================================")
    print("MATCH SCORE:", round(score * 100, 2), "%")
    print("===================================\n")

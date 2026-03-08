def compare_skills(jd_skills, resume_skills):
    jd_set = set(jd_skills)
    resume_set = set(resume_skills)

    matched = sorted(jd_set & resume_set)
    missing = sorted(jd_set - resume_set)
    extra = sorted(resume_set - jd_set)

    coverage = len(matched) / max(1, len(jd_set))

    return {
        "matched": matched,
        "missing": missing,
        "extra": extra,
        "coverage": round(coverage * 100, 2)
    }

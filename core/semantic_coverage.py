from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def compute_jd_coverage(resume_text, jd_text):
    # Split JD into sentences / requirements
    jd_sentences = [s.strip() for s in jd_text.split(".") if len(s.strip()) > 10]

    if not jd_sentences:
        return 0.0

    # Encode resume once
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)

    covered = 0

    for req in jd_sentences:
        req_embedding = model.encode(req, convert_to_tensor=True)

        similarity = util.cos_sim(req_embedding, resume_embedding).item()

        # If this JD requirement is well-covered by resume
        if similarity > 0.6:   # threshold, can tune
            covered += 1

    coverage_score = covered / len(jd_sentences)
    return float(coverage_score)

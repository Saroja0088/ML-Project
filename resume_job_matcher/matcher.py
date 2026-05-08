from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def match_jobs(resume_text, jobs):
    if not jobs:
        return []

    resume_emb = model.encode(resume_text, convert_to_tensor=True)

    ranked = []

    for job in jobs:
        job_desc = job.get("desc", "")

        if not job_desc:
            continue

        job_emb = model.encode(job_desc, convert_to_tensor=True)

        score = util.cos_sim(resume_emb, job_emb).item()

        ranked.append({
            **job,
            "score": round(score * 100, 2)
        })

    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)

    return ranked[:10]
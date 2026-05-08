import requests

APP_ID = "c4eae5c7"
APP_KEY = "c0c7534375d0db1b4e3392a8482a0890"

def fetch_jobs(skills):
    if not skills:
        return []

    query = " ".join(skills[:3])  # better query

    url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": query,
        "results_per_page": 20
    }

    try:
        res = requests.get(url, params=params)
        data = res.json()

        seen = set()
        jobs = []

        for job in data.get("results", []):
            title = job.get("title")

            if title in seen:
                continue

            seen.add(title)

            jobs.append({
                "title": title,
                "company": job.get("company", {}).get("display_name"),
                "desc": job.get("description", ""),
                "link": job.get("redirect_url")
            })

        return jobs

    except Exception as e:
        print("Error:", e)
        return []
import re

def score_job(job, profile):
    text = ' '.join([job.get('title',''), job.get('description',''), job.get('location','')]).lower()
    skills = [s.strip().lower() for s in (profile.get('skills') or '').split(',') if s.strip()]
    if not skills:
        skills = [s.strip().lower() for s in re.split(r'\n|;', profile.get('skills','')) if s.strip()]
    hits = sum(1 for s in skills if s and s in text)
    skill_score = min(50, hits * 8)
    prefs = (profile.get('preferences') or '').lower()
    location_score = 15 if any(x in text for x in [p.strip() for p in prefs.split(',') if p.strip()]) else 0
    title = job.get('title','').lower()
    role_score = 20 if any(k in title for k in ['consultant','analyst','product','strategy','operations','salesforce','business']) else 5
    return min(100, skill_score + location_score + role_score + 15)

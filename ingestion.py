import requests
import pandas as pd
import json
from dotenv import load_dotenv
import os

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

def fetch_jobs(keyword, location):
    print(f"Fetching jobs for: {keyword} in {location}")
    
    url = f"https://api.adzuna.com/v1/api/jobs/in/search/1"
    
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 20,
        "what": keyword,
        "where": location,
        "content-type": "application/json"
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    jobs = []
    for job in data["results"]:
        jobs.append({
            "job_title": job.get("title", ""),
            "company": job.get("company", {}).get("display_name", ""),
            "location": job.get("location", {}).get("display_name", ""),
            "date_posted": job.get("created", ""),
            "description": job.get("description", "")
        })
    
    return jobs

jobs = fetch_jobs("data engineer", "india")
print(f"Total jobs fetched: {len(jobs)}")
print(jobs[0])
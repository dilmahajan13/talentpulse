import pandas as pd
from ingestion import fetch_jobs

jobs = fetch_jobs("data engineer", "India")
df = pd.DataFrame(jobs)

# Type casting
df["date_posted"] = pd.to_datetime(df["date_posted"])

# Extract work_type from description
def extract_work_type(desc):
    desc = desc.upper()
    if "REMOTE" in desc:
        return "REMOTE"
    elif "HYBRID" in desc:
        return "HYBRID"
    elif "ONSITE" in desc or "ON-SITE" in desc:
        return "ONSITE"
    else:
        return "NOT SPECIFIED"

df["work_type"] = df["description"].apply(extract_work_type)

# Add job_id
df["job_id"] = range(1, len(df) + 1)

# Save
df.drop(columns=["description"], inplace=True)
df.to_csv("jobs.csv", index=False)

print("\nData saved successfully!")
print(f"Jobs saved: {len(df)} records")
print(df[["job_title", "company", "work_type"]].to_string(index=False))
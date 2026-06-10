**TalentPulse — Job Market Analytics Pipeline

A live end-to-end data engineering pipeline built with Python.

**What it does
Fetches real job postings from the Adzuna API, transforms the data using pandas, and visualises market trends on an interactive Streamlit dashboard.

**Tech Stack
- Python 3.13
- Pandas
- Requests
- Streamlit
- Adzuna API

**Transformations Applied
- Type casting — date strings converted to datetime
- Text parsing — extracted work type from job descriptions
- Normalisation — structured into clean tabular format
- Added job_id as unique identifier

**How to Run
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API credentials to `.env` file
4. Run ingestion: `python ingestion.py`
5. Run transformation: `python transformation.py`
6. Launch dashboard: `streamlit run dashboard.py`
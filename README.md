# ETL Pipeline

This ETL pipeline processes Los Angeles (LA) crime incident data alongside related news articles from NBC News, CNN, CBS News, and ABC News (top 10 articles only).

The goal is to analyze discrepancies—such as crimes reported in the news but missing from LA Open Data, or vice versa—AND to support broader analysis of crime patterns and trends. Please see the **Note** below for an important caveat.

## ETL Pipeline Breakdown

### Extraction
- **LA crime incidents** from [LA Open Data](https://dev.socrata.com/foundry/data.lacity.org/2nrs-mtv8) via Socrata Open Data API
- **Crime-related news** from major news outlets (e.g., NBC News, CNN, CBS News, and ABC News) via NewsAPI

### Transform
- Reformat date and time fields  
- Convert categorical fields (e.g., `area_name`, `status_desc`) to uppercase
- Clean article content (lowercase, expand contractions, remove stop words, etc.)

### Load
- Stored the cleaned and transformed data into a PostgreSQL database.
- Database schema includes separate tables for crime and news (defined in `schema.py`)

---

## Setup Instructions

### 1. Create and activate a Python virtual environment:

```bash
python3 -m venv etl_env
source etl_env/bin/activate
pip install -r requirements.txt
```
You can rename `etl_env` to any name you prefer.

### 2. Create a .env file with your environment variables:
```bash
API_KEY=YOUR-NEWSAPI-KEY
DB_USERNAME="your_db_username"
DB_PASSWORD="your_db_password"
DBNAME="crimedb"
```
Sign up for your API key from NewsAPI.

### 3. Run the setup script (run once):
`setup.sh` installs PostgreSQL (if not installed) and creates the database on macOS.
```bash
./setup.sh
```

4. Run the ETL pipeline:
```bash
./run.sh
```

## Note
- Ideally, run.sh should be scheduled as a daily cron job to keep the data updated.
- Currently, the LA crime dataset only goes up to May 29, 2025, while NewsAPI’s free tier limits news to the past month.
- As a result, extract.py pulls crime data starting from 01/01/2025 and fetches crime-related news from yesterday.
- This limits the scope of analysis unless the subscription to NewsAPI is upgraded or LA Open Data is updated.
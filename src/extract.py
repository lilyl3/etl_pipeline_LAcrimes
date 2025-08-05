import pandas as pd
import numpy as np
import logging
import csv
import os

from sodapy import Socrata
from datetime import datetime, timedelta
from newsapi import NewsApiClient
from dotenv import load_dotenv

logging.basicConfig(
    filename='etl.log', level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

load_dotenv()
api_key = os.getenv("API_KEY")

crime_keywords = [
    "crime", "arrest", "robbery", "theft", "burglary", 
    "homicide", "murder", "shooting", "assault", "violence",
    "investigate", "jail", "prison", "drug", "fraud",
    "scam", "kidnap", "abduct", "vandalism", "\'domestic violence\'",
    "stolen", "felony", "\'human trafficking\'", "\'charges filed\'", 
    'abuse', 'arson', 'weapon', 'shoplifting', 'burglary', 'pornography', 
    'steal', 'threats', '\"child neglect\"', 'rape', 'kill', 'felony',
]

def get_la_crimes():
    try:
        client = Socrata("data.lacity.org", None)
        data = client.get(
            "2nrs-mtv8", 
            limit=2000, 
            where='date_occ > "2025-01-01T00:00:00.000"', 
            order="date_occ DESC"
        )
        data_df = pd.DataFrame.from_records(data)
        data_df.to_csv("./data/la_crimes.csv", index=False)
        logger.info('Successfully retrieved LA Crime data.')
    except Exception as e:
        logger.error(f'Failed to retrieve LA Crime data: {e}')

def get_yesterday_crime_news():
    try:
        query = " ".join(['+\"Los Angeles\" AND +(LAPD OR police', " OR ".join(crime_keywords), ') AND NOT(TV OR show OR \"box office\")'])
        yesterday_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

        newsapi = NewsApiClient(api_key=api_key)
        all_articles = newsapi.get_everything(
            q = query,
            sources = "nbc-news, cnn, cbs-news, abc-news",
            language='en',
            from_param=yesterday_date,
            to=yesterday_date,
            sort_by='relevancy',
            page=1
        )                

        if len(all_articles['articles']) > 0:
            # ['status', 'totalResults', 'articles']
            articles = all_articles['articles'][:10]                         
            # save top 10 most relevant into .csv
            headers = list(articles[0].keys())
            with open("./data/top-10-news-" + yesterday_date + ".csv", mode='w') as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(articles)
    except Exception as e:
         logger.error(f'Failed to retrieve crime-related news reported yesterday: {e}')

def main():
    get_la_crimes()
    get_yesterday_crime_news()

if __name__ == '__main__':
    main()

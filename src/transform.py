import pandas as pd
import numpy as np
import logging
import os
import contractions
import re
from datetime import datetime, timedelta

import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
stop_words = set(stopwords.words('english'))

to_upper = lambda x: x.upper() if isinstance(x, str) else x

logging.basicConfig(
    filename='etl.log', level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def convert_time(t):
    # t is integer like 800
    t = str(int(t)).zfill(4)  # pad to 4 digits, e.g. '0800'
    time_str = f"{t[:2]}:{t[2:]}:00"
    return datetime.strptime(time_str, "%H:%M:%S").time()

def clean_reported_la_crimes():
    file_path = "./data/la_crimes.csv"
    if os.path.isfile(file_path):
        la_crimes_df = pd.read_csv(file_path)
        la_crimes_df['date_occ'] = pd.to_datetime(la_crimes_df['date_occ']).dt.date
        la_crimes_df['date_rptd'] = pd.to_datetime(la_crimes_df['date_rptd']).dt.date
        la_crimes_df['time_occ'] = la_crimes_df['time_occ'].apply(convert_time)
        la_crimes_df['area_name'] = la_crimes_df['area_name'].apply(to_upper)
        la_crimes_df['vict_sex'] = la_crimes_df['vict_sex'].fillna("")
        la_crimes_df['vict_descent'] = la_crimes_df['vict_descent'].fillna("")
        la_crimes_df['status_desc'].apply(to_upper)
        la_crimes_df.to_csv(file_path, index=False)

def clean(text):
    text = contractions.fix(text)
    text = text.lower()
    text = re.sub(r"[^\x00-\x7F]+", "", text)     # remove emojis

    # remove stopwords
    words = [word for word in text.split() if word not in stop_words]
    text = " ".join(words)

    # normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text

def clean_la_news():
    yesterday_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    file_path = "./data/top-10-news-" + yesterday_date + ".csv"

    if os.path.isfile(file_path):
        la_news_df = pd.read_csv(file_path)
        la_news_df['source_id'] = la_news_df['source'].apply(lambda x: x.get('id') if isinstance(x, dict) else None)
        la_news_df.drop('source', axis=1, inplace=True)
        la_news_df['cleaned_content'] = la_news_df['content'].apply(clean)
        la_news_df.to_csv(file_path, index=False)

def main():
  clean_reported_la_crimes()
  clean_la_news()

if __name__ == '__main__':
    main()
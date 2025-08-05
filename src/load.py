import os
import pandas as pd

from dotenv import load_dotenv
from datetime import datetime, timedelta

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from schema import Base, Crime, News

load_dotenv()
username = os.getenv("DB_USERNAME")
password = os.getenv("DB_PASSWORD")
dbname = os.getenv("DBNAME")

def crime_obj(row):
    return Crime(
        date_rptd = row['date_rptd'],
        date_occ = row['date_occ'],
        time_occ = row['time_occ'],
        area_name = row['area_name'],
        crm_cd_desc = row['crm_cd_desc'],
        vict_age = row['vict_age'],
        vict_sex = row['vict_sex'],
        vict_descent = row['vict_descent'],
        premis_desc = row['premis_desc'],
        location= row['location'],
    )

def news_obj(row):
    return News(
        author = row['author'],
        title = row['title'],
        description =row['description'],
        url = row['url'],
        publishedAt = row['publishedAt'],
        content = row['content'],
    )

def save(file_path, data_type, session):
    if os.path.isfile(file_path):
        df = pd.read_csv(file_path)

        objs = []
        for _, row in df.iterrows():
            if data_type == "news":
                objs.append(news_obj(row))
            elif data_type == "crimes":
                objs.append(crime_obj(row))
            else:
                raise Exception(f"Unknown data_type: {data_type}")

        session.bulk_save_objects(objs)
        session.commit()

def main():
    DATABASE_URL = f"postgresql+psycopg2://{username}:{password}@localhost:5432/{dbname}"

    engine = create_engine(DATABASE_URL, echo=True)
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()

    # load data into DB
    save("./data/la_crimes.csv", "crimes", session)

    yesterday_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    news_path = "./data/top-10-news-" + yesterday_date + ".csv"
    save(news_path, "news", session)

    session.close()

if __name__ == "__main__":
    main()
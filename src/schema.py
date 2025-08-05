from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Date, Time

Base = declarative_base()

class Crime(Base):
    __tablename__ = 'crime'

    id = Column(Integer, primary_key=True, autoincrement=True)
    date_rptd = Column(Date)
    date_occ = Column(Date)
    time_occ = Column(Time)
    area_name = Column(String(255), nullable=False)
    crm_cd_desc = Column(String(255), nullable=False)
    vict_age = Column(Integer)
    vict_sex = Column(String(25))
    vict_descent = Column(String(25))
    premis_desc = Column(String(255))
    location= Column(String(255))

class News(Base):
    __tablename__ = 'news'

    id = Column(Integer, primary_key=True, autoincrement=True)
    author = Column(String(100))
    title = Column(String)
    description = Column(String)
    url = Column(String)
    publishedAt = Column(Date)
    content = Column(String)
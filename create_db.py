import pandas as pd
from sqlalchemy import create_engine

def create_db():
    engine = create_engine('sqlite:///deliveries.db')
    df = pd.read_csv('deliveriesData.csv')

    df.to_sql('deliveries', con=engine, if_exists='append', index=False)

create_db()
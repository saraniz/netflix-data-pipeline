import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()


def load_data(file_path):

    # Read cleaned CSV
    df = pd.read_csv(file_path)

    # Get database URL
    database_url = os.getenv("DATABASE_URL")

    # Create database engine
    engine = create_engine(database_url)

    # Load DataFrame into PostgreSQL
    df.to_sql(
        "netflix_titles",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully!")
    print("Total records:", len(df))

    engine.dispose()
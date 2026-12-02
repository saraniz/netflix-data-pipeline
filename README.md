# Netflix End-to-End Data Analytics Pipeline

An end-to-end data engineering project that extracts Netflix Movies and TV Shows data from a CSV dataset, transforms and cleans it using Python and Pandas, loads it into PostgreSQL, and performs analytical SQL queries to discover insights.

## Project Overview

This project demonstrates a basic ETL (Extract, Transform, Load) pipeline using a real-world Netflix dataset.

The pipeline processes raw Netflix data, handles data quality issues, stores the cleaned data in a PostgreSQL database, and performs SQL analytics to explore content distribution, genres, countries, ratings, and release trends.

## Objectives

- Build an end-to-end ETL pipeline using Python.
- Explore and understand a real-world dataset using Pandas.
- Identify and handle missing values and duplicate records.
- Clean and transform raw data into a structured format.
- Load processed data into a PostgreSQL database.
- Perform analytical queries using SQL.
- Practise database connectivity using SQLAlchemy.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL pipeline development |
| Pandas | Data exploration and transformation |
| PostgreSQL | Relational database |
| Neon | Cloud-hosted PostgreSQL |
| SQLAlchemy | Database connectivity |
| Psycopg2 | PostgreSQL Python driver |
| python-dotenv | Environment variable management |
| SQL | Data analysis and querying |
| Git & GitHub | Version control and project documentation |

## Dataset

**Netflix Movies and TV Shows**

- Source: [Netflix Movies and TV Shows – Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- Original records: 8,807
- Total columns: 12
- Data format: CSV

### Dataset Columns

| Column | Description |
|---|---|
| show_id | Unique identifier for each title |
| type | Movie or TV Show |
| title | Name of the title |
| director | Director information |
| cast | Cast members |
| country | Country or countries associated with the title |
| date_added | Date added to Netflix |
| release_year | Original release year |
| rating | Content rating |
| duration | Movie duration or TV show seasons |
| listed_in | Genre categories |
| description | Short description of the title |

## ETL Pipeline Architecture

The project follows a simple batch ETL architecture:

```text
       Netflix CSV Dataset
                |
                v
        EXTRACT (Python)
                |
                v
        TRANSFORM (Pandas)
                |
                v
        Cleaned CSV Dataset
                |
                v
         LOAD (SQLAlchemy)
                |
                v
       PostgreSQL Database
                |
                v
        SQL ANALYTICS
                |
                v
         Analytical Insights
```

## Project Structure

```text
netflix-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── netflix_titles.csv
│   │
│   └── processed/
│       └── netflix_cleaned.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   ├── test_connection.py
│   ├── verify_data.py
│   └── analytics.py
│
├── sql/
│   └── analytics.sql
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ETL Process

### 1. Extract

- Read the raw Netflix CSV dataset using Pandas.
- Load the data into a Pandas DataFrame.
- Inspect the dataset structure and data types.

### 2. Transform

- Identify and remove duplicate records.
- Inspect missing values.
- Clean unnecessary whitespace in text columns.
- Convert date columns into appropriate datetime formats.
- Separate numerical duration values and their units.
- Prepare the dataset for database loading.

### 3. Load

- Connect Python to PostgreSQL using SQLAlchemy.
- Store the cleaned data in the `netflix_titles` table.
- Verify the number of records inserted.
- Retrieve sample records to confirm successful loading.

## SQL Analytics

The project uses SQL to answer analytical questions about Netflix content.

The queries include:

1. Total number of Movies and TV Shows.
2. Top 10 most common genres.
3. Years with the highest number of content releases.
4. Top 10 countries producing Netflix content.
5. Distribution of content ratings.
6. Top 10 directors with the most titles.
7. Average release year by content type.
8. Most recently added Netflix titles.
9. Total number of records.
10. Missing values in important columns.
11. Movie and TV Show comparisons by release year.
12. Movies longer than 120 minutes.

All analytical SQL queries are available in `sql/analytics.sql`.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- A Neon PostgreSQL account or another PostgreSQL database
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/netflix-data-pipeline.git

cd netflix-data-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

Download the Netflix dataset from Kaggle and place `netflix_titles.csv` inside:

```text
data/raw/
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_postgresql_connection_string
```

**Important:** Never commit your `.env` file or expose your database credentials.

### 6. Run the ETL pipeline

```bash
python -m src.pipeline
```

### 7. Run SQL analytics

Execute the queries in `sql/analytics.sql` using the Neon SQL Editor or your preferred PostgreSQL client.

## Data Quality Considerations

The original dataset contains missing values in several columns, including:

- Director
- Cast
- Country
- Date added
- Rating
- Duration

Missing values are inspected and handled according to the field's purpose rather than automatically deleting every incomplete record.

Multiple countries, directors, and genres are also considered during analytical queries.

## Key Learning Outcomes

Through this project, I practised:

- Building a batch ETL pipeline.
- Working with real-world CSV datasets.
- Data exploration and cleaning using Pandas.
- Python modular programming and reusable functions.
- Connecting Python applications to PostgreSQL.
- Loading DataFrames into relational databases.
- Writing analytical SQL queries.
- Using Git and GitHub for project management.

## Future Improvements

- Add automated data validation.
- Implement structured logging and error handling.
- Add incremental data loading.
- Create automated pipeline tests.
- Build a dashboard to visualize analytical insights.
- Schedule pipeline execution.

## Author

**Amandi Athukorala**

Software Engineering Undergraduate

- GitHub: [@amiez](https://github.com/amiez)
- Portfolio: [amiez-portfolio.vercel.app](https://amiez-portfolio.vercel.app)

---

*This project was developed as a hands-on learning project to practise Python, Data Engineering, PostgreSQL, and SQL analytics.*
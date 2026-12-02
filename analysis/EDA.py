import pandas as pd

df = pd.read_csv('../data/raw/netflix_titles.csv')

print("======= Details about the Dataset ========")

print("First 5 records: ",df.head())
print("First 10 records: ", df.head(10))

print("Shape of the dataset: ",df.shape)
print("Columns of the dataset: ",df.columns)
print("Dtype: ", df.dtypes)
print(df.info())

print(f"Null Values in Each Columns: {df.isnull().sum()}")
print(f"Number of duplicated records: {df.duplicated().sum()}")
print(f"Content Types:\n{df['type'].value_counts()}")
print(f"Unique values in duration:\n{df['duration'].unique()}")
print(f"Unique values in rating:\n{df['rating'].unique()}")
print(f"Unique values in country:\n{df['country'].unique()[:20]}")
print(f"Unique values in listed_in:\n{df['listed_in'].unique()[:20]}")
print(f"Number of unique values in each columns: {df.nunique()}")
print(f"Statistical details: {df.describe()}")
print(df.describe(include="all"))
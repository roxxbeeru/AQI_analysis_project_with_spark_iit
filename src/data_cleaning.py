import pandas as pd

df = pd.read_csv("data/city_day.csv")

df['Date'] = pd.to_datetime(df['Date'])

df = df.sort_values(by=['City', 'Date'])

df.fillna(method='ffill', inplace=True)

df = df.dropna(subset=['AQI'])

df.drop_duplicates(inplace=True)

print(df.isnull().sum())
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
df = pd.read_csv("data/city_day.csv")

plt.figure(figsize=(12,6))

city_data = df[df['City'] == 'Delhi']

plt.plot(city_data['Date'], city_data['AQI'])
plt.title("AQI Trend in Delhi")
plt.xlabel("Date")
plt.ylabel("AQI")

plt.show()

top_cities = df.groupby('City')['AQI'].mean().sort_values(ascending=False).head(10)

top_cities.plot(kind='bar')
plt.title("Top 10 Polluted Cities")

plt.show()

plt.figure(figsize=(10,6))

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')

plt.title("Correlation Between Pollutants")
plt.show()

sns.histplot(df['AQI'], bins=50, kde=True)
plt.title("AQI Distribution")
plt.show()


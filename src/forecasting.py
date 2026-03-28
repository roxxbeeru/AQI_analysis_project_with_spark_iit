import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/city_day.csv")

# Filter city
df_city = df[df['City'] == 'Delhi'].copy()

# ✅ FIX 1: Convert to datetime
df_city['Date'] = pd.to_datetime(df_city['Date'])

# Keep required columns
df_city = df_city[['Date', 'AQI']]

# Remove missing AQI
df_city = df_city.dropna()

# Sort properly
df_city = df_city.sort_values('Date')

# Set index
df_city.set_index('Date', inplace=True)

# ✅ FIX 2: Force proper datetime frequency
df_city = df_city.asfreq('D')

# Fill missing values after frequency alignment
df_city['AQI'] = df_city['AQI'].fillna(method='ffill')

# ------------------ ARIMA ------------------
from statsmodels.tsa.arima.model import ARIMA

model = ARIMA(df_city['AQI'], order=(5,1,0))
model_fit = model.fit()

forecast = model_fit.forecast(steps=30)

print(forecast)

# ✅ FIX 3: Proper future dates
future_dates = pd.date_range(
    start=df_city.index[-1] + pd.Timedelta(days=1),
    periods=30,
    freq='D'
)

# Plot ARIMA
plt.figure(figsize=(10,5))
plt.plot(df_city.index, df_city['AQI'], label='Actual')
plt.plot(future_dates, forecast.values, label='Forecast')

plt.legend()
plt.title("AQI Forecast (ARIMA)")
plt.show()

# ------------------ PROPHET ------------------
from prophet import Prophet

df_prophet = df_city.reset_index()
df_prophet.columns = ['ds', 'y']

model = Prophet()
model.fit(df_prophet)

future = model.make_future_dataframe(periods=30)

forecast = model.predict(future)

model.plot(forecast)
plt.title("AQI Forecast (Prophet)")
plt.show()
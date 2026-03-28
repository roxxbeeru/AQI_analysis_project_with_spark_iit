AQI Analysis and Forecasting – Indian Cities

Project Overview

This project focuses on analyzing historical **Air Quality Index (AQI)** data across major Indian cities and forecasting future AQI trends using **time series models**.

The objective is to identify pollution patterns, seasonal trends, and predict upcoming AQI levels to support better environmental decision-making.

Dataset source: Central Pollution Control Board (CPCB) India.

Features

- Data cleaning and preprocessing
- Missing value handling
- Exploratory Data Analysis (EDA)
- City-wise AQI trend visualization
- Top polluted cities analysis
- Correlation heatmap of pollutants
- AQI forecasting using **ARIMA**
- AQI forecasting using **Facebook Prophet**
- Mini dashboard for visualization

  Project Structure

AQI_Project/
│
├── data/
│ └── city_day.csv
│
├── src/
│ ├── data_cleaning.py
│ ├── eda.py
│ ├── forecasting.py
│
├── dashboard/
│ └── mini_dashboard.py
│
├── README.md
└── requirements.txt

Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Statsmodels
- Prophet
- VS Code

---

Dataset

The project uses the **city_day.csv** dataset containing:

- City
- Date
- PM2.5
- PM10
- NO2
- SO2
- CO
- O3
- AQI
- AQI Bucket

  Data Preprocessing

- Converted `Date` column to datetime
- Sorted data city-wise
- Applied forward fill for missing values
- Removed rows with missing AQI
- Removed duplicates

---

Forecasting Models

### 🔹 ARIMA

Used as a baseline time series forecasting model.

### 🔹 Prophet

Used for trend and seasonality-aware forecasting.

---

## Results

- Identified Delhi as one of the highest polluted cities
- PM2.5 showed strong correlation with AQI
- Forecasted next 30 days AQI trend successfully
- Observed seasonal pollution spikes in winter

---

## Future Improvements

- Add weather data integration
- Use LSTM / Deep Learning models
- Deploy Streamlit dashboard
- Add real-time AQI API support

---

## Author

**beeranna**

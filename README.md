# ML-Stock-Forecast

Machine learning model for forecasting stock prices using time series data.

## 📈 Overview

This project uses historical stock data and Facebook Prophet to forecast future prices. Users can input any valid stock ticker (e.g., AAPL, TSLA, GOOGL) and receive a one-year forecast visualized with Plotly.

## 🔧 Features

- Fetches stock data from Yahoo Finance  
- Cleans and formats data for Prophet  
- Trains a time series model on closing prices  
- Forecasts daily prices for the next 365 days  
- Displays interactive forecast plots  

## 🛠️ Technologies Used

- yfinance — for stock data extraction  
- Prophet — for time series forecasting  
- Plotly — for interactive visualization  

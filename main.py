import yfinance as yf
from prophet import Prophet
from prophet.plot import plot_plotly

# Extract data in a df
def data_extraction():
    # Get stock ticker (Ex. for Apple -> AAPL)
    ticker = input("Ticker: ").strip().upper()

    # Load data
    data = yf.download(ticker, start="2010-01-01", end="2025-01-01", auto_adjust = True)

    # Keep only the closing price
    df = data.reset_index()
    df = df[['Date', 'Close']]

    # Change column names (Required by prophet for training)
    df.columns = ['ds', 'y']

    # Remove all missing values
    df.dropna(inplace=True)

    return df

# Train model
def train(df):
    # Instantiating Prophet object
    model = Prophet()
    model.fit(df)

    # Predict for the next year on a daily basis
    future = model.make_future_dataframe(periods = 365, freq = 'D')
    forecast = model.predict(future)

    # Plot forecast
    fig = plot_plotly(model, forecast)
    fig.show()


if __name__ == "__main__":
    df = data_extraction()
    train(df)

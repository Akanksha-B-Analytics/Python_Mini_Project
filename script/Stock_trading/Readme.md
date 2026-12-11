📈 Stock Trading News Alert

About the Project

Stock Trading News Alert is a Python project that monitors daily stock price changes and retrieves related news articles when a specified price-change condition is met.

The project uses the Alpha Vantage API to fetch daily stock market data and the News API to collect the latest news articles about a company.

For this project, Tesla (TSLA) is used as the example stock.

🚀 Features

- Fetches daily stock prices using the Alpha Vantage API.
- Retrieves yesterday's closing price.
- Retrieves the previous day's closing price.
- Calculates the absolute difference between the two closing prices.
- Calculates the percentage change in stock price.
- Checks whether the percentage change meets the specified threshold.
- Fetches related company news using the News API.
- Extracts the first three news articles.
- Formats article headlines and descriptions using Python list comprehension.
- Uses environment variables to securely store API keys.

🛠️ Technologies & Concepts Used

1. Python

Used as the primary programming language to build the application.

2. APIs

Integrated two external APIs:

- Alpha Vantage API: Used to retrieve daily stock market data.
- News API: Used to fetch news articles related to the company.

3. Requests Library

Used the "requests" library to send HTTP GET requests to external APIs and retrieve JSON responses.

4. JSON Data Handling

Used the ".json()" method to convert API responses into Python dictionaries and extract the required information.

5. Environment Variables

Used Python's "os" module to retrieve API keys from environment variables instead of directly writing sensitive keys in the source code.

import os

STOCK_API_KEY = os.environ.get("stock_api_key")
NEWS_API_KEY = os.environ.get("news_api_key")

6. List Comprehension

Used list comprehension to extract stock price data from dictionaries and format news articles.

Example:

data_list = [value for (key, value) in data.items()]

7. Dictionary Manipulation

Accessed nested dictionary values to extract daily closing stock prices and news article details.

8. Mathematical Operations

Used:

- "abs()" to calculate the absolute price difference.
- Percentage calculations to determine stock price movement.
- Conditional statements to check the price-change threshold.

9. Python Slicing

Used list slicing to retrieve the first three news articles.

first_three_article = articles[:3]

10. String Formatting

Used f-strings to format article headlines and descriptions into readable text.

📦 Libraries Used

- "requests"
- "os" (Python standard library)

🔑 API Keys Required

This project requires two API keys:

1. Alpha Vantage API key: https://www.alphavantage.co/support/#api-key
2. News API key: https://newsapi.org/register

Set the following environment variables before running the program:

- "stock_api_key"
- "news_api_key"

Important: Never upload your API keys to GitHub. Keep them private using environment variables.

⚙️ Installation & Setup

Step 1: Clone the repository

git clone YOUR_REPOSITORY_URL

Step 2: Navigate to the project folder

cd stock-trading-news-alert

Step 3: Install the required library

pip install requests

Step 4: Configure environment variables

Set your Alpha Vantage and News API keys as environment variables.

Step 5: Run the Python program

python main.py

📚 What I Learned


Through this project, I practised and improved my understanding of:

- Working with third-party APIs.
- Sending HTTP requests using Python.
- Handling JSON responses.
- Extracting data from nested dictionaries.
- Using list comprehensions.
- Working with Python environment variables.
- Performing mathematical calculations in Python.
- Using conditional statements.
- Applying list slicing.
- Formatting strings using f-strings.
- Managing sensitive API credentials securely.

👨‍💻 Project Purpose

This project was created as a Python learning exercise to gain practical experience with API integration, data handling, environment variables, and Python programming concepts.

---

Disclaimer: This project is for educational purposes only and does not provide financial advice or investment recommendations.

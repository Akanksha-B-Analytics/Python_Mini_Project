"""
A Python-based stock market news alert system that tracks daily stock price
changes using the Alpha Vantage API and fetches the latest related news
articles using the News API.

Uses API integration, environment variables, and list comprehensions to
automate stock price monitoring and news retrieval.
"""

import requests
import os

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
NEWS_API_KEY = os.environ.get("news_api_key")

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_API_KEY = os.environ.get("stock_api_key")

stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY,
}

respond = requests.get(STOCK_ENDPOINT, params=stock_params)
data = respond.json()["Time Series (Daily)"]

data_list = [value for (key, value) in data.items()]

yesterday = data_list[0]
yesterday_closing_price = yesterday["4. close"]
print(yesterday_closing_price)

day_before_yesterday = data_list[1]
day_before_yesterday_closing_price = day_before_yesterday["4. close"]
print(day_before_yesterday_closing_price)

difference = abs(float(yesterday_closing_price) - float(day_before_yesterday_closing_price))
print(difference)

percentage = (difference / float(yesterday_closing_price)) * 100
print(percentage)

if percentage > 5 :
    news_params = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
    }

    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    articles = news_response.json()["articles"]
    print(articles)

    first_three_article = articles[:3]
    print(first_three_article)

formatted_article = [
    f"Headline:{article['title']}.\nBrief:{article['description']}."
    for article in first_three_article
]

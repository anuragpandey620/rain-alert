
from twilio.rest import Client


import requests
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_API_KEY ="3CHA0B3WELUE1JG4"
news_api_key = "920a923b548a473aa3b65f74b43905d1"
Twilio_sid = "AC41f53222e207dd5223b81c1a4d384b2a"
Twilio_auth = "e5425c65bd3253ed28c346735e782fe3"

    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
stock_parameter = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK_NAME,
    "apikey" : STOCK_API_KEY
}
response = requests.get(STOCK_ENDPOINT, params= stock_parameter)
#data = response.json()
#print(data)
# now after printing all  the data select the chosen data from json viewer.
data = response.json()["Time Series (Daily)"]
data_list = [value for (key,value) in data.items()] # we have use list comprehension.
yesterday_data = data_list[0]
yesterday_data_closing = yesterday_data["4. close"]
print(yesterday_data_closing)


#TODO 2. - Get the day before yesterday's closing stock price
day_before_yesterday_data = data_list[1]
day_before_yesterday_data_closing = day_before_yesterday_data["4. close"]
print(day_before_yesterday_data_closing)

#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
difference = abs(float(yesterday_data_closing) - float(day_before_yesterday_data_closing))
print(difference)
#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
diff_percentage = (difference / float(yesterday_data_closing))* 100
print(diff_percentage)
#TODO 5. - If TODO4 percentage is greater than 5 then print("Get News").
if diff_percentage > 2:
    news_parameter  = {
        "apiKey": news_api_key,
        "qInTitle" : COMPANY_NAME,  # this parameter is used to search for company news.
    }
    news_response = requests.get(NEWS_ENDPOINT, params=news_parameter)
    articles = news_response.json()["articles"]
    print(articles)

# instead of getting all the article pick only three.

    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

#TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.
    three_articles = articles[:2]
    print(three_articles)
#TODO 7. - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation


    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 

#TODO 8. - Create a new list of the first 3 article's headline and description using list comprehension.
    formatted = [f"Headline : {articles['title']}.\n Brief : {articles['description']}"for articles in three_articles]
    print(formatted)
#TODO 9. - Send each article as a separate message via Twilio.
    client = Client(Twilio_sid ,Twilio_auth)
    for article in formatted :
        messages = client.messages.create(
            body=  article,
            from_="+15167306982",
            to = "6206537740"
        )


#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""


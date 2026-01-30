import requests
from datetime import datetime, timedelta
from twilio.rest import Client
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
acc_sid = YOUR TWILIO ACC SID
auth_token = YOUR TWILIO AUTH TOKEN
client = Client(acc_sid,auth_token)


STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

#step -1

tdy = (datetime.now() - timedelta(days=4)).strftime("%Y-%m-%d")
ydy = (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d")


para={
    "function":"TIME_SERIES_DAILY",
    "symbol":"TSLA",
    "apikey":YOUR API KEY
}
response_1 = requests.get(url="https://www.alphavantage.co/query?",params=para)
response_1.raise_for_status()
st_data = response_1.json()["Time Series (Daily)"]
tdy_data = float(st_data[tdy]["1. open"])
st_change = tdy_data/20
ydy_data = float(st_data[ydy]["4. close"])
if tdy_data>ydy_data and tdy_data-ydy_data>=5:
    print("Get News")
elif tdy_data<ydy_data and ydy_data-tdy_data>=5:
    print("Get News")
else:
    print("No Change")

#step -2

para_1 = {
    "q":"tesla",
    "language":"en",
    "apiKey":YOUR API KEY

}
response_2 =requests.get(url="https://newsapi.org/v2/everything",params=para_1)
response_2.raise_for_status()
news_data = response_2.json()["articles"][0]["description"]

message = client.messages.create(
    body=news_data,
    from_=YOUR TWILIO REGISTERED PHONE NUMBER,
    to=YOUR PHONE NUMBER
)
print(message.status)








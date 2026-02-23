import requests
from datetime import datetime, timedelta
from pprint import pprint


def days_ago(days):
    days_ago = datetime.now() - timedelta(days=days)
    return days_ago.timestamp()


from_date = int(days_ago(0))

url = 'https://practicum.yandex.ru/api/user_api/homework_statuses/'
headers = {
    'Authorization': 'OAuth y0__xDd54wnGJG5GCC_8cvCFm1LnlMQRbj8wfUduvDplRFl6m26'
}
payload = {'from_date': from_date}

homework_statuses = requests.get(url, headers=headers, params=payload)

# Печатаем ответ API в формате JSON
# print(homework_statuses.text)

pprint(homework_statuses.json())

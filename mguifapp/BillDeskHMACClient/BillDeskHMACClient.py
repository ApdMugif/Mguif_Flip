import jwt
import json
import requests
from pytz import timezone
from datetime import datetime


with open("mguifapp/BillDeskHMACClient/config/config.json") as json_data_file:
    config = json.load(json_data_file)

url = "https://pguat.billdesk.io/payments/ve1_2/orders/create"

now = datetime.now(timezone('Asia/Kolkata'))

def createISO8601Timestamp(dateTimeZone):
    takeLastTwoDigit = dateTimeZone[-2:]
    removeLastTwoDigit = dateTimeZone[:-2]
    newDateTimeZone = removeLastTwoDigit + ":" + takeLastTwoDigit
    return newDateTimeZone

newDateTimeZone = createISO8601Timestamp(now.strftime('%Y-%m-%dT%H:%M:%S%z'))

headers = {
    "Content-Type": "application/jose",
    "Accept": "application/jose",
    "BD-Traceid": now.strftime("%Y%m%d%H%M%S%m"),
    "BD-Timestamp": now.strftime("%Y%m%d%H%M%S")
}

defaultHeaders = {
    "clientid": config['ClientID']
}

payload = {
    "mercid": config['MerchantID'],
    "orderid": "ORD"+now.strftime("%Y%m%d%H%M%S%m"),
    "amount": "300.00",
    "order_date": newDateTimeZone,
    "currency": "356",
    "ru": "https://services.billdesk.com/payment/process",
    "additional_info":
    {
        "additional_info1": "Details1",
        "additional_info2": "Details2"
    },
    "itemcode": "DIRECT",
    "device":
    {
        "init_channel": "internet",
        "ip": "172.25.10.45",
        "mac": "00-E0-4C-EE-A6-DF",
        "imei": "990000112233445",
        "user_agent": "Mozilla/5.0",
        "accept_header": "text/html",
        "fingerprintid": "61b12c18b5d0cf901be34a23ca64bb19"
    }
}

secretKey = config['SecretKey']

token = jwt.encode(
    payload, secretKey, algorithm="HS256", headers=defaultHeaders)

print("JWT Request:", token)

response = requests.post(url, data=token, headers=headers)

print("Status Code", response.status_code)
print("PG Encrypted Response :", response.text)

responseJson = jwt.decode(
    response.text, secretKey, algorithms="HS256")

print("PG Decrypted Response:", responseJson)


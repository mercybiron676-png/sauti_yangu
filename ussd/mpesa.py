import base64
import os
from datetime import datetime

import requests

BASE = 'https://sandbox.safaricom.co.ke'


def get_token():
    r = requests.get(
        f'{BASE}/oauth/v1/generate?grant_type=client_credentials',
        auth=(os.getenv('MPESA_CONSUMER_KEY'), os.getenv('MPESA_CONSUMER_SECRET')),
        timeout=20,
    )
    r.raise_for_status()
    return r.json()['access_token']


def stk_push(phone, amount):
    shortcode = os.getenv('MPESA_SHORTCODE')
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    password = base64.b64encode(
        f"{shortcode}{os.getenv('MPESA_PASSKEY')}{timestamp}".encode()
    ).decode()
    payload = {
        'BusinessShortCode': shortcode,
        'Password': password,
        'Timestamp': timestamp,
        'TransactionType': 'CustomerPayBillOnline',
        'Amount': amount,
        'PartyA': phone,
        'PartyB': shortcode,
        'PhoneNumber': phone,
        'CallBackURL': os.getenv('MPESA_CALLBACK_URL'),
        'AccountReference': 'SautiYangu',
        'TransactionDesc': 'Donation',
    }
    r = requests.post(
        f'{BASE}/mpesa/stkpush/v1/processrequest',
        json=payload,
        headers={'Authorization': f'Bearer {get_token()}'},
        timeout=30,
    )
    return r.json()
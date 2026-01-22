# rates/services.py
import requests
from datetime import timedelta
from django.utils import timezone
from .models import USDRateRequest

CBR_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
MIN_INTERVAL = timedelta(seconds=10)

def get_usd_rate():
    last_request = USDRateRequest.objects.first()

    if last_request:
        if timezone.now() - last_request.requested_at < MIN_INTERVAL:
            return last_request, False

    try:
        response = requests.get(CBR_URL, timeout=10)  
        response.raise_for_status()
        data = response.json()
        rate = data["Valute"]["USD"]["Value"]
    except requests.RequestException:
        if last_request:
            return last_request, False
        else:
            raise ValueError("API недоступно и данных нет")

    new_request = USDRateRequest.objects.create(rate=rate)
    return new_request, True

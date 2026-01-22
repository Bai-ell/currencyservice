# rates/services.py
import requests
from datetime import timedelta
from django.utils import timezone
from .models import USDRateRequest

CBR_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
MIN_INTERVAL = timedelta(seconds=10)
MAX_RECORDS = 10


def get_usd_rate():

    """
    Проверяет время последнего запроса курса USD.
    Если прошло меньше 10 секунд возвращает сохранённое значение.
    Запрашивает курс сохраняет его в БД и удаляет старые записи, оставляя только последние 10.
    Возвращает статус успешного получения курса.
    """

    last_request = USDRateRequest.objects.order_by('-requested_at').first()

    if last_request and timezone.now() - last_request.requested_at < MIN_INTERVAL:
        return False

    try:
        response = requests.get(CBR_URL, timeout=10)
        data = response.json()
        rate = data["Valute"]["USD"]["Value"]
    except (requests.RequestException, KeyError, ValueError):
        if last_request:
            return last_request, False
        raise ValueError("API недоступно и данных нет")

    USDRateRequest.objects.create(rate=rate)
    ids_to_keep = (
        USDRateRequest.objects
        .order_by('-requested_at')
        .values_list('id', flat=True)[:MAX_RECORDS]
    )

    USDRateRequest.objects.exclude(id__in=ids_to_keep).delete()

    return True

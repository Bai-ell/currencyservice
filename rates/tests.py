from django.test import TestCase
from django.urls import reverse
from .models import USDRateRequest

class USDRateEndpointTest(TestCase):
    def test_get_current_usd_returns_rate(self):
        """
        Проверяет, что endpoint /get-current-usd/ возвращает JSON с курсом
        и списком последних запросов.
        """
        # Создадим фиктивную запись в базе, чтобы endpoint вернул хотя бы одну
        USDRateRequest.objects.create(rate=90.50)

        response = self.client.get(reverse('get_current_usd'))
        self.assertEqual(response.status_code, 200)

        data = response.json()

        # Проверяем, что ключи есть
        self.assertIn("current_rate", data)
        self.assertIn("fetched_from_api", data)
        self.assertIn("last_requests", data)

        # Проверяем, что last_requests содержит хотя бы одну запись
        self.assertGreaterEqual(len(data["last_requests"]), 1)
        self.assertEqual(float(data["last_requests"][0]["rate"]), 90.50)

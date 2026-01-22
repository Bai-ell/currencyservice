from django.http import JsonResponse
from .service import get_usd_rate
from .models import USDRateRequest

def get_current_usd(request):
    fetched_from_api = get_usd_rate()

    last_requests = USDRateRequest.objects.all()

    return JsonResponse({
        "fetched_from_api": fetched_from_api,
        "last_requests": [
            {
                "rate": float(item.rate),
                "requested_at": item.requested_at.isoformat()
            }
            for item in last_requests
        ]
    })

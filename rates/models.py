from django.db import models




class USDRateRequest(models.Model):
    rate = models.DecimalField(max_digits=10, decimal_places=4)
    requested_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-requested_at']

    def __str__(self):
        return f"{self.rate} ({self.requested_at})"

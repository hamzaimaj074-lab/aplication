from django.db import models

class SensorData(models.Model):
    temp = models.FloatField()
    hum = models.FloatField()
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Temp: {self.temp} - Hum: {self.hum}"
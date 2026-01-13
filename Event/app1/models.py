from django.db import models
class Events(models.Model):
    event_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    event_date = models.DateField(auto_now=True)
    description = models.TextField()
    def __str__(self):
        return self.event_name


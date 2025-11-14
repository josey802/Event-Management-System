from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Event(models.Model):
  name = models.CharField(max_length=250)
  description = models.TextField()
  start_date = models.DateTimeField()
  end_date = models.DateTimeField()
  location = models.CharField(max_length=250)
  capacity = models.PositiveIntegerField()
  organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events')


  def __str__(self):
    return self.name
  
  def seats_left(self):
    return self.capacity - self.registration.count()

class Registration(models.Model):
  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='registrations') #a registration should belong to a user
  event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='eventregister') #a registration should belong to an event
  registered_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return f"{self.user} | {self.event}"

  class Meta:
    unique_together = ('user', 'event')
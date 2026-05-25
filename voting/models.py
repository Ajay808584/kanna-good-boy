from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Election Model
class Election(models.Model):
    title = models.CharField(max_length=200)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_active = models.BooleanField(default=False)

    def is_open(self):
        now = timezone.now()
        return self.is_active and self.start_time <= now <= self.end_time

    def __str__(self):
        return self.title


# Candidate Model
from django.db import models

class Candidate(models.Model):
    name = models.CharField(max_length=100)
    votes = models.IntegerField(default=0)
    image = models.URLField(blank=True, null=True)   # ✅ ADD THIS

    def __str__(self):
        return self.name

# Vote Model
class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    voted_at = models.DateTimeField(auto_now_add=True)
class Party(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

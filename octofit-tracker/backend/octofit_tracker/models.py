from django.db import models
from django.contrib.auth.models import AbstractUser


class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    email = models.EmailField(unique=True)
    team_name = models.CharField(max_length=100, null=True, blank=True)


class Activity(models.Model):
    user = models.CharField(max_length=150)  # store username
    type = models.CharField(max_length=50)
    duration = models.PositiveIntegerField()  # in minutes
    distance = models.FloatField()  # in km
    timestamp = models.DateTimeField(auto_now_add=True)


class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()


class Leaderboard(models.Model):
    user = models.CharField(max_length=150)  # store username
    points = models.PositiveIntegerField()

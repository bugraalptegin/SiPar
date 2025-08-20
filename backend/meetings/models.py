from django.db import models
from agents.models import Agent
class Meeting(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateTimeField()
    agents = models.ManyToManyField(Agent, related_name='meetings')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
class Vote(models.Model):
    meeting = models.ForeignKey(Meeting, related_name='votes', on_delete=models.CASCADE)
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    choice = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
class Transcript(models.Model):
    meeting = models.ForeignKey(Meeting, related_name='transcripts', on_delete=models.CASCADE)
    agent = models.ForeignKey(Agent, null=True, blank=True, on_delete=models.SET_NULL)
    speaker_role = models.CharField(max_length=10, choices=[('user','User'),('assistant','Assistant'),('system','System')], default='user')
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

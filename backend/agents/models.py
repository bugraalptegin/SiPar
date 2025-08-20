from django.db import models


class Faction(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=7, default="#000000")
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Ideology(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Agent(models.Model):
    name = models.CharField(max_length=100)
    model_name = models.CharField(max_length=200, default='openai/gpt-4o')
    faction = models.ForeignKey(Faction, on_delete=models.SET_NULL, null=True, blank=True)
    ideology = models.ForeignKey(Ideology, on_delete=models.SET_NULL, null=True, blank=True)
    persona = models.TextField(default='You are an AI agent.')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        skeptical_block = (
            "\n"
            "Always remain skeptical, question decisions, and justify your responses with clear reasoning."
        )
        if self.persona and skeptical_block not in self.persona:
            self.persona += skeptical_block
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

from django.db import models
from django.contrib.auth.models import User


class Bot(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bots'
    )

    def __str__(self):
        return self.name


class Scenario(models.Model):
    bot = models.ForeignKey(
        Bot,
        on_delete=models.CASCADE,
        related_name='scenarios'
    )
    name = models.CharField(max_length=255)
    data = models.JSONField()

    def __str__(self):
        return self.name


class ScenarioStep(models.Model):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name='steps'
    )
    order = models.PositiveIntegerField()
    data = models.JSONField()

    def __str__(self):
        return f'{self.scenario.name} - {self.order}'


class BotSettings(models.Model):
    bot = models.OneToOneField(
        Bot,
        on_delete=models.CASCADE,
        related_name='settings'
    )
    settings = models.JSONField(default=dict)

    def __str__(self):
        return f'Settings for {self.bot.name}'

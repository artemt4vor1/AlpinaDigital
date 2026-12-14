from django.contrib import admin
from .models import Bot, BotSettings, Scenario, ScenarioStep

admin.site.register(Bot)
admin.site.register(BotSettings)
admin.site.register(Scenario)
admin.site.register(ScenarioStep)

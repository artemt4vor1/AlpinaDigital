from rest_framework import serializers
from .models import Bot, BotSettings, Scenario, ScenarioStep


class BotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bot
        fields = '__all__'


class BotSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BotSettings
        fields = '__all__'


class ScenarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scenario
        fields = '__all__'


class ScenarioStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScenarioStep
        fields = '__all__'

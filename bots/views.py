from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Bot, Scenario, ScenarioStep
from .serializers import (
    BotSerializer,
    ScenarioSerializer,
    ScenarioStepSerializer
)
from .services import generate_gpt_response


class BotViewSet(viewsets.ModelViewSet):
    queryset = Bot.objects.all()
    serializer_class = BotSerializer

    @action(detail=True, methods=['post'], url_path='generate-response')
    def generate_response(self, request, pk=None):
        bot = self.get_object()

        prompt = request.data.get('prompt')

        if not prompt:
            return Response(
                {'error': 'РџРѕР»Рµ prompt РѕР±СЏР·Р°С‚РµР»СЊРЅРѕ.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        answer = generate_gpt_response(prompt)

        return Response({
            'bot_id': bot.id,
            'prompt': prompt,
            'response': answer
        })


class ScenarioViewSet(viewsets.ModelViewSet):
    queryset = Scenario.objects.all()
    serializer_class = ScenarioSerializer


class ScenarioStepViewSet(viewsets.ModelViewSet):
    serializer_class = ScenarioStepSerializer

    def get_queryset(self):
        return ScenarioStep.objects.filter(
            scenario_id=self.kwargs['scenario_id']
        )

    def perform_create(self, serializer):
        scenario = get_object_or_404(
            Scenario,
            pk=self.kwargs['scenario_id']
        )
        serializer.save(scenario=scenario)

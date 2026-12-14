from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BotViewSet, ScenarioViewSet, ScenarioStepViewSet

router = DefaultRouter()
router.register(r'bots', BotViewSet)
router.register(r'scenarios', ScenarioViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path(
        'scenarios/<int:scenario_id>/steps/',
        ScenarioStepViewSet.as_view({
            'get': 'list',
            'post': 'create'
        }),
        name='scenario-steps'
    ),
    path(
        'scenarios/<int:scenario_id>/steps/<int:pk>/',
        ScenarioStepViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy'
        }),
        name='scenario-step-detail'
    ),
]

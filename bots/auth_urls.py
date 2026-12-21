from django.urls import path

from .auth_views import (
    home,
    RegisterView,
    LoginView,
    LogoutView,
    protected_page,
)

urlpatterns = [
    path('', home, name='home'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('protected/', protected_page, name='protected'),
]

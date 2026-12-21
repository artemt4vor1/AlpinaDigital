from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegisterForm


def home(request):
    return render(request, 'bots/home.html', {
        'login_form': AuthenticationForm(),
        'register_form': RegisterForm(),
    })


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'bots/home.html'
    success_url = reverse_lazy('login')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['register_form'] = context.pop('form')
        context['login_form'] = AuthenticationForm()
        return context


class LoginView(auth_views.LoginView):
    template_name = 'bots/home.html'
    authentication_form = AuthenticationForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['login_form'] = context.pop('form')
        context['register_form'] = RegisterForm()
        return context


class LogoutView(auth_views.LogoutView):
    next_page = reverse_lazy('home')


@login_required
def protected_page(request):
    return render(request, 'bots/protected.html')

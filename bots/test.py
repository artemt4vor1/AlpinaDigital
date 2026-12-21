import pytest
from django.contrib.auth.models import User
from django.urls import reverse


@pytest.mark.django_db
def test_home_page(client):
    response = client.get(reverse('home'))

    assert response.status_code == 200


@pytest.mark.django_db
def test_protected_page_redirects_anonymous_user(client):
    response = client.get(reverse('protected'))

    assert response.status_code == 302
    assert '/login/' in response.url


@pytest.mark.django_db
def test_protected_page_for_authenticated_user(client):
    user = User.objects.create_user(
        username='test_user',
        password='TestPassword123!'
    )
    client.force_login(user)

    response = client.get(reverse('protected'))

    assert response.status_code == 200

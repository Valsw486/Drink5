from django.urls import path
from . import views

app_name = 'greg'

urlpatterns = [
    path('', views.home, name='home'),
]
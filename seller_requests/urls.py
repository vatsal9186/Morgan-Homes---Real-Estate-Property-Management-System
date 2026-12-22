from django.urls import path

from . import views

app_name = 'seller_requests'

urlpatterns = [
    path('', views.index, name='index'),
]

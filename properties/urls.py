from django.urls import path

from . import views

app_name = 'properties'

urlpatterns = [
    path('', views.property_list, name='list'),
    path('buy/', views.buy_properties, name='buy'),
    path('rent/', views.rent_properties, name='rent'),
    path('<slug:slug>/', views.property_detail, name='detail'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view),
    path('numbers/', views.numbers_view),
    path('register/', views.register_view),
    path('programmer-day/', views.programmer_day_view),
]
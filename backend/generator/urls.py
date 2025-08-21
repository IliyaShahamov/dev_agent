from django.urls import path
from core import views 

urlpatterns = [
    path('', views.index, name='index'),  # Frontend page
    path('generate/', views.generate_code, name='generate'),  # API endpoint
]

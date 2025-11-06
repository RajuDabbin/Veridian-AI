from django.urls import path
from .views import predict_plant, chatbot

urlpatterns = [
    path('predict/', predict_plant),
    path('chatbot/', chatbot),
]

from django.urls import path
from . import views

app_name = 'contact'  # ← ВАЖНО!

urlpatterns = [
    path('send/', views.send_message, name='send_message'),
    path('success/', views.message_success, name='message_success'),
    path('list/', views.message_list, name='message_list'),
]
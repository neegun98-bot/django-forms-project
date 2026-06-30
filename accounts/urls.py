from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = 'accounts'  # ← ЭТО ВАЖНО!

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('profile/', views.profile, name='profile'),  # ← ЭТОТ МАРШРУТ ЕСТЬ!
]
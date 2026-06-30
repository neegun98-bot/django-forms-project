from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),   # ← ЭТА СТРОКА ВАЖНА
    path('contact/', include('contact.urls')),
]
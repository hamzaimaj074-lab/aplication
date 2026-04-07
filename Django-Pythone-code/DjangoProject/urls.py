from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('update/', views.update_sensor_data),
    path('get_latest_data/', views.get_latest_data),
]
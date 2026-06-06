from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('robots/<int:robot_id>/', views.robot_detail, name='robot_detail'),
    path('robots/add/', views.robot_add, name='robot_add'),
    path('robots/<int:robot_id>/delete/', views.robot_delete, name='robot_delete'),
]

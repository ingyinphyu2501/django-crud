from django.urls import path

from . import views

urlpatterns = [
    path('', views.list, name='list'),
    path('new/', views.new, name='new'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/confirm/<int:id>/', views.delete_confirm, name='delete_confirm'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
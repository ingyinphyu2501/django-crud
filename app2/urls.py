from django.urls import path

from . import views

urlpatterns = [
    path('medicine/', views.medicine_list, name='medicine_list'),
    path('medicine/new/', views.medicine_new, name='medicine_new'),
    path('medicine/update/<int:id>/', views.medicine_update, name='medicine_update'),
    path('medicine/delete/confirm/<int:id>/', views.medicine_delete_confirm, name='medicine_delete_confirm'),
    path('medicine/delete/<int:id>/', views.medicine_delete, name='medicine_delete'),
]
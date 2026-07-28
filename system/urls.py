# system/urls.py

from django.urls import path
from . import views

app_name = 'system'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/create/', views.patient_create, name='patient_create'),
    path('patients/<int:pk>/', views.patient_detail, name='patient_detail'),
    path('patients/<int:pk>/update/', views.patient_update, name='patient_update'),
    path('patients/<int:pk>/delete/', views.patient_delete, name='patient_delete'),
    path('search/', views.search_patients, name='search_patients'),
    path('export/excel/', views.export_to_excel, name='export_excel'),
    path('export/filtered/', views.export_filtered_excel, name='export_filtered_excel'),
]
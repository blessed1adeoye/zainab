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

        # Monthly Data
    path('monthly/', views.monthly_list, name='monthly_list'),
    path('monthly/create/', views.monthly_create, name='monthly_create'),
    path('monthly/<int:pk>/', views.monthly_detail, name='monthly_detail'),
    path('monthly/<int:pk>/update/', views.monthly_update, name='monthly_update'),
    path('monthly/<int:pk>/delete/', views.monthly_delete, name='monthly_delete'),
    path('monthly/export/excel/', views.export_monthly_excel, name='monthly_export_excel'),



    # DM and Foot Ulcer
    path('dm-foot-ulcer/', views.dm_fu_list, name='dm_fu_list'),
    path('dm-foot-ulcer/create/', views.dm_fu_create, name='dm_fu_create'),
    path('dm-foot-ulcer/<int:pk>/', views.dm_fu_detail, name='dm_fu_detail'),
    path('dm-foot-ulcer/<int:pk>/update/', views.dm_fu_update, name='dm_fu_update'),
    path('dm-foot-ulcer/<int:pk>/delete/', views.dm_fu_delete, name='dm_fu_delete'),
    path('dm-foot-ulcer/export/excel/', views.export_dm_fu_excel, name='dm_fu_export_excel'),

]
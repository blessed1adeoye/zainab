from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['id', 'sex', 'age', 'age_unit', 'outcome', 'immunization_status', 'reason_for_seeking', 'created_at']
    list_filter = ['sex', 'outcome', 'age_unit', 'social_economic_status', 'religion', 'immunization_status', 'reason_for_seeking']
    search_fields = ['place_of_residence', 'mother_occupation', 'father_occupation']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Demographic Characteristics', {
            'fields': ('place_of_residence', 'number_of_household_members', 
                      'number_of_siblings', 'social_economic_status', 'religion')
        }),
        ('Patient Information', {
            'fields': ('age', 'age_unit', 'sex', 'weight_on_admission')
        }),
        ('Parents\' Information', {
            'fields': ('mother_age', 'father_age', 'mother_occupation', 'father_occupation',
                      'mother_tribe', 'father_tribe', 'mother_education_level', 'father_education_level')
        }),
        ('Symptoms', {
            'fields': ('fever', 'repeated_convulsion', 'coma', 'vomiting', 'diarrhea',
                      'headache', 'loss_of_appetite', 'other_symptoms')
        }),
        ('Dates', {
            'fields': ('date_of_onset', 'date_arrived_hospital', 'date_tested_for_malaria', 'date_discharged')
        }),
        ('Health Seeking & Immunization', {
            'fields': ('reason_for_seeking', 'immunization_status')
        }),
        ('Comorbidities', {
            'fields': ('severe_anaemia', 'cerebral_malaria', 'respiratory_distress',
                      'bacterial_infections', 'coma_comorbidity', 'pneumonia',
                      'severe_acute_malnutrition', 'haemoglobinuria', 'gastroenteritis',
                      'pallor', 'hypoglycaemia', 'cerebral_meningitis', 'other_comorbidities')
        }),
        ('Outcome', {
            'fields': ('outcome',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
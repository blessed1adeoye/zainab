from django import forms
from .models import Patient, MonthlyData
from .models import DM_and_FU

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        exclude = ['created_at', 'updated_at']
        widgets = {
            'date_of_onset': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_arrived_hospital': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_tested_for_malaria': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_discharged': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'other_symptoms': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Specify other symptoms...'}),
            'other_comorbidities': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Specify other comorbidities...'}),
            'place_of_residence': forms.TextInput(attrs={'class': 'form-control'}),
            'number_of_household_members': forms.NumberInput(attrs={'class': 'form-control'}),
            'number_of_siblings': forms.NumberInput(attrs={'class': 'form-control'}),
            'social_economic_status': forms.Select(attrs={'class': 'form-select'}),
            'religion': forms.Select(attrs={'class': 'form-select'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter age'}),
            'age_unit': forms.Select(attrs={'class': 'form-select'}),
            'sex': forms.Select(attrs={'class': 'form-select'}),
            'weight_on_admission': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'mother_age': forms.NumberInput(attrs={'class': 'form-control'}),
            'father_age': forms.NumberInput(attrs={'class': 'form-control'}),
            'mother_occupation': forms.TextInput(attrs={'class': 'form-control'}),
            'father_occupation': forms.TextInput(attrs={'class': 'form-control'}),
            'mother_tribe': forms.TextInput(attrs={'class': 'form-control'}),
            'father_tribe': forms.TextInput(attrs={'class': 'form-control'}),
            'mother_education_level': forms.Select(attrs={'class': 'form-select'}),
            'father_education_level': forms.Select(attrs={'class': 'form-select'}),
            'reason_for_seeking': forms.Select(attrs={'class': 'form-select'}),
            'immunization_status': forms.Select(attrs={'class': 'form-select'}),
            'outcome': forms.Select(attrs={'class': 'form-select'}),
            'lag_days': forms.NumberInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to checkbox fields
        checkbox_fields = ['fever', 'repeated_convulsion', 'coma', 'vomiting', 
                          'diarrhea', 'headache', 'loss_of_appetite',
                          'severe_anaemia', 'cerebral_malaria', 'respiratory_distress',
                          'bacterial_infections', 'coma_comorbidity', 'pneumonia',
                          'severe_acute_malnutrition', 'haemoglobinuria', 'gastroenteritis',
                          'pallor', 'hypoglycaemia', 'cerebral_meningitis']
        
        for field_name in checkbox_fields:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs['class'] = 'form-check-input'
    
    def clean(self):
        cleaned_data = super().clean()
        date_of_onset = cleaned_data.get('date_of_onset')
        date_arrived_hospital = cleaned_data.get('date_arrived_hospital')
        date_tested_for_malaria = cleaned_data.get('date_tested_for_malaria')
        date_discharged = cleaned_data.get('date_discharged')
        
        if date_of_onset and date_arrived_hospital:
            if date_arrived_hospital < date_of_onset:
                raise forms.ValidationError(
                    "Date arrived at hospital cannot be before date of onset of symptoms."
                )
        
        if date_tested_for_malaria and date_of_onset:
            if date_tested_for_malaria < date_of_onset:
                raise forms.ValidationError(
                    "Date tested for malaria cannot be before date of onset of symptoms."
                )
        
        if date_discharged and date_arrived_hospital:
            if date_discharged < date_arrived_hospital:
                raise forms.ValidationError(
                    "Date discharged cannot be before date arrived at hospital."
                )
        
        return cleaned_data


#================================================

class MonthlyDataForm(forms.ModelForm):
    class Meta:
        model = MonthlyData
        fields = ['year', 'month', 'total', 'cs']
        widgets = {
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2026'}),
            'month': forms.Select(attrs={'class': 'form-select'}),
            'total': forms.NumberInput(attrs={'class': 'form-control'}),
            'cs': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.required = True




# ==========================================================
# DM AND FOOT ULCER FORM
# ==========================================================

class DMAndFUForm(forms.ModelForm):

    class Meta:
        model = DM_and_FU

        fields = [
            'hospital_number',
            'date_reported_diabetes',
            'date_reported_foot_ulcer',
        ]

        widgets = {
            'hospital_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Hospital Number',
                'autocomplete': 'off',
            }),

            'date_reported_diabetes': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),

            'date_reported_foot_ulcer': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
        }

    def clean_hospital_number(self):
        hospital_number = self.cleaned_data['hospital_number'].strip()

        if not hospital_number:
            raise forms.ValidationError(
                "Hospital Number is required."
            )

        return hospital_number

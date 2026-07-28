# system/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count, Q, Avg
from datetime import datetime, timedelta
from django.http import HttpResponse
from .models import Patient
from .forms import PatientForm
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def dashboard(request):
    # Get statistics
    total_patients = Patient.objects.count()
    alive_patients = Patient.objects.filter(outcome='alive').count()
    death_patients = Patient.objects.filter(outcome='death').count()
    
    # Calculate mortality rate
    mortality_rate = (death_patients / total_patients * 100) if total_patients > 0 else 0
    
    # Recent patients (last 7 days)
    week_ago = datetime.now().date() - timedelta(days=7)
    recent_patients = Patient.objects.filter(created_at__date__gte=week_ago).count()
    
    # Gender distribution
    male_count = Patient.objects.filter(sex='male').count()
    female_count = Patient.objects.filter(sex='female').count()
    
    # Immunization statistics
    immunized_count = Patient.objects.filter(immunization_status='immunized').count()
    not_immunized_count = Patient.objects.filter(immunization_status='not_immunized').count()
    immunization_percentage = (immunized_count / total_patients * 100) if total_patients > 0 else 0
    
    # Referral statistics
    referred_count = Patient.objects.filter(reason_for_seeking='referred').count()
    not_referred_count = Patient.objects.filter(reason_for_seeking='not_referred').count()
    referral_percentage = (referred_count / total_patients * 100) if total_patients > 0 else 0
    
    # Common symptoms
    symptom_counts = {
        'Fever': Patient.objects.filter(fever=True).count(),
        'Convulsion': Patient.objects.filter(repeated_convulsion=True).count(),
        'Coma': Patient.objects.filter(coma=True).count(),
        'Vomiting': Patient.objects.filter(vomiting=True).count(),
        'Diarrhea': Patient.objects.filter(diarrhea=True).count(),
        'Headache': Patient.objects.filter(headache=True).count(),
        'Loss of appetite': Patient.objects.filter(loss_of_appetite=True).count(),
    }
    
    # Common comorbidities
    comorbidity_counts = {
        'Severe anaemia': Patient.objects.filter(severe_anaemia=True).count(),
        'Cerebral malaria': Patient.objects.filter(cerebral_malaria=True).count(),
        'Respiratory distress': Patient.objects.filter(respiratory_distress=True).count(),
        'Pneumonia': Patient.objects.filter(pneumonia=True).count(),
        'Malnutrition': Patient.objects.filter(severe_acute_malnutrition=True).count(),
    }
    
    # Average delay in seeking care
    patients_with_delay = []
    for patient in Patient.objects.all():
        delay = patient.get_delay_days()
        if delay is not None:
            patients_with_delay.append(delay)
    
    avg_delay = sum(patients_with_delay) / len(patients_with_delay) if patients_with_delay else 0
    
    # Monthly trends (last 6 months)
    monthly_data = []
    for i in range(6):
        month_date = datetime.now().date() - timedelta(days=30*i)
        month_start = month_date.replace(day=1)
        if i == 0:
            month_end = datetime.now().date()
        else:
            next_month = month_start.replace(day=28) + timedelta(days=4)
            month_end = next_month - timedelta(days=next_month.day)
        
        count = Patient.objects.filter(
            created_at__date__gte=month_start,
            created_at__date__lte=month_end
        ).count()
        
        monthly_data.append({
            'month': month_start.strftime('%B'),
            'count': count
        })
    
    # Recent records for dashboard
    recent_records = Patient.objects.all()[:5]
    
    context = {
        'total_patients': total_patients,
        'alive_patients': alive_patients,
        'death_patients': death_patients,
        'mortality_rate': round(mortality_rate, 1),
        'recent_patients': recent_patients,
        'male_count': male_count,
        'female_count': female_count,
        'male_percentage': round((male_count / total_patients * 100) if total_patients > 0 else 0, 1),
        'female_percentage': round((female_count / total_patients * 100) if total_patients > 0 else 0, 1),
        'immunized_count': immunized_count,
        'not_immunized_count': not_immunized_count,
        'immunization_percentage': round(immunization_percentage, 1),
        'referred_count': referred_count,
        'not_referred_count': not_referred_count,
        'referral_percentage': round(referral_percentage, 1),
        'symptom_counts': symptom_counts,
        'comorbidity_counts': comorbidity_counts,
        'avg_delay': round(avg_delay, 1),
        'monthly_data': monthly_data,
        'recent_records': recent_records,
    }
    
    return render(request, 'system/dashboard.html', context)


def patient_list(request):
    patients = Patient.objects.all()
    paginator = Paginator(patients, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'system/patient_list.html', {'page_obj': page_obj})

def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient record created successfully!', extra_tags='success')
            return redirect('patient_list')
        else:
            messages.error(request, 'Please correct the errors below.', extra_tags='danger')
    else:
        form = PatientForm()
    return render(request, 'system/patient_form.html', {'form': form, 'action': 'Create'})

def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    delay_days = patient.get_delay_days()
    return render(request, 'system/patient_detail.html', {'patient': patient, 'delay_days': delay_days})

def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient record updated successfully!', extra_tags='success')
            return redirect('patient_detail', pk=patient.pk)
        else:
            messages.error(request, 'Please correct the errors below.', extra_tags='danger')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'system/patient_form.html', {'form': form, 'action': 'Update'})

def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient record deleted successfully!', extra_tags='success')
        return redirect('patient_list')
    return render(request, 'system/patient_confirm_delete.html', {'patient': patient})

def search_patients(request):
    query = request.GET.get('q', '')
    if query:
        patients = Patient.objects.filter(
            Q(place_of_residence__icontains=query) |
            Q(mother_occupation__icontains=query) |
            Q(father_occupation__icontains=query) |
            Q(mother_tribe__icontains=query) |
            Q(father_tribe__icontains=query)
        )
    else:
        patients = Patient.objects.all()
    
    paginator = Paginator(patients, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'system/patient_list.html', {'page_obj': page_obj, 'query': query})

def export_to_excel(request):
    """Export all patient data to Excel file"""
    # Create a new workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Patient Records"
    
    # Define headers
    headers = [
        'ID', 'Sex', 'Age', 'Age Unit', 'Weight (kg)', 'Residence', 
        'Household Members', 'Siblings', 'Social Status', 'Religion',
        "Mother's Age", "Father's Age", "Mother's Occupation", "Father's Occupation",
        "Mother's Tribe", "Father's Tribe", "Mother's Education", "Father's Education",
        'Fever', 'Convulsion', 'Coma', 'Vomiting', 'Diarrhea', 'Headache', 
        'Loss of Appetite', 'Other Symptoms',
        'Date of Onset', 'Date Arrived', 'Date Tested', 'Date Discharged',
        'Reason for Seeking', 'Immunization Status',
        'Severe Anaemia', 'Cerebral Malaria', 'Respiratory Distress', 
        'Bacterial Infections', 'Coma (Comorbidity)', 'Pneumonia', 
        'Severe Malnutrition', 'Haemoglobinuria', 'Gastroenteritis', 
        'Pallor', 'Hypoglycaemia', 'Cerebral Meningitis', 'Other Comorbidities',
        'Outcome', 'Delay (Days)', 'Created At', 'Updated At'
    ]
    
    # Style for headers
    header_font = Font(bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='4F46E5', end_color='4F46E5', fill_type='solid')
    header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
    
    # Get all patients
    patients = Patient.objects.all().order_by('-created_at')
    
    # Write data
    for row_idx, patient in enumerate(patients, 2):
        row_data = [
            patient.id,
            patient.get_sex_display(),
            patient.age,
            patient.get_age_unit_display(),
            float(patient.weight_on_admission),
            patient.place_of_residence,
            patient.number_of_household_members,
            patient.number_of_siblings,
            patient.get_social_economic_status_display(),
            patient.get_religion_display(),
            patient.mother_age,
            patient.father_age,
            patient.mother_occupation,
            patient.father_occupation,
            patient.mother_tribe,
            patient.father_tribe,
            patient.get_mother_education_level_display(),
            patient.get_father_education_level_display(),
            'Yes' if patient.fever else 'No',
            'Yes' if patient.repeated_convulsion else 'No',
            'Yes' if patient.coma else 'No',
            'Yes' if patient.vomiting else 'No',
            'Yes' if patient.diarrhea else 'No',
            'Yes' if patient.headache else 'No',
            'Yes' if patient.loss_of_appetite else 'No',
            patient.other_symptoms or '',
            patient.date_of_onset.strftime('%Y-%m-%d') if patient.date_of_onset else '',
            patient.date_arrived_hospital.strftime('%Y-%m-%d') if patient.date_arrived_hospital else '',
            patient.date_tested_for_malaria.strftime('%Y-%m-%d') if patient.date_tested_for_malaria else '',
            patient.date_discharged.strftime('%Y-%m-%d') if patient.date_discharged else '',
            patient.get_reason_for_seeking_display(),
            patient.get_immunization_status_display(),
            'Yes' if patient.severe_anaemia else 'No',
            'Yes' if patient.cerebral_malaria else 'No',
            'Yes' if patient.respiratory_distress else 'No',
            'Yes' if patient.bacterial_infections else 'No',
            'Yes' if patient.coma_comorbidity else 'No',
            'Yes' if patient.pneumonia else 'No',
            'Yes' if patient.severe_acute_malnutrition else 'No',
            'Yes' if patient.haemoglobinuria else 'No',
            'Yes' if patient.gastroenteritis else 'No',
            'Yes' if patient.pallor else 'No',
            'Yes' if patient.hypoglycaemia else 'No',
            'Yes' if patient.cerebral_meningitis else 'No',
            patient.other_comorbidities or '',
            patient.get_outcome_display(),
            patient.get_delay_days() or '',
            patient.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            patient.updated_at.strftime('%Y-%m-%d %H:%M:%S'),
        ]
        
        for col, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col, value=value)
            cell.alignment = Alignment(horizontal='left', vertical='center')
    
    # Auto-adjust column widths
    for col in range(1, len(headers) + 1):
        column_letter = get_column_letter(col)
        max_length = 0
        for row in range(1, ws.max_row + 1):
            cell_value = ws.cell(row=row, column=col).value
            if cell_value:
                max_length = max(max_length, len(str(cell_value)))
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Freeze the header row
    ws.freeze_panes = 'A2'
    
    # Create response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=malaria_patient_records_{datetime.now().strftime("%Y%m%d")}.xlsx'
    
    # Save workbook to response
    wb.save(response)
    return response

def export_filtered_excel(request):
    """Export filtered patient data to Excel"""
    # Get filter parameters
    outcome = request.GET.get('outcome', '')
    immunization = request.GET.get('immunization', '')
    sex = request.GET.get('sex', '')
    
    # Start with all patients
    patients = Patient.objects.all()
    
    # Apply filters
    if outcome:
        patients = patients.filter(outcome=outcome)
    if immunization:
        patients = patients.filter(immunization_status=immunization)
    if sex:
        patients = patients.filter(sex=sex)
    
    # Create workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Filtered Records"
    
    # Define headers (same as above)
    headers = [
        'ID', 'Sex', 'Age', 'Age Unit', 'Weight (kg)', 'Residence', 
        'Household Members', 'Siblings', 'Social Status', 'Religion',
        "Mother's Age", "Father's Age", "Mother's Occupation", "Father's Occupation",
        "Mother's Tribe", "Father's Tribe", "Mother's Education", "Father's Education",
        'Fever', 'Convulsion', 'Coma', 'Vomiting', 'Diarrhea', 'Headache', 
        'Loss of Appetite', 'Other Symptoms',
        'Date of Onset', 'Date Arrived', 'Date Tested', 'Date Discharged',
        'Reason for Seeking', 'Immunization Status',
        'Severe Anaemia', 'Cerebral Malaria', 'Respiratory Distress', 
        'Bacterial Infections', 'Coma (Comorbidity)', 'Pneumonia', 
        'Severe Malnutrition', 'Haemoglobinuria', 'Gastroenteritis', 
        'Pallor', 'Hypoglycaemia', 'Cerebral Meningitis', 'Other Comorbidities',
        'Outcome', 'Delay (Days)', 'Created At', 'Updated At'
    ]
    
    # Style for headers
    header_font = Font(bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='4F46E5', end_color='4F46E5', fill_type='solid')
    header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
    
    # Write data
    for row_idx, patient in enumerate(patients, 2):
        row_data = [
            patient.id,
            patient.get_sex_display(),
            patient.age,
            patient.get_age_unit_display(),
            float(patient.weight_on_admission),
            patient.place_of_residence,
            patient.number_of_household_members,
            patient.number_of_siblings,
            patient.get_social_economic_status_display(),
            patient.get_religion_display(),
            patient.mother_age,
            patient.father_age,
            patient.mother_occupation,
            patient.father_occupation,
            patient.mother_tribe,
            patient.father_tribe,
            patient.get_mother_education_level_display(),
            patient.get_father_education_level_display(),
            'Yes' if patient.fever else 'No',
            'Yes' if patient.repeated_convulsion else 'No',
            'Yes' if patient.coma else 'No',
            'Yes' if patient.vomiting else 'No',
            'Yes' if patient.diarrhea else 'No',
            'Yes' if patient.headache else 'No',
            'Yes' if patient.loss_of_appetite else 'No',
            patient.other_symptoms or '',
            patient.date_of_onset.strftime('%Y-%m-%d') if patient.date_of_onset else '',
            patient.date_arrived_hospital.strftime('%Y-%m-%d') if patient.date_arrived_hospital else '',
            patient.date_tested_for_malaria.strftime('%Y-%m-%d') if patient.date_tested_for_malaria else '',
            patient.date_discharged.strftime('%Y-%m-%d') if patient.date_discharged else '',
            patient.get_reason_for_seeking_display(),
            patient.get_immunization_status_display(),
            'Yes' if patient.severe_anaemia else 'No',
            'Yes' if patient.cerebral_malaria else 'No',
            'Yes' if patient.respiratory_distress else 'No',
            'Yes' if patient.bacterial_infections else 'No',
            'Yes' if patient.coma_comorbidity else 'No',
            'Yes' if patient.pneumonia else 'No',
            'Yes' if patient.severe_acute_malnutrition else 'No',
            'Yes' if patient.haemoglobinuria else 'No',
            'Yes' if patient.gastroenteritis else 'No',
            'Yes' if patient.pallor else 'No',
            'Yes' if patient.hypoglycaemia else 'No',
            'Yes' if patient.cerebral_meningitis else 'No',
            patient.other_comorbidities or '',
            patient.get_outcome_display(),
            patient.get_delay_days() or '',
            patient.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            patient.updated_at.strftime('%Y-%m-%d %H:%M:%S'),
        ]
        
        for col, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col, value=value)
            cell.alignment = Alignment(horizontal='left', vertical='center')
    
    # Auto-adjust column widths
    for col in range(1, len(headers) + 1):
        column_letter = get_column_letter(col)
        max_length = 0
        for row in range(1, ws.max_row + 1):
            cell_value = ws.cell(row=row, column=col).value
            if cell_value:
                max_length = max(max_length, len(str(cell_value)))
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Freeze the header row
    ws.freeze_panes = 'A2'
    
    # Create response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=filtered_patient_records_{datetime.now().strftime("%Y%m%d")}.xlsx'
    
    # Save workbook to response
    wb.save(response)
    return response
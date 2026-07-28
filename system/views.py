# system/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count, Q, Avg
from datetime import datetime, timedelta
from .models import Patient
from .forms import PatientForm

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
            return redirect('system:patient_list')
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
            return redirect('system:patient_detail', pk=patient.pk)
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
        return redirect('system:patient_list')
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
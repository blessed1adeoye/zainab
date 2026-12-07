from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Patient(models.Model):
    # Demographic Characteristics
    place_of_residence = models.CharField(max_length=200, verbose_name="Place of residence")
    number_of_household_members = models.IntegerField(
        validators=[MinValueValidator(1)], 
        verbose_name="Number of household members"
    )
    number_of_siblings = models.IntegerField(
        validators=[MinValueValidator(0)], 
        verbose_name="Number of siblings"
    )
    
    # Social Economic Status
    SOCIAL_ECONOMIC_CHOICES = [
        ('lower', 'Lower'),
        ('middle', 'Middle'),
    ]
    social_economic_status = models.CharField(
        max_length=20, 
        choices=SOCIAL_ECONOMIC_CHOICES,
        verbose_name="Social Economic status"
    )
    
    RELIGION_CHOICES = [
        ('christianity', 'Christianity'),
        ('islam', 'Islam'),
        ('traditional', 'Traditional'),
        ('other', 'Other'),
    ]
    religion = models.CharField(
        max_length=50, 
        choices=RELIGION_CHOICES,
        verbose_name="Religion"
    )
    
    # Patient Information
    AGE_UNITS = [
        ('days', 'Days'),
        ('months', 'Months'),
        ('years', 'Years'),
    ]
    age = models.IntegerField(validators=[MinValueValidator(0)], verbose_name="Age")
    age_unit = models.CharField(max_length=10, choices=AGE_UNITS, default='years', verbose_name="Age unit")
    lag_days = models.IntegerField(validators=[MinValueValidator(0)], verbose_name= "Lag Days")
    
    SEX_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    weight_on_admission = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Weight on admission (kg)"
    )
    
    # Parents' Information
    mother_age = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name="Mother's age"
    )
    father_age = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name="Father's age"
    )
    
    mother_occupation = models.CharField(max_length=100, verbose_name="Mother's occupation")
    father_occupation = models.CharField(max_length=100, verbose_name="Father's occupation")
    
    mother_tribe = models.CharField(max_length=100, verbose_name="Mother's tribe")
    father_tribe = models.CharField(max_length=100, verbose_name="Father's tribe")
    
    EDUCATION_CHOICES = [
        ('non', 'Non'),
        ('primary', 'Primary'),
        ('secondary', 'Secondary'),
        ('tertiary', 'Tertiary'),
    ]
    
    mother_education_level = models.CharField(
        max_length=20,
        choices=EDUCATION_CHOICES,
        verbose_name="Mother's education level"
    )
    father_education_level = models.CharField(
        max_length=20,
        choices=EDUCATION_CHOICES,
        verbose_name="Father's education level"
    )
    
    # Presented complaints or symptoms (Initial)
    fever = models.BooleanField(default=False, verbose_name="Fever/high temperature")
    repeated_convulsion = models.BooleanField(default=False, verbose_name="Repeated convulsion")
    coma = models.BooleanField(default=False, verbose_name="Coma/loss of consciousness")
    vomiting = models.BooleanField(default=False, verbose_name="Vomiting")
    diarrhea = models.BooleanField(default=False, verbose_name="Diarrhea")
    headache = models.BooleanField(default=False, verbose_name="Headache")
    loss_of_appetite = models.BooleanField(default=False, verbose_name="Loss of appetite")
    other_symptoms = models.CharField(max_length=200, blank=True, verbose_name="Other symptoms")
    
    # Dates
    date_of_onset = models.DateField(verbose_name="Date of onset of symptoms")
    date_arrived_hospital = models.DateField(verbose_name="Date arrived at the hospital")
    date_tested_for_malaria = models.DateField(
        null=True, 
        blank=True, 
        verbose_name="Date tested for malaria"
    )
    date_discharged = models.DateField(
        null=True, 
        blank=True, 
        verbose_name="Date discharged"
    )
    
    # Reason for seeking Health
    REFERRAL_CHOICES = [
        ('referred', 'Referred'),
        ('not_referred', 'Not Referred'),
    ]
    reason_for_seeking = models.CharField(
        max_length=20,
        choices=REFERRAL_CHOICES,
        default='not_referred',
        verbose_name="Reason for seeking Health"
    )
    
    # Immunization Status
    IMMUNIZATION_CHOICES = [
        ('immunized', 'Immunized'),
        ('not_immunized', 'Not Immunized'),
    ]
    immunization_status = models.CharField(
        max_length=20,
        choices=IMMUNIZATION_CHOICES,
        verbose_name="Immunization Status",
        default='not_immunized'
    )
    
    # Comorbidities
    severe_anaemia = models.BooleanField(default=False, verbose_name="Severe anaemia")
    cerebral_malaria = models.BooleanField(default=False, verbose_name="Cerebral malaria")
    respiratory_distress = models.BooleanField(default=False, verbose_name="Respiratory distress")
    bacterial_infections = models.BooleanField(default=False, verbose_name="Bacterial infections/sepsis")
    coma_comorbidity = models.BooleanField(default=False, verbose_name="Coma/loss of consciousness")
    pneumonia = models.BooleanField(default=False, verbose_name="Pneumonia")
    severe_acute_malnutrition = models.BooleanField(
        default=False, 
        verbose_name="Severe acute malnutrition"
    )
    haemoglobinuria = models.BooleanField(default=False, verbose_name="Haemoglobinuria")
    gastroenteritis = models.BooleanField(default=False, verbose_name="Gastroenteritis")
    pallor = models.BooleanField(default=False, verbose_name="Pallor/severely pale")
    hypoglycaemia = models.BooleanField(default=False, verbose_name="Hypoglycaemia")
    cerebral_meningitis = models.BooleanField(default=False, verbose_name="Cerebral meningitis/meningitis")
    other_comorbidities = models.TextField(blank=True, verbose_name="Other comorbidities")
    
    # Outcome
    OUTCOME_CHOICES = [
        ('alive', 'Alive'),
        ('death', 'Death'),
    ]
    outcome = models.CharField(max_length=10, choices=OUTCOME_CHOICES, verbose_name="Outcome")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Patient Record"
        verbose_name_plural = "Patient Records"
    
    def __str__(self):
        return f"{self.get_sex_display()} patient - {self.age} {self.age_unit} old (Record #{self.id})"
    
    def get_symptoms_list(self):
        symptoms = []
        if self.fever:
            symptoms.append("Fever")
        if self.repeated_convulsion:
            symptoms.append("Repeated convulsion")
        if self.coma:
            symptoms.append("Coma")
        if self.vomiting:
            symptoms.append("Vomiting")
        if self.diarrhea:
            symptoms.append("Diarrhea")
        if self.headache:
            symptoms.append("Headache")
        if self.loss_of_appetite:
            symptoms.append("Loss of appetite")
        if self.other_symptoms:
            symptoms.append(self.other_symptoms)
        return symptoms
    
    def get_comorbidities_list(self):
        comorbidities = []
        if self.severe_anaemia:
            comorbidities.append("Severe anaemia")
        if self.cerebral_malaria:
            comorbidities.append("Cerebral malaria")
        if self.respiratory_distress:
            comorbidities.append("Respiratory distress")
        if self.bacterial_infections:
            comorbidities.append("Bacterial infections")
        if self.coma_comorbidity:
            comorbidities.append("Coma")
        if self.pneumonia:
            comorbidities.append("Pneumonia")
        if self.severe_acute_malnutrition:
            comorbidities.append("Severe acute malnutrition")
        if self.haemoglobinuria:
            comorbidities.append("Haemoglobinuria")
        if self.gastroenteritis:
            comorbidities.append("Gastroenteritis")
        if self.pallor:
            comorbidities.append("Pallor")
        if self.hypoglycaemia:
            comorbidities.append("Hypoglycaemia")
        if self.cerebral_meningitis:
            comorbidities.append("Cerebral meningitis")
        return comorbidities
    
    def get_delay_days(self):
        """Calculate delay in seeking care"""
        if self.date_of_onset and self.date_arrived_hospital:
            return (self.date_arrived_hospital - self.date_of_onset).days
        return None



#################################################################

class MonthlyData(models.Model):
    MONTH_CHOICES = [
        (1, 'January'), (2, 'February'), (3, 'March'), (4, 'April'),
        (5, 'May'), (6, 'June'), (7, 'July'), (8, 'August'),
        (9, 'September'), (10, 'October'), (11, 'November'), (12, 'December'),
    ]
    year = models.IntegerField(
        validators=[MinValueValidator(2000), MaxValueValidator(2100)],
        verbose_name="Year"
    )
    month = models.IntegerField(
        choices=MONTH_CHOICES,
        verbose_name="Month"
    )
    total = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name="Total"
    )
    cs = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name="CS"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-year', '-month']
        unique_together = ('year', 'month')
        verbose_name = "Monthly Data"
        verbose_name_plural = "Monthly Data"

    def __str__(self):
        return f"{self.get_month_display()} {self.year} — Total: {self.total}, CS: {self.cs}"





# ==========================================================
# DIABETES MELLITUS AND FOOT ULCER
# ==========================================================

class DM_and_FU(models.Model):

    hospital_number = models.CharField(
        max_length=50,
        db_index=True,
        verbose_name="Hospital Number"
    )

    date_reported_diabetes = models.DateField(
        verbose_name="Date Reported / First Seen for Diabetes"
    )

    date_reported_foot_ulcer = models.DateField(
        null=True,
        blank=True,
        verbose_name="Date Reported / First Seen for Foot Ulcer"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "DM and Foot Ulcer Record"
        verbose_name_plural = "DM and Foot Ulcer Records"

    def __str__(self):
        return (
            f"{self.hospital_number} - "
            f"DM Record #{self.pk}"
        )

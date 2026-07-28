🏥 Malaria Data Collection System
https://img.shields.io/badge/Django-4.0+-green?style=for-the-badge&logo=django
https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python
https://img.shields.io/badge/Bootstrap-5.1-purple?style=for-the-badge&logo=bootstrap
https://img.shields.io/badge/SQLite-3-blue?style=for-the-badge&logo=sqlite
https://img.shields.io/badge/OpenPyXL-3.0+-orange?style=for-the-badge
https://img.shields.io/badge/License-MIT-red?style=for-the-badge

A comprehensive Django-based web application for collecting and analyzing pediatric malaria data to predict mortality risk in children under 5 years.

📋 Table of Contents
Overview

Features

Technology Stack

Installation

Quick Start

Project Structure

Database Models

User Interface

Export Functionality

API Endpoints

Screenshots

Contributing

License

📖 Overview
The Malaria Data Collection System is a specialized healthcare application designed for researchers and healthcare professionals to collect, manage, and analyze data on severe malaria cases in children under 5 years. The system focuses on:

📝 Comprehensive Data Collection: Captures demographic, clinical, and outcome data

⏰ Time Lag Analysis: Calculates delays between symptom onset and care-seeking

📊 Risk Prediction: Identifies predictors of mortality in severe malaria cases

📈 Data Visualization: Provides real-time analytics and trends

📥 Export Capabilities: Generates Excel reports for further analysis

✨ Features
🔐 Core Features
Feature	Description	Status
📝 Patient Registration	Complete data entry form with all clinical fields	✅
👤 Patient Management	View, edit, and delete patient records	✅
📊 Analytics Dashboard	Real-time statistics with charts and visualizations	✅
📥 Excel Export	Export data with multiple filter options	✅
🔍 Search & Filter	Quick search and advanced filtering capabilities	✅
📱 Responsive Design	Works seamlessly on desktop, tablet, and mobile	✅
🖨️ Print Functionality	Print patient records with proper formatting	✅
🔐 Admin Panel	Django admin interface for data management	✅
📋 Data Collection Fields
👥 Demographic Information
Place of residence

Number of household members

Number of siblings

Social Economic Status (Low/Middle/High)

Religion

👶 Patient Information
Age (with unit: Months/Years)

Sex (Male/Female)

Weight on admission (kg)

👨‍👩‍👧 Parents' Information
Mother: Age, Occupation, Tribe, Education level

Father: Age, Occupation, Tribe, Education level

🩺 Clinical Data
Symptoms: Fever, Convulsion, Coma, Vomiting, Diarrhea, Headache, Loss of appetite

Comorbidities: Severe anaemia, Cerebral malaria, Respiratory distress, Pneumonia, Malnutrition, and more

Important Dates: Onset of symptoms, Hospital arrival, Malaria test, Discharge

🏥 Health Seeking Behavior
Reason for seeking health (Referred/Not Referred)

Immunization Status (Immunized/Not Immunized)

📊 Outcome
Alive/Death

🛠️ Technology Stack
Backend
text
🐍 Python 3.8+               - Programming Language
🌐 Django 4.0+               - Web Framework
🗄️ SQLite3                   - Database (Development)
📊 Django ORM                - Object-Relational Mapping
🔐 Django Authentication     - User Management
Frontend
text
🎨 Bootstrap 5.1             - CSS Framework
📱 Font Awesome 6.0          - Icons
💅 Custom CSS                - Styling
📊 Chart.js                  - Charts & Graphs
📄 HTML5                     - Markup
Additional Libraries
text
📦 openpyxl                  - Excel file generation
📦 Pillow                    - Image processing
📦 django-crispy-forms       - Form rendering
📦 whitenoise                - Static file serving
📥 Installation
Prerequisites
Python 3.8 or higher

pip (Python package manager)

Git (optional)

Step-by-Step Installation
1️⃣ Clone the Repository
bash
git clone https://github.com/yourusername/malaria-data-collection.git
cd malaria-data-collection
2️⃣ Create Virtual Environment
bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
3️⃣ Install Dependencies
bash
pip install -r requirements.txt
Or manually install:

bash
pip install django openpyxl pillow django-crispy-forms whitenoise
4️⃣ Database Setup
bash
# Create database tables
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
5️⃣ Run the Server
bash
python manage.py runserver
6️⃣ Access the Application
URL	Description
http://localhost:8000/	Main Application
http://localhost:8000/admin/	Admin Panel
http://localhost:8000/patients/	Patient List
🚀 Quick Start
First Time Setup
bash
# 1. Clone the repository
git clone https://github.com/yourusername/malaria-data-collection.git

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install requirements
pip install django openpyxl

# 4. Setup database
python manage.py makemigrations
python manage.py migrate

# 5. Create admin user
python manage.py createsuperuser

# 6. Run the application
python manage.py runserver

# 7. Visit http://localhost:8000/
Creating Your First Patient Record
Click "New Record" button

Fill in the form sections:

Demographic Characteristics

Patient Information

Parents' Information

Symptoms

Dates

Health Seeking & Immunization

Comorbidities

Outcome

Click "Create Record" to save

📁 Project Structure
text
malaria_project/
│
├── 📁 malaria_project/                    # Project configuration
│   ├── __init__.py
│   ├── settings.py                        # Django settings
│   ├── urls.py                            # Main URL configuration
│   └── wsgi.py                            # WSGI configuration
│
├── 📁 system/                             # Main application
│   ├── 📁 migrations/                     # Database migrations
│   │   └── __init__.py
│   │
│   ├── 📁 templates/                      # HTML templates
│   │   └── 📁 system/
│   │       ├── base.html                  # Base template with sidebar
│   │       ├── dashboard.html             # Dashboard view
│   │       ├── patient_list.html          # Patient list with export
│   │       ├── patient_detail.html        # Patient details
│   │       ├── patient_form.html          # Patient form
│   │       └── patient_confirm_delete.html # Delete confirmation
│   │
│   ├── __init__.py
│   ├── admin.py                           # Admin configuration
│   ├── apps.py                            # App configuration
│   ├── forms.py                           # Django forms
│   ├── models.py                          # Database models
│   ├── urls.py                            # App URL configuration
│   └── views.py                           # View controllers
│
├── 📁 static/                             # Static files (CSS, JS, Images)
├── 📁 media/                              # User uploaded files
├── db.sqlite3                             # SQLite database
├── manage.py                              # Django management script
├── requirements.txt                       # Python dependencies
└── README.md                              # Project documentation
🗄️ Database Models
Patient Model Structure
python
class Patient(models.Model):
    # 👥 Demographic Characteristics
    place_of_residence = models.CharField(max_length=200)
    number_of_household_members = models.IntegerField()
    number_of_siblings = models.IntegerField()
    social_economic_status = models.CharField(choices=SOCIAL_ECONOMIC_CHOICES)
    religion = models.CharField(choices=RELIGION_CHOICES)
    
    # 👶 Patient Information
    age = models.IntegerField()
    age_unit = models.CharField(choices=AGE_UNITS)  # Months/Years
    sex = models.CharField(choices=SEX_CHOICES)
    weight_on_admission = models.DecimalField(max_digits=5, decimal_places=2)
    
    # 👨‍👩‍👧 Parents' Information
    mother_age = models.IntegerField()
    father_age = models.IntegerField()
    mother_occupation = models.CharField(max_length=100)
    father_occupation = models.CharField(max_length=100)
    mother_tribe = models.CharField(max_length=100)
    father_tribe = models.CharField(max_length=100)
    mother_education_level = models.CharField(choices=EDUCATION_CHOICES)
    father_education_level = models.CharField(choices=EDUCATION_CHOICES)
    
    # 🩺 Symptoms (Boolean fields)
    fever = models.BooleanField(default=False)
    repeated_convulsion = models.BooleanField(default=False)
    coma = models.BooleanField(default=False)
    vomiting = models.BooleanField(default=False)
    diarrhea = models.BooleanField(default=False)
    headache = models.BooleanField(default=False)
    loss_of_appetite = models.BooleanField(default=False)
    other_symptoms = models.CharField(max_length=200, blank=True)
    
    # 📅 Dates
    date_of_onset = models.DateField()
    date_arrived_hospital = models.DateField()
    date_tested_for_malaria = models.DateField(null=True, blank=True)
    date_discharged = models.DateField(null=True, blank=True)
    
    # 🏥 Health Seeking & Immunization
    reason_for_seeking = models.CharField(choices=REFERRAL_CHOICES)
    immunization_status = models.CharField(choices=IMMUNIZATION_CHOICES)
    
    # 🩺 Comorbidities (Boolean fields)
    severe_anaemia = models.BooleanField(default=False)
    cerebral_malaria = models.BooleanField(default=False)
    respiratory_distress = models.BooleanField(default=False)
    # ... more comorbidity fields
    
    # 📊 Outcome
    outcome = models.CharField(choices=OUTCOME_CHOICES)  # Alive/Death
    
    # 📝 Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
Model Methods
python
def get_symptoms_list(self):
    """Returns list of selected symptoms"""
    # Returns: ['Fever', 'Vomiting', ...]
    
def get_comorbidities_list(self):
    """Returns list of selected comorbidities"""
    # Returns: ['Severe anaemia', 'Pneumonia', ...]
    
def get_delay_days(self):
    """Calculates delay in seeking care"""
    # Returns: Number of days between symptom onset and hospital arrival
🖥️ User Interface
🎨 Design Features
Feature	Description
Clean Modern Design	Professional healthcare interface
Responsive Layout	Works on all screen sizes
Intuitive Navigation	Easy access to all features via sidebar
Color-Coded Status	Visual indicators for patient outcomes
Interactive Elements	Hover effects and smooth transitions
📱 Pages Overview
1. 📊 Dashboard
text
├── 📈 Statistics Cards (Total, Alive, Deaths, Avg Delay)
├── 👤 Gender Distribution Chart
├── 📈 Monthly Trends Graph
├── 💉 Immunization Status Chart
├── 🚑 Referral Status Chart
├── 🩺 Common Symptoms Progress Bars
├── ❤️ Common Comorbidities Progress Bars
└── 📋 Recent Patient Records Table
2. 👤 Patient List
text
├── 🔍 Search Bar
├── 📥 Export Dropdown
├── 📊 Table with All Patient Data
├── 📄 Pagination
├── 🎯 Quick Filters
└── ⚡ Action Buttons (View, Edit, Delete)
3. 📋 Patient Detail
text
├── 🏷️ Patient Header with Status
├── 👥 Demographic Information
├── 👶 Patient Information
├── 👨‍👩‍👧 Parents' Information
├── 🩺 Symptoms List
├── ❤️ Comorbidities List
├── 📅 Important Dates
├── 🏥 Health Seeking & Immunization
├── 📊 Outcome Status
└── ⚙️ Actions (Edit, Delete, Print)
4. 📝 Patient Form
text
├── 👥 Demographic Section
├── 👶 Patient Information
├── 👨‍👩‍👧 Parents' Information
├── 🩺 Symptoms Checkboxes
├── 📅 Dates Section
├── 🏥 Health Seeking & Immunization
├── ❤️ Comorbidities Checkboxes
├── 📊 Outcome Selection
└── 🔘 Submit/Cancel Buttons
📥 Export Functionality
Excel Export Options
text
📊 Export All Records      # Complete dataset
📊 Export Alive Only       # Filtered by outcome
📊 Export Deaths Only      # Filtered by outcome
📊 Export Immunized Only   # Filtered by status
📊 Export Not Immunized    # Filtered by status
📊 Export Males Only       # Filtered by gender
📊 Export Females Only     # Filtered by gender
📊 Export Referred Only    # Filtered by referral
📊 Export Not Referred     # Filtered by referral
Excel File Features
Feature	Description
🎨 Professional Formatting	Color-coded headers
📏 Auto-Adjusted Columns	Optimal column widths
❄️ Frozen Header Row	Easy scrolling
📋 50+ Data Fields	Complete dataset
📅 Timestamped Filenames	malaria_patient_records_20260128.xlsx
Export Code Example
python
def export_to_excel(request):
    """Export all patient data to Excel file"""
    wb = openpyxl.Workbook()
    ws = wb.active
    
    # Define and style headers
    headers = ['ID', 'Sex', 'Age', ...]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(start_color='4F46E5', fill_type='solid')
    
    # Write data
    for patient in Patient.objects.all():
        row_data = [
            patient.id,
            patient.get_sex_display(),
            patient.age,
            # ... more fields
        ]
        ws.append(row_data)
    
    # Auto-adjust column widths
    for col in range(1, len(headers) + 1):
        ws.column_dimensions[get_column_letter(col)].width = 15
    
    # Create response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=patients_{datetime.now().strftime("%Y%m%d")}.xlsx'
    wb.save(response)
    return response
🔌 API Endpoints
URL Patterns
URL	Method	Description
/	GET	Dashboard view
/patients/	GET	Patient list with pagination
/patients/create/	GET/POST	Create new patient
/patients/<int:pk>/	GET	Patient details
/patients/<int:pk>/update/	GET/POST	Update patient
/patients/<int:pk>/delete/	POST	Delete patient
/search/	GET	Search patients
/export/excel/	GET	Export all data
/export/filtered/	GET	Export filtered data
Query Parameters
bash
# Filter patients
?outcome=alive
?outcome=death
?immunization=immunized
?immunization=not_immunized
?sex=male
?sex=female
?referred=referred
?referred=not_referred

# Search
?q=search_term

# Pagination
?page=2
📸 Screenshots
🏠 Dashboard
https://via.placeholder.com/800x400/4F46E5/FFFFFF?text=Dashboard+View

👤 Patient List
https://via.placeholder.com/800x400/10B981/FFFFFF?text=Patient+List

📋 Patient Detail
https://via.placeholder.com/800x400/EC4899/FFFFFF?text=Patient+Detail

📝 Patient Form
https://via.placeholder.com/800x400/F59E0B/FFFFFF?text=Patient+Form

🤝 Contributing
We welcome contributions! Here's how you can help:

🐛 Report Bugs
Use the issue tracker to report bugs

Describe the bug and how to reproduce it

Include screenshots if applicable

💡 Suggest Features
Use the issue tracker to suggest new features

Describe the feature and its benefits


📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

text
MIT License

Copyright (c) 2026 Malaria Data Collection System

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
📞 Contact & Support
👨‍💻 Author
Name	Role	Contact
omobuwa BLESSED ADEOYE	Developer	mypythonjob@yahoo.com
📧 Support

🐛 Issues
For issues and feature requests, please use the GitHub Issue Tracker

🙏 Acknowledgments
Django Community - For the excellent web framework

Bootstrap Team - For the responsive CSS framework

Font Awesome - For the beautiful icons

OpenPyXL Team - For Excel file generation

⭐ Star History
If you find this project useful, please consider giving it a ⭐ on GitHub!

Made with ❤️ for better healthcare data management


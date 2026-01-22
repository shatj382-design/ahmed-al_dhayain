from django import forms
from .models import *


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'phone', 'age']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'age': forms.NumberInput(attrs={'class': 'form-input'}),
        }


class MedicalHistoryForm(forms.ModelForm):
    BLOOD_CHOICES = [
        ('', 'Select Blood Type'),
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
    ]
    blood_type = forms.ChoiceField(choices=BLOOD_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-input'}))

    class Meta:
        model = MedicalHistory
        fields = ['blood_type', 'allergies', 'chronic_diseases']
        widgets = {
            'allergies': forms.Textarea(attrs={'class': 'form-input', 'rows': 1, 'style': 'resize: none;'}),
            'chronic_diseases': forms.Textarea(attrs={'class': 'form-input', 'rows': 1, 'style': 'resize: none;'}),
        }


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'phone', 'department', 'services', 'doc']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'department': forms.Select(attrs={'class': 'form-input'}),
            'services': forms.CheckboxSelectMultiple(),
            'doc': forms.FileInput(attrs={'class': 'form-input'}),
        }


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['client', 'doctor', 'employee', 'date', 'services']
        widgets = {
            'client': forms.Select(attrs={'class': 'form-input', 'required': True}),
            'doctor': forms.Select(attrs={'class': 'form-input', 'required': True}),
            'employee': forms.Select(attrs={'class': 'form-input'}),
            'date': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local', 'required': True}),
            'services': forms.CheckboxSelectMultiple(),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'style': 'resize: vertical;'}),
        }


class EmployeeForm(forms.ModelForm):
    ROLE_CHOICES = [
        ('', 'Select Role'),
        ('receptionist', 'Receptionist'),
        ('accountant', 'Accountant'),
        ('nurse', 'Nurse'),
        ('worker', 'Worker'),
        ('manager', 'Manager'),
    ]
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-input', 'required': True}))

    class Meta:
        model = Employee
        fields = ['name', 'phone', 'role']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
        }


class ContractForm(forms.ModelForm):
    class Meta:
        model = Contract
        fields = ['salary', 'start_date']
        widgets = {
            'salary': forms.NumberInput(attrs={'class': 'form-input'}),
            'start_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
        }

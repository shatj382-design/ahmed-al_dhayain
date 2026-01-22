"""نظام أسد الطبي - Views Module"""

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required

from .models import *
from .forms import *


# ==================== Dashboard ====================

@login_required
def dashboard(request):
    return render(request, "dashboard.html", {
        'doctor_count': Doctor.objects.count(),
        'client_count': Client.objects.count(),
        'booking_count': Booking.objects.count(),
    })


# ==================== Doctors ====================

@login_required
def manage_doctors(request):
    return render(request, "manage_doctors.html", {
        'doctors': Doctor.objects.select_related('department').prefetch_related('services')
    })

@login_required
def add_doctor(request):
    if request.method == "POST":
        form = DoctorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إضافة الطبيب بنجاح!')
            return redirect('manage_doctors')
    else:
        form = DoctorForm()
    
    return render(request, "add_doctor.html", {
        'form': form,
        'services': Service.objects.all()
    })

@login_required
def edit_doctors(request, id):
    doctor = Doctor.objects.select_related('department').get(id=id)

    if request.method == "POST":
        form = DoctorForm(request.POST, request.FILES, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تعديل بيانات الطبيب بنجاح!')
        else:
            messages.error(request, 'فشل التعديل')
        return redirect('manage_doctors')
    else:
        form = DoctorForm(instance=doctor)
    
    return render(request, "edit_doctors.html", {
        'form': form,
        'doctor': doctor,
        'services': Service.objects.all()
    })

@login_required
def delete_doctor(request, id):
    if request.method == "POST":
        Doctor.objects.get(id=id).delete()
        messages.success(request, 'تم حذف الطبيب بنجاح!')
    return redirect('manage_doctors')


# ==================== Employees ====================

@login_required
def manage_employees(request):
    return render(request, "manage_employees.html", {
        'employees': Employee.objects.select_related('contract')
    })

@login_required
def add_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        contract_form = ContractForm(request.POST)
        if form.is_valid():
            employee = form.save()
            if contract_form.is_valid() and (request.POST.get('salary') or request.POST.get('start_date')):
                contract = contract_form.save(commit=False)
                contract.employee = employee
                contract.save()
            messages.success(request, 'تم إضافة الموظف بنجاح!')
            return redirect('manage_employees')
    else:
        form = EmployeeForm()
        contract_form = ContractForm()
    
    return render(request, "add_employee.html", {'form': form, 'contract_form': contract_form})

@login_required
def edit_employee(request, id):
    employee = Employee.objects.get(id=id)
    contract = getattr(employee, 'contract', None)
    
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        contract_form = ContractForm(request.POST, instance=contract) if contract else ContractForm(request.POST)
        
        if form.is_valid():
            form.save()
            if contract_form.is_valid():
                if contract:
                    contract_form.save()
                elif request.POST.get('salary') or request.POST.get('start_date'):
                    new_contract = contract_form.save(commit=False)
                    new_contract.employee = employee
                    new_contract.save()
            messages.success(request, 'تم تعديل بيانات الموظف بنجاح!')
            return redirect('manage_employees')
    else:
        form = EmployeeForm(instance=employee)
        contract_form = ContractForm(instance=contract) if contract else ContractForm()
    
    return render(request, "edit_employee.html", {
        'form': form,
        'contract_form': contract_form,
        'employee': employee
    })

@login_required
def delete_employee(request, id):
    if request.method == "POST":
        Employee.objects.get(id=id).delete()
        messages.success(request, 'تم حذف الموظف بنجاح!')
    return redirect('manage_employees')


# ==================== Clients ====================

@login_required
def manage_clients(request):
    return render(request, "manage_clients.html", {
        'clients': Client.objects.select_related('medicalhistory')
    })

@login_required
def add_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        history_form = MedicalHistoryForm(request.POST)
        
        if form.is_valid():
            client = form.save()
            if history_form.is_valid() and any([request.POST.get('blood_type'), request.POST.get('allergies'), request.POST.get('chronic_diseases')]):
                history = history_form.save(commit=False)
                history.client = client
                history.save()
            messages.success(request, 'تم إضافة العميل بنجاح!')
            return redirect('manage_clients')
    else:
        form = ClientForm()
        history_form = MedicalHistoryForm()
    
    return render(request, "add_client.html", {'form': form, 'history_form': history_form})

@login_required
def edit_client(request, id):
    client = Client.objects.select_related('medicalhistory').get(id=id)
    history = getattr(client, 'medicalhistory', None)
    
    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)
        history_form = MedicalHistoryForm(request.POST, instance=history) if history else MedicalHistoryForm(request.POST)
        
        if form.is_valid():
            form.save()
            if history_form.is_valid():
                if history:
                    history_form.save()
                elif any([request.POST.get('blood_type'), request.POST.get('allergies'), request.POST.get('chronic_diseases')]):
                    new_history = history_form.save(commit=False)
                    new_history.client = client
                    new_history.save()
            messages.success(request, 'تم تعديل بيانات العميل بنجاح!')
            return redirect('manage_clients')
    else:
        form = ClientForm(instance=client)
        history_form = MedicalHistoryForm(instance=history) if history else MedicalHistoryForm()
    
    return render(request, "edit_client.html", {
        'form': form,
        'history_form': history_form,
        'client': client
    })

@login_required
def delete_client(request, id):
    if request.method == "POST":
        Client.objects.get(id=id).delete()
        messages.success(request, 'تم حذف العميل بنجاح!')
    return redirect('manage_clients')


# ==================== Bookings ====================

def contact(request):
    return render(request, "contact.html")

@login_required
def booking(request):
    return render(request, "booking.html", {
        'bookings': Booking.objects.select_related('client', 'doctor', 'employee').prefetch_related('services')
    })

@login_required
def add_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إضافة الحجز بنجاح!')
            return redirect('booking')
    else:
        form = BookingForm()
    
    return render(request, "add_booking.html", {
        'form': form,
        'services': Service.objects.all()
    })

@login_required
def edit_booking(request, id):
    booking_obj = Booking.objects.select_related('client', 'doctor', 'employee').get(id=id)
    
    if request.method == "POST":
        form = BookingForm(request.POST, instance=booking_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تعديل الحجز بنجاح!')
            return redirect('booking')
    else:
        form = BookingForm(instance=booking_obj)
    
    return render(request, "edit_booking.html", {
        'form': form,
        'booking': booking_obj,
        'services': Service.objects.all()
    })

@login_required
def delete_booking(request, id):
    if request.method == "POST":
        Booking.objects.get(id=id).delete()
        messages.success(request, 'تم حذف الحجز بنجاح!')
    return redirect('booking')


# ==================== Departments ====================

@login_required
def manage_departments(request):
    return render(request, "manage_departments.html", {'departments': Department.objects.all()})

@login_required
def add_department(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إضافة القسم بنجاح!')
            return redirect('manage_departments')
    else:
        form = DepartmentForm()
    
    return render(request, "add_department.html", {'form': form})

@login_required
def edit_department(request, id):
    department = Department.objects.get(id=id)
    
    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تعديل القسم بنجاح!')
            return redirect('manage_departments')
    else:
        form = DepartmentForm(instance=department)
    
    return render(request, "edit_department.html", {'form': form, 'department': department})

@login_required
def delete_department(request, id):
    if request.method == "POST":
        Department.objects.get(id=id).delete()
        messages.success(request, 'تم حذف القسم بنجاح!')
    return redirect('manage_departments')


# ==================== Authentication ====================

def login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user:
                auth_login(request, user)
                messages.success(request, f"مرحباً بك {user.username}")
                return redirect('dashboard')
        messages.error(request, "اسم المستخدم أو كلمة المرور غير صحيحة")
    else:
        form = AuthenticationForm()
    
    return render(request, "login.html", {'form': form})

def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, "تم إنشاء الحساب بنجاح!")
            return redirect('dashboard')
        messages.error(request, "الرجاء تصحيح الأخطاء أدناه")
    else:
        form = UserCreationForm()
    
    return render(request, "signup.html", {'form': form})

def logout_user(request):
    auth_logout(request)
    messages.success(request, "تم تسجيل الخروج بنجاح")
    return redirect('login')


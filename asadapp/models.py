from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, MinValueValidator, MaxValueValidator

class Department(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, verbose_name="الاسم")
    description = models.TextField(null=True, blank=True, verbose_name="الوصف")
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return f"{self.name} {self.id}"
    
    def doctor_count(self):
        return self.doctor_set.count()


class Service(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الخدمة")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")

    def __str__(self):
        return self.name

class Doctor(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(null=False,max_length=50, validators=[MinLengthValidator(3)])
    phone=models.CharField(unique=True, max_length=12,verbose_name="رقم الهاتف", validators=[MinLengthValidator(9), MaxLengthValidator(12)])
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="القسم")
    services = models.ManyToManyField(Service, blank=True, verbose_name="الخدمات")
    created_at=models.DateTimeField(auto_now_add=True, null=True)
    updated_at=models.DateTimeField(auto_now=True, null=True)
    doc=models.FileField(upload_to='doctor_docs', null=True, blank=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(null=False,max_length=50, validators=[MinLengthValidator(3)])
    phone=models.CharField(unique=True,max_length=12, validators=[MinLengthValidator(9), MaxLengthValidator(12)])
    role=models.CharField(null=False,max_length=50)
    created_at=models.DateTimeField(auto_now_add=True, null=True)
    updated_at=models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.name

class Contract(models.Model):
    employee = models.OneToOneField(Employee, on_delete=models.CASCADE, verbose_name="الموظف")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="الراتب")
    start_date = models.DateField(verbose_name="تاريخ البدء")

    def __str__(self):
        return f"عقد: {self.employee.name}"

class Client(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(null=False,max_length=50, validators=[MinLengthValidator(3)])
    phone=models.CharField(unique=True,max_length=12, validators=[MinLengthValidator(9), MaxLengthValidator(12)])
    age=models.PositiveIntegerField(null=True, blank=True, validators=[MinValueValidator(0), MaxValueValidator(120)])
    created_at=models.DateTimeField(auto_now_add=True, null=True)
    updated_at=models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.name

class MedicalHistory(models.Model):
    client = models.OneToOneField(Client, on_delete=models.CASCADE, verbose_name="المريض")
    blood_type = models.CharField(max_length=10, null=True, blank=True, verbose_name="فصيلة الدم")
    allergies = models.TextField(null=True, blank=True, verbose_name="الحساسية")
    chronic_diseases = models.TextField(null=True, blank=True, verbose_name="الأمراض المزمنة")

    def __str__(self):
        return f"ملف طبي: {self.client.name}"

class Booking(models.Model):
    id=models.AutoField(primary_key=True)
    client=models.ForeignKey(Client, on_delete=models.CASCADE)
    doctor=models.ForeignKey(Doctor, on_delete=models.CASCADE)
    employee=models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)
    services = models.ManyToManyField(Service, blank=True, verbose_name="الخدمات")
    date=models.DateTimeField(verbose_name='تاريخ الحجز')
    created_at=models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False, verbose_name="الحجز مؤكد")


    def __str__(self):
        return f"{self.client.name} - {self.doctor.name}"

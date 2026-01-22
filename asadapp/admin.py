from django.contrib import admin
from .models import *

admin.site.register(Doctor)
admin.site.register(Employee)
admin.site.register(Booking)
admin.site.register(Client)
admin.site.register(Department)
admin.site.register(Service)

admin.site.site_header = "ASAD and AHMED Admin"
admin.site.index_title = "Welcome to ASAD and AHMED Admin Dashboard"

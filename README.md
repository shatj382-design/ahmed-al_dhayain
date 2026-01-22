# Asad Medical System

## Overview
A comprehensive Django-based medical management system for clinics/hospitals.
Manage Doctors, Employees, Clients, Bookings, and Departments efficiently.

## Features
- **Doctors & Departments**: Manage medical staff and specializations.
- **Clients & Medical History**: Track patient data and history.
- **Bookings**: Schedule appointments with services.
- **Employees & Contracts**: HR management.
- **Security**: Role-based access and authentication.

## Installation

1. **Clone the repository**:
   `ash
   git clone <repository_url>
   `

2. **Install dependencies**:
   Ensure you have Python and Django installed.
   `ash
   pip install django
   `

3. **Database Migrations**:
   `ash
   python manage.py makemigrations
   python manage.py migrate
   `

4. **Create Superuser**:
   `ash
   python manage.py createsuperuser
   `

5. **Run Server**:
   `ash
   python manage.py runserver
   `

## Usage
- Access /login/ to sign in.
- Dashboard provides overview of system status.
- Use the sidebar to navigate between modules.

@echo off
REM SymptoScan - Simple Windows Setup (No Build Required)

echo 🚀 Setting up SymptoScan (Simple Mode)...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found!

REM Setup Backend Only
echo 📦 Setting up Django Backend...
cd backend

REM Check if requirements.txt exists
if not exist "requirements.txt" (
    echo ❌ requirements.txt not found
    echo Please ensure you're in the SymptoScan project folder
    pause
    exit /b 1
)

REM Create virtual environment
echo 🔧 Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

REM Install dependencies one by one (more reliable)
echo 📦 Installing Django packages...
pip install django==4.2.23
pip install djangorestframework==3.14.0
pip install django-cors-headers==4.3.1
pip install scikit-learn==1.3.0
pip install numpy==1.24.3

echo 🗄️ Setting up database...
python manage.py migrate

echo 👤 Creating admin user...
echo from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@symptoscan.com', 'admin123') | python manage.py shell

echo ✅ Backend setup complete!

echo 🎉 SymptoScan is ready!
echo.
echo To start the application:
echo 1. Run: python manage.py runserver 8081
echo 2. Visit: http://localhost:8081/admin
echo 3. Login with: admin / admin123
echo.
echo Note: This setup uses Django admin instead of React frontend
echo The admin panel provides full functionality for managing patients and diseases.
echo.
pause

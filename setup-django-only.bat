@echo off
REM SymptoScan - Django Only Setup (No React Build Issues)

echo 🩺 SymptoScan - Django Admin Version Setup

echo ✅ This version uses Django admin interface only
echo ✅ No Node.js or React build required
echo ✅ Full functionality through web admin panel

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed
    echo Please download and install Python 3.8+ from:
    echo https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo ✅ Python found!

echo 📦 Setting up SymptoScan Backend...
cd backend

REM Create virtual environment
echo 🔧 Creating Python virtual environment...
python -m venv symptoscan_env
call symptoscan_env\Scripts\activate

echo 📥 Installing required packages...
pip install django==4.2.23
if %errorlevel% neq 0 goto :error

pip install djangorestframework==3.14.0
if %errorlevel% neq 0 goto :error

pip install django-cors-headers==4.3.1
if %errorlevel% neq 0 goto :error

pip install scikit-learn==1.3.0
if %errorlevel% neq 0 goto :error

pip install numpy==1.24.3
if %errorlevel% neq 0 goto :error

echo 🗄️ Setting up database...
python manage.py migrate
if %errorlevel% neq 0 goto :error

echo 👤 Creating admin user...
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@symptoscan.com', 'admin123')"

echo ✅ Setup complete!

echo.
echo 🎉 SymptoScan is ready to use!
echo.
echo 🚀 To start the application:
echo    python manage.py runserver 8081
echo.
echo 🌐 Then visit in your browser:
echo    http://localhost:8081/admin
echo.
echo 🔐 Admin Login:
echo    Username: admin
echo    Password: admin123
echo.
echo 📋 Features available in admin panel:
echo    ✓ Manage patients
echo    ✓ View disease information
echo    ✓ Add/edit medical data
echo    ✓ User management
echo.
echo Press any key to start the server now...
pause

echo 🚀 Starting SymptoScan server...
python manage.py runserver 8081

goto :end

:error
echo ❌ Installation failed!
echo Please check your internet connection and try again
echo If problems persist, install packages manually:
echo    pip install django djangorestframework django-cors-headers scikit-learn numpy
pause
exit /b 1

:end

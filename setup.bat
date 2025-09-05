@echo off
REM SymptoScan - Windows Quick Setup Script

echo 🚀 Setting up SymptoScan...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js 16+ first.
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed!

REM Setup Backend
echo 📦 Setting up Django Backend...
cd backend

REM Create virtual environment
python -m venv venv
call venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

REM Setup database
python manage.py migrate

echo ✅ Backend setup complete!

REM Setup Frontend
echo ⚛️ Setting up React Frontend...
cd ..\frontend

REM Install dependencies
npm install

REM Build production version
npm run build

echo ✅ Frontend setup complete!

echo 🎉 SymptoScan setup complete!
echo.
echo To start the application:
echo 1. Backend: cd backend ^&^& python manage.py runserver 8081
echo 2. Frontend: cd backend ^&^& python spa_server.py
echo.
echo Then visit: http://localhost:3002
pause

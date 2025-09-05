# Disease Prediction Django Application - Setup Summary

## What was done to make this project work:

### 1. Repository Cloned Successfully
- Cloned from: https://github.com/anuj-glitch/Disease-Prediction-using-Django-and-machine-learning.git
- Location: `/Users/name/Downloads/vitalift-hub-main 2/kavishGP/Disease-Prediction-using-Django-and-machine-learning`

### 2. Database Configuration Changed
- **Original**: PostgreSQL (required complex setup)
- **Modified**: SQLite3 (simple file-based database)
- **File changed**: `disease_prediction/settings.py`

### 3. Dependencies Updated
- **Original requirements**: Old versions with PostgreSQL dependencies
- **Updated requirements** in `requirements.txt`:
  - django==4.2.17 (compatible with Python 3.13)
  - joblib==1.4.2
  - scikit-learn==1.5.2
  - numpy==1.26.4
  - pandas==2.2.2

### 4. Model Modifications
- **Problem**: `ArrayField` from PostgreSQL was used for storing symptoms
- **Solution**: Changed to `TextField` with comma-separated values
- **Files modified**: 
  - `main_app/models.py` - Changed ArrayField to TextField
  - `main_app/views.py` - Convert list to comma-separated string before saving
  - Added `symptoms_list` property to convert back to list for display
  - `templates/consultation/consultation.html` - Use new property for display

### 5. Python Environment Setup
- Created virtual environment in: `/Users/name/Downloads/vitalift-hub-main 2/kavishGP/.venv/`
- Python version: 3.13.4
- All dependencies installed successfully

## How to run the application:

### Method 1: Using VS Code Task (Recommended)
- Use VS Code Command Palette (Cmd+Shift+P)
- Run "Tasks: Run Task"
- Select "Run Django Development Server"

### Method 2: Manual Terminal Commands
```bash
cd "/Users/name/Downloads/vitalift-hub-main 2/kavishGP/Disease-Prediction-using-Django-and-machine-learning"
"/Users/name/Downloads/vitalift-hub-main 2/kavishGP/.venv/bin/python" manage.py runserver 8080
```

## Access the Application:
- **URL**: http://127.0.0.1:8080/
- **Admin Panel**: http://127.0.0.1:8080/admin/
  - Username: `admin`
  - Password: `admin123`

## Features of the Application:
1. **Disease Prediction**: Enter symptoms to get disease predictions
2. **User Registration**: Separate registration for patients and doctors
3. **Consultation System**: Patients can consult with doctors
4. **Chat Feature**: Communication between patients and doctors
5. **Admin Panel**: Manage users, consultations, and feedback

## Technical Notes:
- **Machine Learning Model**: Uses scikit-learn for disease prediction
- **Warning**: The ML model was trained with scikit-learn 0.21.3 but we're using 1.5.2, which may affect predictions slightly
- **Database**: SQLite file stored as `db.sqlite3` in the project root
- **Framework**: Django 4.2.17

## Troubleshooting:
- If port 8080 is busy, try running on port 8081: `python manage.py runserver 8081`
- All migrations have been applied successfully
- The application auto-reloads when code changes are made

## Project Structure:
- `main_app/` - Core application logic and disease prediction
- `accounts/` - User authentication and registration
- `chats/` - Chat functionality between patients and doctors
- `templates/` - HTML templates
- `trained_model` - Machine learning model file
- `manage.py` - Django management script

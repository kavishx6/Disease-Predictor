# SymptoScan - README

## 🩺 SymptoScan
### AI-Powered Disease Prediction System

A modern web application that predicts diseases based on symptoms using machine learning, built with Django REST API and React.

## ✨ Features

- 🔐 **User Authentication** - Secure patient registration and login
- 🧠 **AI Disease Prediction** - Predicts diseases from 132+ symptoms
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 👨‍💼 **Admin Panel** - Django admin interface for data management
- 🔌 **REST API** - Clean API for external integrations
- ⚡ **Fast & Modern** - React frontend with Django backend

## 🚀 Quick Start

### Option 1: Automated Setup

**Windows:**
```cmd
setup.bat
```

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for detailed instructions.

## 🏃‍♂️ Running the Application

1. **Start Backend Server:**
   ```bash
   cd backend
   python manage.py runserver 8081
   ```

2. **Start Frontend Server:**
   ```bash
   cd backend
   python spa_server.py
   ```

3. **Access Application:**
   - Main App: http://localhost:3002
   - Admin Panel: http://localhost:8081/admin

## 🔧 System Requirements

- **Python 3.8+**
- **Node.js 16+**
- **4GB RAM** (8GB recommended)
- **2GB free storage**

## 📋 Default Admin Access

- **Username:** `symptoadmin`
- **Password:** `123456`
│   ├── requirements.txt
│   ├── disease_prediction/  # Django settings
│   ├── main_app/           # Main app with API views
│   ├── accounts/           # User management
│   ├── chats/              # Chat functionality
│   └── ...
├── frontend/               # React Frontend
│   └── disease-prediction-frontend/
│       ├── src/
│       │   ├── components/ # React components
│       │   ├── context/    # Authentication context
│       │   └── services/   # API services
│       └── package.json
└── start_servers.sh        # Startup script
```

## Features

### Backend (Django REST API)
- **Authentication**: Login/Logout endpoints
- **User Registration**: Patient and Doctor signup
- **Disease Prediction**: ML-based disease prediction API
- **Consultation History**: Track user consultations
- **CORS Enabled**: For React frontend communication

### Frontend (React)
- **Modern UI**: Clean, responsive design
- **Authentication**: Login/Signup forms
- **Disease Predictor**: Interactive symptom selection
- **History Tracking**: View past consultations
- **Real-time Updates**: Dynamic UI updates

## API Endpoints

### Authentication
- `POST /api/login/` - User login
- `POST /api/logout/` - User logout
- `POST /api/signup/patient/` - Patient registration
- `POST /api/signup/doctor/` - Doctor registration

### Disease Prediction
- `GET /api/symptoms/` - Get list of available symptoms
- `POST /api/predict/` - Predict disease based on symptoms
- `GET /api/consultation-history/` - Get user's consultation history

## How to Run

### Option 1: Using the Startup Script
```bash
cd /Users/name/kavishGP
./start_servers.sh
```

### Option 2: Manual Setup

#### Backend (Django)
```bash
cd /Users/name/kavishGP/backend
source /Users/name/kavishGP/.venv/bin/activate
pip install -r requirements.txt
python manage.py runserver 8081
```

#### Frontend (React)
```bash
cd /Users/name/kavishGP/frontend/disease-prediction-frontend
npm install
npm start
```

## Access URLs

- **React Frontend**: http://localhost:3000
- **Django Backend**: http://127.0.0.1:8081
- **Django Admin**: http://127.0.0.1:8081/admin

## Key Changes Made

1. **Backend Modifications**:
   - Added Django REST Framework
   - Added CORS headers for React communication
   - Created API views for all main functionality
   - Preserved original Django views for backward compatibility

2. **Frontend Creation**:
   - Created React app with modern UI
   - Implemented authentication context
   - Created reusable components
   - Added responsive design

3. **Project Structure**:
   - Separated backend and frontend into different folders
   - Maintained original functionality
   - Added proper error handling

## Technologies Used

### Backend
- Django 4.2.17
- Django REST Framework 3.14.0
- Django CORS Headers 4.3.1
- scikit-learn 1.5.2
- SQLite Database

### Frontend
- React 18
- React Router DOM
- Axios for API calls
- Modern CSS styling

## Development Notes

- The ML model maintains its original functionality
- All original Django templates are preserved
- Database remains unchanged (SQLite)
- Authentication is session-based
- CORS is configured for localhost:3000

## Future Enhancements

- Add JWT authentication
- Implement real-time chat using WebSockets
- Add doctor dashboard features
- Enhance mobile responsiveness
- Add unit tests for components

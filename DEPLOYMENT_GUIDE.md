# SymptoScan Deployment Guide

## 🚀 How to Run SymptoScan on Any PC

This guide will help anyone set up and run the SymptoScan disease prediction application on their computer.

## 📋 Prerequisites

### Required Software:
1. **Python 3.8+** - [Download from python.org](https://www.python.org/downloads/)
2. **Node.js 16+** - [Download from nodejs.org](https://nodejs.org/)
3. **Git** - [Download from git-scm.com](https://git-scm.com/)

### System Requirements:
- **Operating System**: Windows 10+, macOS 10.14+, or Linux
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: At least 2GB free space

## 📂 Project Setup

### Step 1: Download the Project
```bash
# Clone or download the project
git clone <your-repository-url>
# OR download ZIP and extract to a folder
```

### Step 2: Navigate to Project Directory
```bash
cd SymptoScan  # or your project folder name
```

## 🔧 Backend Setup (Django)

### Step 1: Create Python Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Setup Database
```bash
python manage.py migrate
```

### Step 4: Create Admin User (Optional)
```bash
python manage.py createsuperuser
# Follow prompts to create username and password
```

### Step 5: Start Django Server
```bash
python manage.py runserver 8081
```
✅ Backend will be running at: http://localhost:8081

## ⚛️ Frontend Setup (React)

### Step 1: Install Node.js Dependencies
```bash
# Open new terminal window
cd frontend
npm install
```

### Step 2: Build React Application
```bash
npm run build
```

### Step 3: Start Frontend Server
```bash
# Option 1: Use the included SPA server
cd ../backend
python spa_server.py

# Option 2: Use Node.js serve (if installed globally)
# npm install -g serve
# serve -s build -l 3002
```
✅ Frontend will be running at: http://localhost:3002

## 🌐 Access the Application

1. **Main Application**: http://localhost:3002
2. **Django Admin**: http://localhost:8081/admin
3. **API Endpoints**: http://localhost:8081/api

## 📱 Default Admin Access

If you want to use the pre-configured admin account:
- **Username**: `symptoadmin`
- **Password**: `123456`

## 🔧 Troubleshooting

### Common Issues:

#### Port Already in Use
```bash
# Find and kill processes using the ports
# Windows
netstat -ano | findstr :8081
taskkill /PID <process_id> /F

# macOS/Linux
lsof -ti:8081 | xargs kill
```

#### Python Package Issues
```bash
# Upgrade pip and reinstall packages
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

#### Node.js Issues
```bash
# Clear npm cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

#### Database Issues
```bash
# Reset database (will lose data)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## 📦 Production Deployment

### For Production Servers:

#### Environment Variables (.env file):
```env
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=your-database-url
```

#### Using Docker (Optional):
```dockerfile
# Create Dockerfile for easy deployment
# Full Docker setup available on request
```

## 🛠️ Development Mode

### Quick Start for Developers:
```bash
# Terminal 1: Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8081

# Terminal 2: Frontend Development
cd frontend
npm install
npm start  # This starts development server with hot reload
```

## 📋 Project Structure
```
SymptoScan/
├── backend/                 # Django REST API
│   ├── manage.py
│   ├── requirements.txt
│   ├── disease_prediction/  # Main Django settings
│   ├── main_app/           # Core application
│   └── spa_server.py       # Frontend server
├── frontend/               # React application
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── build/             # Built files (after npm run build)
└── DEPLOYMENT_GUIDE.md    # This file
```

## 🎯 Features Available

- **Patient Registration & Login**
- **Disease Prediction** (132 symptoms supported)
- **Admin Panel** for data management
- **Responsive Design** for all devices
- **REST API** for external integrations

## 📞 Support

If you encounter any issues:
1. Check this troubleshooting guide
2. Ensure all prerequisites are installed
3. Verify ports 8081 and 3002 are available
4. Check terminal/console for error messages

## 🔄 Updates

To update the application:
1. Pull latest changes from repository
2. Update Python packages: `pip install -r requirements.txt`
3. Update Node packages: `npm install`
4. Run migrations: `python manage.py migrate`
5. Rebuild frontend: `npm run build`

---

**Happy Coding! 🎉**

For additional support or questions, please refer to the project documentation or contact the development team.

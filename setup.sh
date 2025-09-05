# SymptoScan - Quick Setup Script

# This script automates the setup process for SymptoScan

echo "🚀 Setting up SymptoScan..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16+ first."
    exit 1
fi

echo "✅ Prerequisites check passed!"

# Setup Backend
echo "📦 Setting up Django Backend..."
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python manage.py migrate

echo "✅ Backend setup complete!"

# Setup Frontend
echo "⚛️ Setting up React Frontend..."
cd ../frontend

# Install dependencies
npm install

# Build production version
npm run build

echo "✅ Frontend setup complete!"

echo "🎉 SymptoScan setup complete!"
echo ""
echo "To start the application:"
echo "1. Backend: cd backend && python manage.py runserver 8081"
echo "2. Frontend: cd backend && python spa_server.py"
echo ""
echo "Then visit: http://localhost:3002"

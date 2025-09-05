#!/bin/bash

# Start Django Backend
echo "Starting Django Backend..."
cd "/Users/name/kavishGP/backend"
"/Users/name/kavishGP/.venv/bin/python" manage.py runserver 8081 &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start React Frontend
echo "Starting React Frontend..."
cd "/Users/name/kavishGP/frontend/disease-prediction-frontend"
npm start &
FRONTEND_PID=$!

# Wait for user input to stop
echo "Both servers are starting..."
echo "Backend: http://127.0.0.1:8081"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Handle Ctrl+C
trap 'echo "Stopping servers..."; kill $BACKEND_PID $FRONTEND_PID; exit' INT

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID

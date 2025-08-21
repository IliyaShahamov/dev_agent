@echo off
REM Navigate to the backend folder
cd backend

REM Create a virtual environment
python -m venv venv

REM Activate the virtual environment
call venv\Scripts\activate.bat

REM Install dependencies from requirements.txt
pip install -r requirements.txt

REM Create migrations for all apps
python manage.py makemigrations

REM Apply migrations to create database tables
python manage.py migrate

REM Create superuser if it does not exist
python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin','admin@example.com','Admin1234')"

REM Start the Django server in a new command window
start cmd /k "call venv\Scripts\activate.bat && python manage.py runserver"

pause

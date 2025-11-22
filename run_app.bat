@echo off
cd /d "%~dp0"
cd ..
python manage.py runserver 0.0.0.0:8000
pause
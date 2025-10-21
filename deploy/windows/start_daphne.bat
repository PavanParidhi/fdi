@echo off
setlocal
echo Starting Daphne ASGI server...
set DJANGO_SETTINGS_MODULE=employer_project.settings
python -m daphne employer_project.asgi:application --bind 0.0.0.0 --port 8000
endlocal



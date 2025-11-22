import os
import webbrowser
import time

# Start Django server
os.system('start cmd /k "python manage.py runserver"')

# Give the server a few seconds to start
time.sleep(3)

# Open the browser automatically
webbrowser.open("http://127.0.0.1:8000")
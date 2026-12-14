#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_crud.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()


"""
Username (leave blank to use 'atharvah.mokal'): Red
Email address: Rwdvoid01@gmail.com
Password: 
Password (again): 
Error: Your passwords didn't match.
Password: 
Password (again): 
The password is too similar to the username.
This password is too short. It must contain at least 8 characters.
Bypass password validation and create user anyway? [y/N]: Mokal@01
Password: 
Password (again): 
Superuser created successfully.
(.venv) PS D:\CODEAD\TPU\Day 4 django\student_crud> 





API Endpoints
GET All Students
GET
http://127.0.0.1:8000/api/studentsApi/

GET Single Student
GET
http://127.0.0.1:8000/api/studentsApi/1/

CREATE Student
POST
http://127.0.0.1:8000/api/studentsApi/

UPDATE Student
PUT
http://127.0.0.1:8000/api/studentsApi/2/

DELETE Student
DELETE
http://127.0.0.1:8000/api/studentsApi/2/"""
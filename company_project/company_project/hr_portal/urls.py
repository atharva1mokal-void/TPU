from django.urls import path
from . import views

urlpatterns = [
    path("", views.employee_list, name="employee_list"),
    path("employee/<int:pk>/", views.employee_detail, name="employee_detail"),
    path("employee/add/", views.add_employee, name="add_employee"),
    path("department/add/", views.add_department, name="add_department"),
]

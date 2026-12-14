from django import forms
from .models import Department, Employee


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["dept_name"]
        labels = {
            "dept_name": "Department Name",
        }
        widgets = {
            "dept_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "e.g. Engineering"}
            ),
        }


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["emp_name", "emp_salary", "emp_experience", "department"]
        labels = {
            "emp_name": "Employee Name",
            "emp_salary": "Salary (₹)",
            "emp_experience": "Experience (Years)",
            "department": "Department",
        }
        widgets = {
            "emp_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter full name"}
            ),
            "emp_salary": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01", "placeholder": "e.g. 65000"}
            ),
            "emp_experience": forms.NumberInput(
                attrs={"class": "form-control", "min": "0", "placeholder": "e.g. 3"}
            ),
            "department": forms.Select(attrs={"class": "form-control"}),
        }

from django.shortcuts import get_object_or_404, redirect, render
from .forms import DepartmentForm, EmployeeForm
from .models import Employee


def employee_list(request):
    employees = Employee.objects.select_related("department").all()
    return render(request, "hr_portal/employee_list.html", {"employees": employees})


def employee_detail(request, pk):
    employee = get_object_or_404(Employee.objects.select_related("department"), pk=pk)
    return render(request, "hr_portal/employee_detail.html", {"employee": employee})


def add_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save()
            return redirect("employee_detail", pk=employee.pk)
    else:
        form = EmployeeForm()
    return render(request, "hr_portal/employee_form.html", {"form": form})


def add_department(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("employee_list")
    else:
        form = DepartmentForm()
    return render(request, "hr_portal/department_form.html", {"form": form})

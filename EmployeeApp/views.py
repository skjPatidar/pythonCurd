from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.http.response import JsonResponse
from .models import Department
from .serializers import DepartmentSerializer
import io

from django.core.files.storage import default_storage

from EmployeeApp.models import Department,Employees
from EmployeeApp.serializers import DepartmentSerializer,EmployeeSerializer


# Create your views here.


@csrf_exempt
def deparatmentApi(request,id=0):
    if request.method == 'GET':
        departments = Department.objects.all()
        department_serializer = DepartmentSerializer(departments, many=True)
        return JsonResponse(department_serializer.data, safe=False)
    elif request.method == 'POST':
        department_data = JSONParser().parse(request)
        department_serializer = DepartmentSerializer(data=department_data)
        if department_serializer.is_valid():
            department_serializer.save()
            return JsonResponse("Added Successfully", safe=False)
        return JsonResponse("Failed to Add", safe=False)
    elif request.method == "PUT":
        department_data= JSONParser().parse(request)
        department=Department.objects.get(DepartmentId=department_data['DepartmentId'])
        department_serializer = DepartmentSerializer(department,data=department_data)
        if department_serializer.is_valid():
            department_serializer.save()
            return JsonResponse("Update success", safe=False)
        return JsonResponse("update Failed",safe=False)
    elif request.method == "DELETE":
        if request.method == 'DELETE':
            try:
                department = Department.objects.get(pk=id)
                department.delete()
                return JsonResponse("Deleted Successfully", safe=False)
            
            except Department.DoesNotExist:
                return JsonResponse({"error": f"Department with id {id} not found"}, status=404)
    


@csrf_exempt
def empolyeeApi(request,id=0):
    if request.method == 'GET':
        employee = Employees.objects.all()
        employee_serializer = EmployeeSerializer(employee, many=True)
        return JsonResponse(employee_serializer.data, safe=False)
    elif request.method == 'POST':
        employee_data = JSONParser().parse(request)
        employee_serializer = EmployeeSerializer(data=employee_data)
        if employee_serializer.is_valid():
            employee_serializer.save()
            return JsonResponse("Added Successfully", safe=False)
        return JsonResponse("Failed to Add", safe=False)
    elif request.method == "PUT":
        employee_data= JSONParser().parse(request)
        employee=Employees.objects.get(EmployeeId=employee_data['EmployeeId'])
        employee_serializer = EmployeeSerializer(employee,data=employee_data)
        if employee_serializer.is_valid():
            employee_serializer.save()
            return JsonResponse("Update success", safe=False)
        return JsonResponse("update Failed",safe=False)
    elif request.method == "DELETE":
        if request.method == 'DELETE':
            try:
                employee = Employees.objects.get(pk=id)
                employee.delete()
                return JsonResponse("Deleted Successfully", safe=False)
            
            except Department.DoesNotExist:
                return JsonResponse({"error": f"Employeee with id {id} not found"}, status=404)
    

@csrf_exempt
def SaveFile(request):
    if request.method == 'POST':
        file = request.FILES['file']
        file_name = default_storage.save(file.name, file)
        return JsonResponse(file_name, safe=False)
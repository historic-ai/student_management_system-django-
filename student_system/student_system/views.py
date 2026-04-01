from django.http import HttpResponse
from django.shortcuts import render
from app1.models import Student
def home(request):
    student=Student.objects.all()
    context={
        "student":
        student
    }
    return render(request,'home.html',context)
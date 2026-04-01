from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Student
# Create your views here.
def add(request):
    if request.method=="POST":
       name=request.POST['name']
       age=request.POST['age']
       course=request.POST['course']
       email=request.POST['email']
       new_task=Student.objects.create(name=name,age=age,course=course,email=email)
       new_task.save()
       return redirect('home')
    
    else:
        return render(request,"new.html")
def delete(request,pk):
    del_task=get_object_or_404(Student,pk=pk)
    del_task.delete()
    return redirect('home')
def edit(request,pk):
    get_task=get_object_or_404(Student,pk=pk)
   
    if request.method=="POST":
       name=request.POST['name']
       age=request.POST['age']
       course=request.POST['course']
       email=request.POST['email']
       get_task.name=name
       get_task.age=age
       get_task.course=course
       get_task.email=email
       get_task.save()
       return redirect('home')
    context={
        'get_task':get_task
    }
    return render(request,"edit.html",context)
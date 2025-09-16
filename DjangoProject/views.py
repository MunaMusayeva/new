from django.http import HttpResponse
from django.shortcuts import render


def hello(request):
    return HttpResponse("Hello, world")

def home(request,username="User"):
    context = {"name":username,"course":"Python Web"}
    return render(request,"home.html",context)

def students(request):
    context = {
        "students":["Muna","Anar","Lala"],
        "show":True
    }
    return render(request,"students.html",context)

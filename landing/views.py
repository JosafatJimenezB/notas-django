from django.shortcuts import render
from datetime import date 

# Create your views here.
def home(request):
    today = date.today()
    stack = ["React", "Django", "Node", "Python"]
    return render(request,"landing/landing.html", {
        "name": "Josafat",
        "age": 24,
        "today": today,
        "stack": stack,
    })
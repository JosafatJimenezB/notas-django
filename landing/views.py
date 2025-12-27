from django.http.response import HttpResponse
from django.shortcuts import render
from datetime import date 

# Create your views here.
def home(request):
    today = date.today()
    stack = [{"id": "python", "name": "python"}, {"id": "django", "name": "django"}, {"id": "react", "name": "react"}, {"id": "node", "name": "node"}]
    return render(request,"landing/landing.html", {
        "name": "Josafat",
        "age": 24,
        "today": today,
        "stack": stack,
    })

def stack_detail(request, tool):
    return HttpResponse(f"Tecnología: {tool}")
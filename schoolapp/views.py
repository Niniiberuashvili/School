from django.shortcuts import render
from django.http import JsonResponse
from .models import Pupil

def index(request):
    pupils = Pupil.objects.all()
    data = [
        {
            "name": p.name,
            "email": p.email,
            "birth date": p.dob,
            "phone number": p.phone_number
        } for p in pupils
    ]
    return JsonResponse(data, safe=False)

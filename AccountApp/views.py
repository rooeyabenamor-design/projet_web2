from django.http import HttpResponse
from django.shortcuts import render

from .models import Specialty


def home(request, name):
    return HttpResponse(f"Hello {name}!!")


def listSpecialities(request):
    specialities = Specialty.objects.prefetch_related('doctors')
    return render(
        request,
        'Account/liste.html',
        {'specialities': specialities},
    )
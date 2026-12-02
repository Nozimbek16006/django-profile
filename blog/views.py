from django.shortcuts import render, get_object_or_404
from .models import *

def dates_list(request):
    dates = Dates.object.all()
    context = {
        'dates': dates
    }
    return render(request, 'davomat/dates_list.html', context)

def dates_with_course(request):
    find_course = get_object_or_404(Dates, course=id)
    context = {
        'courses': find_course
    }
    return render(request, 'davomat/dates_with_course.html', context)


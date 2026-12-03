from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import *

@login_required
def dates_list(request):
    dates = Dates.objects.all()
    context = {
        'dates': dates
    }
    return render(request, 'davomat/dates_list.html', context)
def dates_with_course(request, id):
    find_course = get_object_or_404(Dates, course=id)
    context = {
        'courses': find_course
    }
    return render(request, 'davomat/dates_with_course.html', context)
def course_detail(request, id):
    course = get_object_or_404(Courses, id=id)
    context = {
        'course': course
    }
    return render(request, 'davomat/course_detail.html', context)
def course_students(request, id):
    id = Courses.objects.get(id=id)
    students = Students.objects.filter(course=id)
    context = {
        'students': students
    }
    return render(request, 'davomat/course_students.html', context)
def course_year(request, year):
    students = Students.objects.filter(course_year=year)
    context = {
        'students': students,
        'year': year,
    }
    return render(request, 'davomat/course_year.html', context)

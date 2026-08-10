from django.shortcuts import render

# Create your 


def home(request):
    return render(request, 'home.html')


def student(request):
    return render(request, 'student.html')


def faculty(request):
    return render(request, 'faculty.html')


def courses(request):
    return render(request, 'courses.html')


def contact(request):
    return render(request, 'contact.html')


def about(request):
    return render(request, 'about.html')
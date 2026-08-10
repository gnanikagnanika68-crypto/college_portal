from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('student/', views.student, name='student'),
    path('faculty/', views.faculty, name='faculty'),
    path('courses/', views.courses, name='courses'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
]
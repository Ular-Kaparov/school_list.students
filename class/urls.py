from django.urls import path
from . import views

app_name = 'class'

urlpatterns = [
    path('', views.students_list, name='students_list'),
    path('courses/', views.courses_list, name='courses_list'),
    path('attendance/', views.mark_attendance, name='mark_attendance'),
]

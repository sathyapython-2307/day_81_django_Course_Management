
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('teacher/<int:teacher_id>/', views.courses_by_teacher, name='courses_by_teacher'),
    path('course/<int:course_id>/', views.lessons_by_course, name='lessons_by_course'),
]

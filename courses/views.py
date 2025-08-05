
from django.shortcuts import render
from .models import Teacher, Course

def home(request):
    teachers = Teacher.objects.all()
    courses = Course.objects.all()
    return render(request, 'home.html', {'teachers': teachers, 'courses': courses})

def courses_by_teacher(request, teacher_id):
    teacher = Teacher.objects.get(id=teacher_id)
    courses = teacher.courses.all()
    return render(request, 'courses_by_teacher.html', {'teacher': teacher, 'courses': courses})

def lessons_by_course(request, course_id):
    course = Course.objects.get(id=course_id)
    lessons = course.lessons.all()
    return render(request, 'lessons_by_course.html', {'course': course, 'lessons': lessons})

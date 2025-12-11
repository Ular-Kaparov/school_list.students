from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import students, attendance, courses
from django.views.decorators.http import require_POST
import datetime


def students_list(request):
	today = datetime.date.today()
	studs = students.objects.all()
	students_data = []
	for s in studs:
		att = attendance.objects.filter(student=s, date=today).first()
		
		students_data.append({'student': s, 'present': att.present if att else None})

	return render(request, 'students.html', {
		'students_data': students_data,
		'today': today,
	})


@require_POST
def mark_attendance(request):
	student_id = request.POST.get('student_id')
	present = request.POST.get('present') == 'true'
	today = datetime.date.today()
	s = get_object_or_404(students, id=student_id)
	att, created = attendance.objects.update_or_create(student=s, date=today, defaults={'present': present})
	return JsonResponse({'ok': True, 'student_id': s.id, 'present': att.present})


def courses_list(request):
    cours = courses.objects.all()
    return render(request, 'courses.html', {'courses': cours})

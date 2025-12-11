from django.contrib import admin
from .models import students, courses, attendance


def mark_present(modeladmin, request, queryset):
	queryset.update(present=True)
mark_present.short_description = 'Отметить как пришедших'


def mark_absent(modeladmin, request, queryset):
	queryset.update(present=False)
mark_absent.short_description = 'Отметить как отсутствующих'


@admin.register(students)
class StudentsAdmin(admin.ModelAdmin):
	list_display = ('name', 'age', 'grade')


@admin.register(courses)
class CoursesAdmin(admin.ModelAdmin):
	list_display = ('title',)


@admin.register(attendance)
class AttendanceAdmin(admin.ModelAdmin):
	list_display = ('student', 'date', 'present')
	list_filter = ('date', 'present')
	actions = (mark_present, mark_absent)
	date_hierarchy = 'date'


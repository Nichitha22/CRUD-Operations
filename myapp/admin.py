# Register your models here.
from django.contrib import admin
from .models import Student, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'email', 'age', 'join_date')
    search_fields = ('student_name', 'email')
    filter_horizontal = ('enrolled_courses',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'course_code', 'instructor', 'duration_weeks')
    search_fields = ('course_name', 'course_code')


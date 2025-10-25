from django.db import models

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=10, unique=True)
    instructor = models.CharField(max_length=100)
    duration_weeks = models.PositiveIntegerField()

    def __str__(self):
        return self.course_name


class Student(models.Model):
    student_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    join_date = models.DateField()
    enrolled_courses = models.ManyToManyField(Course, related_name='students')

    def __str__(self):
        return self.student_name

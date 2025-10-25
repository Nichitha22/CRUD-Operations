from rest_framework import serializers
from .models import Student, Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"

class StudentSerializer(serializers.ModelSerializer):
    # Nested view of course info (read only)
    enrolled_courses = CourseSerializer(many=True, read_only=True)
    # Write-only field to assign courses by ID
    course_ids = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(), many=True, write_only=True, required=False
    )

    class Meta:
        model = Student
        fields = ["id", "student_name", "age", "email", "join_date", "enrolled_courses", "course_ids"]

    def create(self, validated_data):
        courses = validated_data.pop("course_ids", [])
        student = Student.objects.create(**validated_data)
        student.enrolled_courses.set(courses)
        return student

    def update(self, instance, validated_data):
        courses = validated_data.pop("course_ids", [])
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if courses:
            instance.enrolled_courses.set(courses)
        return instance

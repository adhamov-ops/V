from django.db import models


class Book(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=255, unique=True)
    duration = models.PositiveSmallIntegerField(default=8)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    course = models.ManyToManyField(Course, related_name='students')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='students', null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
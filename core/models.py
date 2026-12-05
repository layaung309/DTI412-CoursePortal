
from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    employee_code = models.CharField(max_length=10, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="employees"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Course(models.Model):
    code = models.CharField(max_length=10, unique=True)
    title = models.CharField(max_length=200)
    capacity = models.PositiveIntegerField()
    attendees = models.ManyToManyField(
        Employee,
        related_name="courses",
        blank=True
    )

    def __str__(self):
        return self.title


class TrainingRecord(models.Model):
    STATUS_CHOICES = [
        ("COMPLETED", "Completed"),
        ("IN_PROGRESS", "In Progress"),
        ("REGISTERED", "Registered"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    completion_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES
    )
    score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.employee} - {self.course}"

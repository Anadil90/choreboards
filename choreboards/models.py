# choreboards_app/models.py

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('PARENT', 'Parent'),
        ('CHILD', 'Child'),
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='CHILD'
    )

    def __str__(self):
        return self.username


class Choreboard(models.Model):
    parent = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='choreboards'
    )

    title = models.CharField(max_length=100)

    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Task(models.Model):
    choreboard = models.ForeignKey(
        Choreboard,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    task_name = models.CharField(max_length=200)

    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.task_name


class Appointment(models.Model):
    title = models.CharField(max_length=100)

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title


class HouseholdItem(models.Model):
    item_name = models.CharField(max_length=100)

    quantity_needed = models.PositiveIntegerField(default=1)

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.item_name


class Alert(models.Model):
    message = models.CharField(max_length=255)

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.message
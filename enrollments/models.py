from django.db import models

# Create your models here.

from accounts.models import User
from courses.models import Course

class Enrollment(models.Model):

    student = models.ForeignKey(User,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    enrollment_date = models.DateField(auto_now_add=True)


    ENROLLMENT_STATUS_CHOICES = (
        ("pending","pending"),
        ("active","active"),
        ("completed","completed"),
    )

    enrollment_status = models.CharField(max_length=200,choices=ENROLLMENT_STATUS_CHOICES,default="pending")

    PAYMENT_STATUS_CHOICES = (
        ("paid","paid"),
        ("unpaid","unpaid"),
        ("pending","pending")
    )

    payment_status = models.CharField(max_length=200,choices=PAYMENT_STATUS_CHOICES,default="unpaid")

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    
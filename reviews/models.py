from django.db import models

from accounts.models import User
from courses.models import Course

class Review(models.Model):

    student = models.ForeignKey(User,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    feedback = models.TextField()

    rating = models.DecimalField(max_digits=2,decimal_places=1)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)
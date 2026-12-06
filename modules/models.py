from django.db import models
from courses.models import Course

# Create your models here.

class Module(models.Model):

    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='modules')

    module_number = models.PositiveIntegerField(default = 0)

    title = models.CharField(max_length=200)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):

        if not self.module_number:

            last_module = Module.objects.filter(course=self.course).last()

            if last_module:

                self.module_number = last_module.module_number + 1

            else:

                self.module_number = 1

            return super().save(*args, **kwargs)
from django.db import models
from modules.models import Module

class Lesson(models.Model):

    lesson_number = models.PositiveIntegerField(default=0)

    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    duration = models.CharField(max_length=200)

    video_url = models.URLField(null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):

        if not self.lesson_number:

            last_lesson_object = Lesson.objects.filter(module=self.module).last()

            if last_lesson_object:

                self.lesson_number = last_lesson_object.lesson_number + 1

            else:
                self.lesson_number = 1

        return super().save(*args, **kwargs)
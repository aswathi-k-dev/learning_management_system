from rest_framework import serializers 
from modules.models import Module
from courses.models import Course

from lessons.models import Lesson
from lessons.serializers import LessonSerializer


class ModuleSerializer(serializers.ModelSerializer):

    course = serializers.StringRelatedField(read_only = True)

    lessons = serializers.SerializerMethodField(read_only = True)

    lesson_count = serializers.SerializerMethodField(read_only = True)

    class Meta:
        model = Module 
        fields = "__all__" 
        read_only_fields = ['id','course','module_number','created_at','updated_at']

    def get_lessons(self,obj):

        lesson_object = Lesson.objects.filter(module=obj)

        serializer_instance = LessonSerializer(lesson_object,many=True)

        return serializer_instance.data

    def get_lesson_count(self,obj):

        return Lesson.objects.filter(module=obj).count()
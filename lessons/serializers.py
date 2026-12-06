from rest_framework import serializers
from lessons.models import Lesson


class LessonSerializer(serializers.ModelSerializer):

    module = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Lesson
        fields = "__all__"
        read_only_fields = ['id','lesson_number','module','created_at','updated_at']
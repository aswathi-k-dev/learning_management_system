from rest_framework import serializers

from reviews.models import Review

class ReviewSerializer(serializers.ModelSerializer):

    course = serializers.StringRelatedField(read_only=True)
    student = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Review

        fields = "__all__"

        read_only_fields = ["course","student","id","created_at","updated_at"]
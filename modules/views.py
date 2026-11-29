from django.shortcuts import render

from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from courses.permissions import TrainerOnly
from courses.models import Course

from modules.serializers import ModuleSerializer
from modules.models import Module

# Create your views here.

class ModuleCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [TrainerOnly]

    def post(self, request, pk):

        course_object = Course.objects.get(id=pk)

        form_data = request.data

        serializer_instance = ModuleSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(course=course_object)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)



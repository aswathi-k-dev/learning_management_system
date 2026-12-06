from django.shortcuts import render,get_object_or_404

from rest_framework import authentication
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from courses.permissions import TrainerOnly
from courses.models import Course

from modules.serializers import ModuleSerializer
from modules.models import Module
from modules.permissions import ModuleTrainerOnly

# Create your views here.

class ModuleCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [TrainerOnly]

    def post(self, request, pk):

        course_object = get_object_or_404(Course,id=pk)

        self.check_object_permissions(request,course_object)

        form_data = request.data

        serializer_instance = ModuleSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(course=course_object)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)


class ModuleRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [ModuleTrainerOnly]

    serializer_class = ModuleSerializer
    queryset = Module.objects.all()

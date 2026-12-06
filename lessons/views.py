from django.shortcuts import render,get_object_or_404

# Create your views here.

from rest_framework.views import APIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from lessons.serializers import LessonSerializer
from lessons.permissions import LessonTrainerOnly,LessonTrainerPermission
from lessons.models import Lesson

from modules.models import Module

class LessonCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [LessonTrainerOnly]

    def post(self, request, pk):

        module_object = get_object_or_404(Module, id=pk)
        
        form_data = request.data
        
        self.check_object_permissions(request, module_object)
        
        serializer_instance = LessonSerializer(data=form_data)
        
        if serializer_instance.is_valid():
        
            serializer_instance.save(module=module_object)
        
            return Response(serializer_instance.data)
                    
        else:
        
            return Response(serializer_instance.errors)

           

class LessonRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [LessonTrainerPermission]

    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()

    


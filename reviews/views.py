from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response
from rest_framework import permissions,authentication

from rest_framework_simplejwt.authentication import JWTAuthentication

from reviews.models import Review
from reviews.serializers import ReviewSerializer

from enrollments.permissions import IsStudent

from courses.models import Course

class ReviewListView(ListAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = ReviewSerializer
    queryset = Review.objects.all()

class ReviewCreateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudent]

    def post(self,request,pk=None):

        form_data = request.data

        serializer_instance = ReviewSerializer(data=form_data)

        instance = get_object_or_404(Course,id=pk)

        self.check_object_permissions(request,instance)

        if serializer_instance.is_valid():

            serializer_instance.save(course=instance,student=request.user)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class ReviewRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudent]

    serializer_class = ReviewSerializer
    queryset = Review.objects.all()
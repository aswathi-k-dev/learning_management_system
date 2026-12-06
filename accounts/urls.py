from django.urls import path

from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

from accounts.views import TrainerCreateView
from accounts.views import StudentCreateView,StudentProfileUpdateView,StudentProfileDetailView
from accounts.views import TrainerProfileUpdateView
from accounts.views import TrainerProfileDetailView




urlpatterns = {

    # register trainer and student

    path("trainer/register/",TrainerCreateView.as_view()),
    path("student/register/",StudentCreateView.as_view()),

    # token generation 
    path("token/",ObtainAuthToken.as_view()),

    # profile completion 

    path("profile/complete/",TrainerProfileUpdateView.as_view()),

    # jwt access token 

    path("jwt/token/",TokenObtainPairView.as_view()),

    # refresh token 

    path("jwt/token/refresh/",TokenRefreshView.as_view()),

    # student profile update

    path("student/profile/complete/",StudentProfileUpdateView.as_view()),

    
    




}
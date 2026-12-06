from django.urls import path
from lessons.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns = [
    # route to create lessons inside the module

    path("create/<int:pk>/",LessonCreateView.as_view()),
    path("retrieve/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),
    
]
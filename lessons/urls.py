from django.urls import path
from lessons.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns = [
    # route to create lessons inside the module
    path("create/<int:pk>/",LessonCreateView.as_view()),

    # route to retrieve lessons inside the module
    path("retrieve/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),


    # route to update lessons inside the module

    path("update/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),

    # route to delete lessons inside the module

    path("delete/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),

]
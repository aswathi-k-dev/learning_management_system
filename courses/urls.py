from django.urls import path

from courses.views import CourseListView,CourseCreateView,CourseRetrieveUpdateDeleteView

urlpatterns = {
    # route to list  courses
    path("list/",CourseListView.as_view()),

    # route to create courses
    path("create/",CourseCreateView.as_view()),

    # route to detail courses
    path("retrieve/<int:pk>",CourseRetrieveUpdateDeleteView.as_view()),

    # route to update courses
    path("update/<int:pk>",CourseRetrieveUpdateDeleteView.as_view()),

    # route to delete  courses
    path("delete/<int:pk>",CourseRetrieveUpdateDeleteView.as_view())

}
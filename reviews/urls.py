from django.urls import path

from reviews.views import ReviewListView,ReviewCreateView,ReviewRetrieveUpdateDeleteView

urlpatterns = [
    path("all/",ReviewListView.as_view()),

    path("create/<int:pk>/",ReviewCreateView.as_view()),

    path("detail/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view())
]
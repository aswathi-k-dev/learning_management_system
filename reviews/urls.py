from django.urls import path

from reviews.views import ReviewListView,ReviewCreateView,ReviewRetrieveUpdateDeleteView

urlpatterns = [

    # route to list reviews
    path("all/",ReviewListView.as_view()),

    # route to create reviews

    path("create/<int:pk>/",ReviewCreateView.as_view()),

    # route to retrieve reviews

    path("detail/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view()),

    # route to update reviews
    path("update/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view()),

    # route to delete views
    path("delete/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view()),


]
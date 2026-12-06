from django.urls import path

from enrollments.views import EnrollmentListView,EnrollmentCreateView
from enrollments.views import EnrollmentRetreiveUpdateDeleteView

urlpatterns = [

    # route to enrollment list
    path("all/",EnrollmentListView.as_view()),

    path("join/<int:pk>/",EnrollmentCreateView.as_view()),
    path("Detail/<int:pk>/",EnrollmentRetreiveUpdateDeleteView.as_view()),
]
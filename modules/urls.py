from django.urls import path
from modules.views import ModuleCreateView,ModuleRetrieveUpdateDeleteView

urlpatterns = {

    # route to create modules
    path('create/<int:pk>/',ModuleCreateView.as_view()),

    # route to retrieve modules
    path('retrieve/<int:pk>/',ModuleCreateView.as_view()),

    # route to update modules
    path('update/<int:pk>/',ModuleCreateView.as_view()),

    # route to delete modules
    path('delete/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view()),


}

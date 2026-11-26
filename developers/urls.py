from django.urls import path
from .views import DeveloperListView, DeveloperDetailView

urlpatterns = [
    path("developers/", DeveloperListView.as_view(), name="developer-list"),
    path("developers/<int:pk>/", DeveloperDetailView.as_view(), name="developer-detail"),
]

from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("project/new/", views.create_project, name="create_project"),
    path("project/<int:pk>/", views.project_detail, name="project_detail"),
    
]

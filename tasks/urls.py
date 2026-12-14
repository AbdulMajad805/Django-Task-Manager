from django.urls import path
from . import views

urlpatterns = [
    # ... existing ...
    path("task/<int:pk>/done/", views.mark_task_done, name="mark_task_done"),
    path("task/<int:pk>/delete/", views.delete_task, name="delete_task"),
]

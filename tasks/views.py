from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib.auth.decorators import login_required
from .models import Task


@login_required
def mark_task_done(request, pk):
    task = get_object_or_404(Task, pk=pk, project__owner=request.user)
    task.status = "DONE"
    task.save()
    messages.success(request, f"Task '{task.title}' marked as done ✅")
    return redirect("project_detail", pk=task.project.pk)


@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, project__owner=request.user)
    if request.method == "POST":
        project_pk = task.project.pk
        title = task.title
        task.delete()
        messages.warning(request, f"Task '{title}' was deleted.")
        return redirect("project_detail", pk=project_pk)
    return render(request, "task_confirm_delete.html", {"task": task})

from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Project
from .forms import ProjectForm
from tasks.models import Task
from tasks.forms import TaskForm
from django.core.paginator import Paginator


@login_required
def dashboard(request):
    projects_list = Project.objects.filter(owner=request.user).order_by("-created_at")
    paginator = Paginator(projects_list, 6)  # 6 projects per page
    page_number = request.GET.get("page")
    projects = paginator.get_page(page_number)

    tasks = Task.objects.filter(project__owner=request.user)
    return render(request, "dashboard.html", {"projects": projects, "tasks": tasks})


@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, f"Project '{project.name}' created successfully!")
            return redirect("dashboard")
    else:
        form = ProjectForm()
    return render(request, "project_form.html", {"form": form})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            messages.success(request, f"Task '{task.title}' added!")
            return redirect("project_detail", pk=project.pk)
    else:
        form = TaskForm()

    tasks = Task.objects.filter(project=project)
    return render(
        request,
        "project_details.html",
        {
            "project": project,
            "tasks": tasks,
            "form": form,
        },
    )

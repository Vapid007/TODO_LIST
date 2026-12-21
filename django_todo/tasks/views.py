from django.shortcuts import get_object_or_404, redirect, render
from .forms import TaskForm
from .models import Task


def task_list(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect("task_list")

    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {
        "form": TaskForm(),
        "tasks": tasks,
        "total_count": tasks.count(),
        "done_count": tasks.filter(completed=True).count(),
        "active_count": tasks.filter(completed=False).count(),
    })


def toggle_task(request, pk):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=pk)
        task.completed = not task.completed
        task.save(update_fields=["completed"])
    return redirect("task_list")


def delete_task(request, pk):
    if request.method == "POST":
        get_object_or_404(Task, pk=pk).delete()
    return redirect("task_list")

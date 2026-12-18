from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Project, Task
from django.contrib.auth.models import User


def home(request):
    return render(request, 'tasks/home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'tasks/register.html', {'form': form})

@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user)

    return render(request, 'tasks/dashboard.html', {
        'projects': projects
    })

@login_required
def create_project(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')

        Project.objects.create(
            name=name,
            description=description,
            owner=request.user
        )

        return redirect('dashboard')

    return render(request, 'tasks/create_project.html')

@login_required
def create_project(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')

        Project.objects.create(
            name=name,
            description=description,
            owner=request.user
        )

        return redirect('dashboard')

    return render(request, 'tasks/create_project.html')

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    tasks = project.tasks.all()

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='Completed').count()
    if total_tasks > 0:
         progress = int((completed_tasks / total_tasks) * 100)
    else:
        progress = 0
    pending_tasks = tasks.filter(status='Pending').count()
    in_progress_tasks = tasks.filter(status='In Progress').count()

    return render(request, 'tasks/project_detail.html', {
        'project': project,
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'in_progress_tasks': in_progress_tasks,
        'progress': progress,
    })

@login_required
def create_task(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    users = User.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        priority = request.POST.get('priority')
        due_date = request.POST.get('due_date')
        assigned_id = request.POST.get('assigned_to')

        assigned_user = User.objects.filter(
            id=assigned_id
        ).first() if assigned_id else None

        Task.objects.create(
            project=project,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date or None,
            assigned_to=assigned_user
        )

        return redirect('project_detail', project_id=project.id)

    return render(request, 'tasks/create_task.html', {
        'project': project,
        'users': users
    })

@login_required
def update_task_status(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    if request.method == 'POST':
        status = request.POST.get('status')

        if status in ['Pending', 'In Progress', 'Completed']:
            task.status = status
            task.save()

    return redirect('project_detail', project_id=task.project.id)

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    project_id = task.project.id

    if request.method == 'POST':
        task.delete()

    return redirect('project_detail', project_id=project_id)
@login_required
def edit_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    users = User.objects.all()

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.priority = request.POST.get('priority')
        task.due_date = request.POST.get('due_date') or None

        assigned_id = request.POST.get('assigned_to')

        task.assigned_to = User.objects.filter(
            id=assigned_id
        ).first() if assigned_id else None

        task.save()

        return redirect('project_detail', project_id=task.project.id)

    return render(request, 'tasks/edit_task.html', {
        'task': task,
        'users': users
    })

@login_required
def edit_project(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == 'POST':
        project.name = request.POST.get('name')
        project.description = request.POST.get('description')

        project.save()

        return redirect('dashboard')

    return render(request, 'tasks/edit_project.html', {
        'project': project
    })

@login_required
def delete_project(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == 'POST':
        project.delete()

    return redirect('dashboard')
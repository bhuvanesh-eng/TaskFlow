from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-project/', views.create_project, name='create_project'),
    path('project/<int:project_id>/', views.project_detail, name='project_detail'),
    path( 'project/<int:project_id>/create-task/',views.create_task, name='create_task'),
    path('task/<int:task_id>/update-status/',views.update_task_status,name='update_task_status'),
    path('task/<int:task_id>/delete/',views.delete_task,name='delete_task'),
    path('task/<int:task_id>/edit/',views.edit_task,name='edit_task'),
    path('project/<int:project_id>/edit/',views.edit_project,name='edit_project'),
    path('project/<int:project_id>/delete/',views.delete_project,name='delete_project'),
]
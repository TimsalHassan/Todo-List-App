from django.urls import path
from . import views

urlpatterns = [
    path('', views.TaskList.as_view(), name='tasklist'),
    path('add_tasks/', views.AddTask.as_view(), name='add_task'),
    path('<int:id>/', views.UpdateTask.as_view(), name="updatetask"),
    path('delete/<int:id>/', views.DeleteTask.as_view(), name="deletetask"),
]
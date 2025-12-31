from django.shortcuts import redirect, render, HttpResponseRedirect
from .models import Task
from .forms import AddTaskForm
from django.views.generic.base import TemplateView, RedirectView
from django.views import View

# Create your views here.

class TaskList(TemplateView):
    template_name = 'task/task_list.html'
    def get_context_data(self,*args, **kwargs):
        context = super().get_context_data(**kwargs)
        tasks = Task.objects.all()
        context={'tasks':tasks}
        return context


class AddTask(TemplateView):
    template_name = 'task/add_task.html'
    def get_context_data(self,*args, **kwargs):
        context = super().get_context_data(**kwargs)
        fm = AddTaskForm()
        context={'form':fm}
        return context
    
    def post(self, request):
        fm = AddTaskForm(request.POST)
        if fm.is_valid():
            fm.save()
        return HttpResponseRedirect('/')
    

class UpdateTask(View):
    def get(self, request, id):
        tk = Task.objects.get(pk=id)
        fm = AddTaskForm(instance=tk)
        return render(request, 'task/update_task.html', {'form': fm})
    
    def post(self, request, id):
        tk = Task.objects.get(pk=id)
        fm = AddTaskForm(request.POST, instance=tk)
        if fm.is_valid():
            fm.save()
        return HttpResponseRedirect('/')

class DeleteTask(RedirectView):
    url = '/'
    def get_redirect_url(self, *args, **kwargs):
        id = self.kwargs.get('id')
        task = Task.objects.get(pk=id)
        task.delete()
        return super().get_redirect_url(*args, **kwargs)
    
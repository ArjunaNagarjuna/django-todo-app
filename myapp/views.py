from django.shortcuts import render,redirect
from.models import Task
from.forms import TodoForm
from django.views.generic import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, DeleteView
from django.urls import reverse_lazy

# Create your views here.
class Tasklistview(ListView):
    model=Task
    template_name='myapp/index.html'
    context_object_name='task_list'


class Taskdetailview(DetailView):
    model=Task
    template_name='myapp/detail.html'
    context_object_name='task'
class Taskupdateview(UpdateView):
    model=Task
    template_name='myapp/edit.html'
    context_object_name='task'
    fields=('name','priority','date')
    def get_success_url(self):
        return reverse_lazy('cbvdetail',kwargs={'pk':self.object.id})

class Taskdeleteview(DeleteView):
    model=Task
    template_name='myapp/delete.html'
    success_url=reverse_lazy('cbvindex')    


def index(request):
    task_list = Task.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        priority = request.POST.get('priority')
        date = request.POST.get('date')
        task = Task(name=name, priority=priority,date=date)
        task.save()
        return redirect('/')
    return render(request, 'myapp/index.html', {'task_list': task_list})




def delete(request, task_id):
    task = Task.objects.get(id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('/')
    return render(request, 'myapp/delete.html', {'task': task})


def update(request, task_id):
    task = Task.objects.get(id=task_id)
    form = TodoForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'myapp/edit.html', {'form': form, 'task': task})
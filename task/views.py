from django.core.checks import messages
from django.shortcuts import redirect, render
from .models import *
from django.db.models import Q

# Create your views here.
def newTask(request):

    if request.method == 'POST':
        form = request.POST
        title = form.get('title')
        description = form.get('description')

        Task.objects.create(
            title = title,
            description = description 
        )
        return redirect('view')


    
   
    return render(request,'new_task.html')

def View(request):

    
    if 'que'in request.GET:
        q = request.GET['que']
        # tasks = Task.objects.filter(title__icontains=q)
        #try using another thing that is not task and loop through it   
        tasks = Task.objects.filter(Q(title__icontains=q) | Q(description__icontains=q))

    else:
        tasks = Task.objects.all()
    context = {
        'tasks': tasks 


    }
   


    return render(request,'view.html',context)


def update(request,pk):
     task =Task.objects.get(pk=pk)
     if request.method == 'POST':
         form = request.POST

         title = form.get('title')
         description= form.get('description')

         

         task.title = title
         task.description = description
         task.save()
         return redirect('view')

      
     return render(request,'update.html', {'task': task}) 

def delete(request,pk):
    task =Task.objects.get(pk=pk)
   

    if request.method == 'POST':    
        
         task.delete()

         return redirect('view')
    
    
       
        

    return render(request,'delete.html',{'task':task})


from django.urls import path
from .import views

urlpatterns = [
    path('new_task/',views.newTask,name="task"),
    path('',views.View,name="view"),
    path('update/<int:pk>/',views.update,name='update'),
    path('delete/<int:pk>/',views.delete,name='delete'),


  
]
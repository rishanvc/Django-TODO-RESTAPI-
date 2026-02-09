from django.shortcuts import render
from rest_framework import generics
from .serializers import *
from .models import *


#CRUD operations

class ListTodo(generics.ListAPIView):       #read
    queryset=ToDo.objects.all()
    serializer_class=ToDoSerializer


    
class DetailTodo(generics.RetrieveUpdateAPIView):       #update
    queryset=ToDo.objects.all()
    serializer_class=ToDoSerializer


class CreateTodo(generics.CreateAPIView):       #create
    queryset=ToDo.objects.all()
    serializer_class=ToDoSerializer


class DeleteTodo(generics.DestroyAPIView):       #delte
    queryset=ToDo.objects.all()
    serializer_class=ToDoSerializer



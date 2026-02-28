from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello_world, name= "hello_world"),
    path('', create_book/, views.create_book, name= "create_book"),
    path('book/<int:pk>/delete/', views.delete_book, name= "delete_book"),
    path

]

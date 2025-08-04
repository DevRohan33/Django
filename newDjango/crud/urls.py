from django.urls import path
from . import views
from crud.views import *

urlpatterns = [
    path('create/', views.create, name='create'),
    path('records/', views.records, name='records'),
    path("delete/<int:id>" , delete, name="delete"),
    path("update/<int:id>" , update, name="update")
    
]

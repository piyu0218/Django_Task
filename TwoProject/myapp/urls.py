from django.urls import path
from .views import *

urlpatterns = [
    path('',todo_list,name='todo_list'),
    path('todo_create/',todo_create,name='todo_create'),
    path('<int:pk>/todo_delete/',todo_delete,name='todo_delete'),
    path('<int:pk>/todo_update/',todo_update,name='todo_update'),
    # path(),
    # path(),
]
from django.urls import path
from . import views

urlpatterns = [
    path('expense/', views.expense_list, name='expense_list'),
    path('expense/create/', views.expense_create, name='expense_create'),
    path('expense/<int:pk>/update/', views.expense_update, name='expense_update'),
]
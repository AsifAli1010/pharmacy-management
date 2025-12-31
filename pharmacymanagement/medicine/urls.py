from . import views
from django.urls import path

urlpatterns = [

    path('',views.medicine_list,name='medicine_list'),
    path('add/',views.add_medicine,name='add_medicine'),
    path('update/<int:pk>/',views.update_medicine,name='update_medicine'),
    path('delete/<int:pk>/',views.delete_medicine,name='delete_medicine'),

]
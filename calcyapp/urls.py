from django.urls import path 

from . import views

urlpatterns = [
   path("getaddpage/", views.AdditionPage, name="getaddpage"),
   path('addition/', views.Addition, name='addition'),
   path('subtractionpage/', views.subtractionpage, name='subtractionpage'),
   path('subtraction/', views.subtraction, name='subtraction'),
   path('getmultiplication/', views.getmultiplication, name='getmultiplication'),
   path('multiplication/', views.multiplication, name='multiplication'),
   path('getdivision/', views.getdivision, name='getdivision'),
   path('division/', views.division, name='division'),
   path('getfloordivision/', views.getfloordivision, name='getfloordivision'),
   path('floordivision/', views.floordivision, name='floordivision'),
   path('getmodulo/', views.getmodulo, name='getmodulo'),
   path('modulo/', views.modulo, name='modulo'),
   path('getexponent/', views.getexponent, name='getexponent'),
   path('exponent/', views.exponent, name='exponent')
   
]
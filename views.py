from django.shortcuts import render
from django.http import HttpResponse




def home (request):
   return HttpResponse ('hello world!!! i am Hana') 



from django.shortcuts import render

def home(request):
    return render(request, 'greg/home.html')

# Create your views here.

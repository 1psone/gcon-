from django.shortcuts import render

def home(request):
    return render(request, 'loja/index.html')
def login(request):
    return render(request, 'loja/login.html')
# Create your views here.
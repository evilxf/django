from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("<h1>Привет, МИР!</h1>")

def second_page(request):
    return render(request, 'second_page.html')
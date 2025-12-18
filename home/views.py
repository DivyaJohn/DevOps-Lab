from django.shortcuts import render

def index(request):
    context = {
        'title': 'Welcome to Django',
        'message': 'Your Django application is running successfully!'
    }
    return render(request, 'home/index.html', context)

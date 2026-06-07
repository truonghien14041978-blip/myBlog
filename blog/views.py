from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    ho_ten = "Khánh Minh"
    diem = [8, 6, 10]

    context = {
        'username': ho_ten,
        'grades': diem,
        'average': sum(diem) / len(diem)
    }
    return render(request, 'blog/home.html', context)
def register(request):
    return render(request, 'blog/register.html')
def news(request):
    return render(request, "blog/news.html")




from django.shortcuts import render, redirect
from django.contrib import messages  

# THÊM LẠI HÀM HOME NÀY ĐỂ HẾT LỖI
def home(request):
    return render(request, 'blog/home.html')

def register(request):
    return render(request, 'blog/register.html')

def news(request):
    return render(request, "blog/news.html")

# Hàm Franchising nhận dữ liệu POST và hiển thị thông báo thành công
def Franchising(request):
    if request.method == "POST":
        # Tạo thông báo thành công
        messages.success(request, "Đã gửi thông tin liên hệ thành công!")
        
        # Load lại đúng trang Franchising để hiển thị thông báo
        return redirect(request.path) 
        
    return render(request, "blog/Franchising.html")

def store(request):
    return render(request, "blog/store.html")

def about(request):
    return render(request, "blog/about.html")   
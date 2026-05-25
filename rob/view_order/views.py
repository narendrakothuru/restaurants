from django.shortcuts import render

# Create your views here.
def view_order(request):
    return render(request,'view_order.html')

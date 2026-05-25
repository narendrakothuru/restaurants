from django.shortcuts import render

# Create your views here.
def waiter_dashboard(request):
    return render(request,'waiter_dashboard.html')

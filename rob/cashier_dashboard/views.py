from django.shortcuts import render

# Create your views here.
def cashier_dashboard(request):
    return render(request,'cashier_dashboard.html')

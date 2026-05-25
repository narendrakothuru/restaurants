from django.shortcuts import render

# Create your views here.
def kitchen_dashboard(request):
    return render(request,'kitchen_dashboard.html')

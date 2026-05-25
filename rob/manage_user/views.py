from django.shortcuts import render,redirect
from django.db import IntegrityError
from manage_user.models import User
# Create your views here.
def manage_user(request):
    message = ""

    if request.method == "POST":
        name = request.POST['name']
        role = request.POST['role']
        phone = request.POST['phone']
        email = request.POST.get('email')
        status = request.POST['status']

        
        if User.objects.filter(phone=phone).exists():
            message = "Phone number already exists!"
        elif email and User.objects.filter(email=email).exists():
            message = "Email already exists!"
        else:
            User.objects.create(
                name=name,
                role=role,
                phone=phone,
                email=email,
                status=status
            )
            return redirect('manage_user')  # refresh page

    users = User.objects.all()
    return render(request, 'manage_user.html', {
        'users': users,
        'message': message
    })


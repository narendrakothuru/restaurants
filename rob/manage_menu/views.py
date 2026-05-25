from django.shortcuts import render, redirect
from .models import MenuItem
# Create your views here.
def manage_menu(request):
    message = ""

    if request.method == "POST":
        item_name = request.POST['item_name']
        category = request.POST['category']
        food_type = request.POST['food_type']
        price = request.POST['price']
        availability = request.POST['availability']
        qr_code = request.POST['qr_code']
        image = request.FILES['image']

        if MenuItem.objects.filter(item_name=item_name).exists():
            message = "Item already exists!"
        else:
            MenuItem.objects.create(
                item_name=item_name,
                category=category,
                food_type=food_type,
                price=price,
                availability=availability,
                qr_code=qr_code,
                image=image
            )
            return redirect('manage_menu')
        
    

    menu_items = MenuItem.objects.all()
    return render(request, 'manage_menu.html', {
        'menu_items': menu_items,
        'message': message
    })

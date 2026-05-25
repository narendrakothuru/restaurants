from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from manage_menu.models import MenuItem
from restaurant.models import Orders
from django.utils import timezone
import json
def qr_menu(request):
    category = request.GET.get('category', 'all')
    food_type = request.GET.get('food_type', 'all')

    items = MenuItem.objects.all()

    if category != "all":
        items = items.filter(category=category)

    if food_type != "all":
        items = items.filter(food_type=food_type)

    return render(request, 'qr_menu.html', {
        'items': items,
        'category': category,
        'food_type': food_type
    })

@csrf_exempt
def place_order(request):
    if request.method == 'POST':
        try:
            # We would parse cart items from json data here if we had an OrderItem model
            # data = json.loads(request.body)
            # For now, just create an order to trigger the live tracking UI
            
            new_order = Orders.objects.create(
                order_time=timezone.now(),
                order_method='QR',
                status='placed'
            )
            return JsonResponse({'success': True, 'order_id': new_order.order_id})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)







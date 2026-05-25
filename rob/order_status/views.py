from django.shortcuts import render
from django.http import JsonResponse
from restaurant.models import Orders

def order_status(request):
    # Live API polling endpoint for real time updates
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('api'):
        # Usually we'd filter by request.user or session. For demo, just grab latest active.
        latest_order = Orders.objects.exclude(status__iexact='completed').last()
        if latest_order:
            return JsonResponse({'order_id': latest_order.order_id, 'status': latest_order.status or 'placed'})
        return JsonResponse({'order_id': None, 'status': 'completed'})
    
    # Grab the latest order to track for the customer interface
    latest_order = Orders.objects.exclude(status__iexact='completed').last()
    
    # Define mapping of statuses to show mock data since the table doesn't track items intrinsically here
    context = {
        'order': latest_order,
    }
    
    return render(request, 'order_status.html', context)

from django.shortcuts import render
from django.db.models import Sum
from restaurant.models import Orders, BillPayment, RestaurantTable

def view_report(request):
    # Calculate Total Orders
    total_orders = Orders.objects.count()

    # Calculate Total Revenue (Assuming successful payments are marked as 'paid', or we sum all if we want to be safe)
    # Using 'total_amount' if 'final_amount' is null. We'll try to sum 'total_amount' for simplicity
    revenue_agg = BillPayment.objects.filter(payment_status__iexact='paid').aggregate(total=Sum('total_amount'))
    total_revenue = revenue_agg['total'] or 0.00

    # Table Occupancy
    total_tables = RestaurantTable.objects.count()
    occupied_tables = RestaurantTable.objects.filter(status__iexact='occupied').count()
    
    # Alternatively count occupied tables from active Orders to be ultra-safe:
    # occupied_tables = Orders.objects.filter(status__iexact='active').values('table').distinct().count()
    
    available_tables = total_tables - occupied_tables
    if available_tables < 0:
        available_tables = 0 # Safety bounds

    context = {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'occupied_tables': occupied_tables,
        'available_tables': available_tables,
        'total_tables': total_tables,
    }

    return render(request, 'view_report.html', context)

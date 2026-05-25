from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from restaurant.models import Orders, BillPayment
from decimal import Decimal

# Create your views here.
def payment(request):
    # Try to get order_id from GET param, otherwise get the latest order
    order_id = request.GET.get('order_id')
    
    if order_id:
        try:
            order = Orders.objects.get(order_id=order_id)
        except Orders.DoesNotExist:
            order = Orders.objects.order_by('-order_id').first()
    else:
        order = Orders.objects.order_by('-order_id').first()
        
    context: dict[str, str | float] = {
        'order_id': "UNKNOWN",
        'subtotal': 0.0,
        'tax': 0.0,
        'total_amount': 0.0,
        # Default test key that works for frontend UI preview of Razorpay
        'razorpay_key': 'rzp_test_2u9XqJz4vL1M8v' 
    }
    
    if order:
        # Check if BillPayment exists
        bill = BillPayment.objects.filter(order=order).first()
        if bill:
            context['order_id'] = f"ORD-{order.order_id}"
            context['raw_order_id'] = order.order_id
            context['total_amount'] = float(bill.final_amount or bill.total_amount)
            context['tax'] = float(bill.tax or 0.0)
            context['subtotal'] = float(bill.total_amount) - float(context.get('tax', 0.0))
        else:
            # For live testing, if no bill is found, create a dynamic bill amount based on cart or mock
            # Default fallback for live display
            context['order_id'] = f"ORD-{order.order_id}"
            context['raw_order_id'] = order.order_id
            
            # Since we don't have OrderItem, we'll fetch amount passed via GET or create a default dynamic value
            amount_param = request.GET.get('amount')
            if amount_param:
                total_amt = float(amount_param)
            else:
                total_amt = float(request.session.get('cart_total', 1450.00))
                
            tax = round(float(total_amt * 0.05), 2)
            sub_total = round(float(total_amt - tax), 2)
            
            context['total_amount'] = total_amt
            context['tax'] = tax
            context['subtotal'] = sub_total

    return render(request, 'payment.html', context)

@csrf_exempt
def payment_success(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order_id_str = data.get('order_id', '').replace('ORD-', '')
            payment_id = data.get('payment_id')
            
            # Sync to the database
            order = Orders.objects.get(order_id=order_id_str)
            bill = BillPayment.objects.filter(order=order).first()
            if bill:
                bill.payment_status = 'Success'
                bill.payment_method = 'ONLN'
                bill.save()
            
            order.status = 'placed' # Or whatever default after payment
            order.save()
            
            return JsonResponse({'success': True, 'message': 'Payment synced successfully'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request'})

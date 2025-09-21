from django.shortcuts import render
from django.http import JsonResponse
from mpesa_stk import MpesaSTK
from django.http import HttpResponse

# Create your views here.
mpesa = MpesaSTK(
    consumer_key= "t7UATkP7qrF3JjyrGCP9zEZWnlf9M8hBHl0ZodmTvFMFr0A9",
    consumer_secret="VMbAO9gVvtgyYRYtFjHLB2AL8IixRdqoSHyVZvWxlBE9r8SjqqU64GPm4K4e6OjE",
    shortcode="174379",
    passkey="bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919",
    callback_url=""
)

def home(request):
    return HttpResponse("Welcome to the M-Pesa demo!")

def pay_form(request):
    return render(request, 'payments/pay.html')


def format_phone_number(phone):
    """
    Convert a Kenyan phone number to international format.
    Example: 0701519479 → 254701519479
    """
    phone = phone.strip()
    if phone.startswith("0"):
        phone = "254" + phone[1:]
    elif phone.startswith("+"):
        phone = phone[1:]  # remove + if present
    return phone

def initiate_stk_push(request):
    phone = request.GET.get("phone")
    amount = request.GET.get ("amount")

    if not phone or not amount:
      return JsonResponse({"error":"phone and amount are required."}, status=400)
    
    phone = format_phone_number(phone)

    response = mpesa.lipa_na_mpesa_online(
       phone_number = phone,
       amount = int(amount),
       account_reference="DemoPayment",
       transaction_desc="STK Push Demo"
    )
    return JsonResponse(response)







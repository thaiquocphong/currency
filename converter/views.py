# Create your views here.
import requests
from django.shortcuts import render

def home(request):
    result = None
    formatted_result = None
    to_currency = None
    if request.method == "POST":
        amount = float(request.POST['amount'])
        from_currency = request.POST['from_currency']
        to_currency = request.POST['to_currency']

        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            rate = data["rates"].get(to_currency)

            if rate:
                result = round(amount * rate, 2)
                # Format tiền tệ với dấu phẩy ngăn cách
                formatted_result = f"{result:,.2f} {to_currency}"
            else:
                formatted_result = "Invalid currency!"
        else:
            formatted_result = "API Error!"
    
    currencies = ["USD", "EUR", "GBP", "JPY", "VND", "INR"]
    return render(request, "converter/home.html", {
        "result": formatted_result,
        "currencies": currencies
    })

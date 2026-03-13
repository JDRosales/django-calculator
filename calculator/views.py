from django.shortcuts import render
from .models import Calculation

def calculator_view(request):
    result = None
    operation = None

    if request.method == "POST":
        num1 = request.POST.get("num1")
        num2 = request.POST.get("num2")
        operation = request.POST.get("operation")

        if num1 and num2:
            num1 = float(num1)
            num2 = float(num2)

            if operation == "add":
                result = num1 + num2
            elif operation == "subtract":
                result = num1 - num2
            elif operation == "multiply":
                result = num1 * num2
            elif operation == "divide":
                result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

            # ⭐ SAVE TO DATABASE HERE
            if isinstance(result, (int, float)):  # avoid saving "Cannot divide by zero"
                Calculation.objects.create(
                    num1=num1,
                    num2=num2,
                    operation=operation,
                    result=result
                )

    return render(request, "calculator/calculator.html", {
        "result": result,
        "operation": operation
    })
from django.shortcuts import render

# Create your views here.
def AdditionPage(request):
    return render(request, "Addition.html")


def Addition(request):
    num1 = request.GET["num1"]
    num2 = request.GET["num2"]

    answer = int(num1) + int(num2)
    return render(request, "Addition.html", {"num1":num1, "num2": num2, "answer": answer})

def subtractionpage(request):
    return render(request, "subtraction.html")

def subtraction(request):
    num1 = request.GET["num1"]
    num2 = request.GET["num2"]

    answer = int(num1) - int(num2)
    return render(request, "subtraction.html", {"num1":num1, "num2": num2, "answer": answer})

def getmultiplication(request):
    return render(request, 'multiplication.html')

def multiplication(request):
    num1 = request.GET["num1"]
    num2 = request.GET["num2"]

    if int(num2) > 0:
        
        answer = int(num1) * int(num2)
        return render(request, "multiplication.html", {"num1":num1, "num2": num2, "answer": answer})

    else:
        return render(request, 'multiplication.html', {'answer' : "cannot divide by zero"})


def getdivision(request):
    return render(request, 'division.html')

def division(request):
    num1 = request.GET['num1']
    num2 = request.GET['num2']
    answer = ""
    error = None

    try:
        answer = float(num1) / float(num2)
    except ZeroDivisionError:
        answer = 'can not divide by zero'
    except (ValueError, TypeError):
        answer = 'pls enter valid numbers'
    return render(request, 'division.html', {'num1': num1, 'num2': num2, 'answer': answer})
  

def getfloordivision(request):
    return render(request, 'floordivision.html')

def floordivision(request):
        num1 = request.GET["num1"]
        num2 = request.GET["num2"]
        answer = ""
        error = ""

        try:
            answer = int(num1) // int(num2)
        except ZeroDivisionError:
            answer = "Cannot divide by zero"
        except (ValueError, TypeError):
            answer = "Please enter valid numbers"

        return render(request, "floordivision.html", {"num1": num1, "num2": num2, "answer": answer, 'error' : error})

def getmodulo(request):
    return render(request, 'modulo.html')

def modulo(request):
    num1 = request.GET['num1']
    num2 = request.GET['num2']
    answer = ""
    error = ""

    try:
        answer = int(num1) % int(num2)
    except ZeroDivisionError:
        answer = 'can not modulo by zero '
    except TypeError:
        answer = 'ply enter valid number'

    return render(request, 'modulo.html', {'num1': num1, 'num2': num2, 'answer': answer})


def getexponent(request):
    return render(request, 'exponent.html')

def exponent(request):
    num1 = request.GET['num1']
    num2 = request.GET['num2']

    try:
        answer = int(num1) ** int(num2)
    except ZeroDivisionError:
        answer = 'cannot divide by zero'
    except TypeError:
        answer = 'ply enter valid number'
    return render(request, 'exponent.html', {'num1': num1, 'num2': num2, 'answer': answer})
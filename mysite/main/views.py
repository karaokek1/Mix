from django.shortcuts import render
from .forms import LoginForm, NumbersForm, RegisterForm
import datetime


USERS = {
    "admin": {"password": "1234", "role": "Адміністратор"},
    "user": {"password": "1111", "role": "Користувач"},
}

def login_view(request):
    message = ""

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            if username in USERS and USERS[username]["password"] == password:
                role = USERS[username]["role"]
                message = f"Вітаємо, {username}! Роль: {role}"
            else:
                message = "Неправильний логін або пароль"
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form, "message": message})



def numbers_view(request):
    result = None

    if request.method == "POST":
        form = NumbersForm(request.POST)
        if form.is_valid():
            a = form.cleaned_data["a"]
            b = form.cleaned_data["b"]
            c = form.cleaned_data["c"]
            action = form.cleaned_data["action"]

            if action == "min":
                result = min(a, b, c)
            elif action == "max":
                result = max(a, b, c)
            else:
                result = (a + b + c) / 3
    else:
        form = NumbersForm()

    return render(request, "numbers.html", {"form": form, "result": result})


def register_view(request):
    data = None

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form, "data": data})



def programmer_day_view(request):
    result = ""

    if request.method == "POST":
        year = int(request.POST.get("year"))
        date = datetime.datetime(year, 1, 1) + datetime.timedelta(days=255)
        result = date.strftime("%d %B (%A)")

    return render(request, "programmer_day.html", {"result": result})

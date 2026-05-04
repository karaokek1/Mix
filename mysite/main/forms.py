from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(label="Логін")
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")


class NumbersForm(forms.Form):
    a = forms.FloatField(label="Число 1")
    b = forms.FloatField(label="Число 2")
    c = forms.FloatField(label="Число 3")

    CHOICES = [
        ("min", "Мінімум"),
        ("max", "Максимум"),
        ("avg", "Середнє"),
    ]

    action = forms.ChoiceField(widget=forms.RadioSelect, choices=CHOICES)



class RegisterForm(forms.Form):
    first_name = forms.CharField(label="Ім'я")
    last_name = forms.CharField(label="Прізвище")
    age = forms.IntegerField(label="Вік")
    email = forms.EmailField(label="Email")

    gender = forms.ChoiceField(
        choices=[("M", "Чоловік"), ("F", "Жінка")],
        widget=forms.RadioSelect
    )

    address = forms.CharField(widget=forms.Textarea, label="Адреса")

    subscribe = forms.BooleanField(
        required=False,
        label="Підписка на новини"
    )
# Файл з функціями, які декоруємо
from decorators import log


@log
def add(a, b):
    return a + b


@log
def greet(name):
    return f"Привіт, {name}!"


add(3, 5)
greet("Іван")

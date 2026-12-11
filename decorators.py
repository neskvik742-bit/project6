# Файл з декоратором для логування

def log(func):
    def wrapper(*args, **kwargs):
        print(f"Виклик функції: {func.__name__}, аргументи: {args}")
        result = func(*args, **kwargs)  # викликаємо оригінальну функцію
        print(f"Отримано: {result}")    # виводимо повернутий результат
        return result
    return wrapper

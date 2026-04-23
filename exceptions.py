from functools import wraps
from requests.exceptions import RequestException, Timeout

def exception_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except Timeout:
            return f"Ошибка в {func.__name__}: превышено время ожидания"

        except RequestException as e:
            return f"Ошибка API в {func.__name__}: {str(e)}"

        except Exception as e:
            return f"Непредвиденная ошибка в {func.__name__}: {str(e)}"
    return wrapper
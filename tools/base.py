from functools import wraps
from requests.exceptions import RequestException, Timeout
from json import JSONDecodeError

HEADERS = {'User-Agent': "AI_Agent-Matmod-Project"}

def exception_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except Timeout:
            return f"Ошибка в {func.__name__}: превышено время ожидания"

        except RequestException as e:
            return f"Ошибка API в {func.__name__}: {str(e)}"

        except JSONDecodeError as e:
            return f"Ошибка чтения json: {str(e)}"

        except KeyboardInterrupt:
            return "Завершение работы"

        except Exception as e:
            return f"Непредвиденная ошибка в {func.__name__}: {str(e)}"
    return wrapper
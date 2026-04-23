from smolagents import tool
from .base import HEADERS, exception_call
import requests

@tool
@exception_call
def get_github_repo_stats(repo_id: str) -> str:
    """
    Получает основную статистику GitHub репозитория
    Args:
        repo_id: идентификатор репозитория в формате 'владелец/название' (например, 'psf/requests').
    """
    url = f"https://api.github.com/repos/{repo_id}"
    response = requests.get(url, headers=HEADERS, timeout=10)
    if response.status_code == 200:
        data = response.json()
        return (
            f"Репозиторий: {data['full_name']}\n"
            f"Описание: {data['description']}\n"
            f"Звезды: {data['stargazers_count']}\n"
            f"Основной язык: {data['language']}\n"
            f"Форки: {data['forks_count']}"
        )

    elif response.status_code == 404:
        return 'Ошибка: репозиторий не найден. Проверьте соответствие шаблону "владелец/репозиторий"'

    else:
        return f"Ошибка API: {response.status_code}"
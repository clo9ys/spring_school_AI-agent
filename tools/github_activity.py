from smolagents import tool
from .base import HEADERS, exception_call
import requests

@tool
@exception_call
def get_commit_activity(repo_id: str) -> str:
    """
    Проверяет дату последнего коммита в репозитории. Помогает понять, не заброшен ли проект.
    Args:
        repo_id: Идентификатор репозитория (например, 'facebook/react').
    """
    url = f"https://api.github.com/repos/{repo_id}/commits"
    params = {"per_page": 1}
    response = requests.get(url, headers=HEADERS, params=params, timeout=10)
    if response.status_code == 200:
        commits = response.json()
        if not commits:
            return "Коммиты не найдены"

        last_commit_date = commits[0]['commit']['commiter']['date']
        return f"Дата последнего коммита: {last_commit_date}"

    return f"Не удалось получить данные о коммитах, статус: {response.status_code}"

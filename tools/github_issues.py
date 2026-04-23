from smolagents import tool
from .base import HEADERS, exception_call
import requests


@tool
@exception_call
def get_recent_github_issues(repo_id: str) -> str:
    """
    Получает список из 5 последних открытых задач (issues) репозитория. Помогает понять текущие проблемы проекта
    Args:
        repo_id: идентификатор репозитория в формате 'владелец/название' (например, 'psf/requests').
    """
    url = f"https://api.github.com/repos/{repo_id}/issues"
    params = {"state": "open", "per_page": 10}
    response = requests.get(url, headers=HEADERS, params=params, timeout=10)
    if response.status_code == 200:
        issues = response.json()

        if not issues:
            return "В репозитории нет открытых задач"

        result = "Последние 10 задач:\n"

        for issue in issues:
            type_label = "PR" if "pull_request" in issue else "Issue"
            result += f"- [{type_label}] {issue['title']} (Создано: {issue['created_at']})\n"

        return result

    else:
        return f"Ошибка API: {response.status_code}"

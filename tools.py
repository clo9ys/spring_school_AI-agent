import requests
from smolagents import tool
from requests.exceptions import RequestException, Timeout

HEADERS = {'User-Agent': "AI_Agent-Matmod-Project"}

@tool
def get_github_repo_stats(repo_id: str) -> str:
    """
    Получает основную статистику GitHub репозитория
    Args:
        repo_id: идентификатор репозитория в формате 'владелец/название' (например, 'psf/requests').
    """
    url = f"https://api.github.com/repos/{repo_id}"
    try:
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

    except Timeout:
        return "Ошибка: превышено время ожидания ответа от GitHub"

    except RequestException as e:
        return f"Ошибка при запросе к API: {str(e)}"

    except Exception as e:
        return f"Непредвиденная ошибка: {str(e)}"


@tool
def get_recent_github_issues(repo_id: str) -> str:
    """
    Получает список из 5 последних открытых задач (issues) репозитория. Помогает понять текущие проблемы проекта
    Args:
        repo_id: идентификатор репозитория в формате 'владелец/название' (например, 'psf/requests').
    """
    url = f"https://api.github.com/repos/{repo_id}/issues"
    params = {"state": "open", "limit": 10}
    try:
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

    except Timeout:
        return "Ошибка: превышено время ожидания ответа от GitHub"

    except RequestException as e:
        return f"Ошибка при запросе к API: {str(e)}"

    except Exception as e:
        return f"Непредвиденная ошибка: {str(e)}"

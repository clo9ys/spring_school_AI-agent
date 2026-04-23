import json
from smolagents import tool
from .base import exception_call


@tool
@exception_call
def get_benchmark_data() -> str:
    """
    Загружает локальные данные об эталонных показателях популярных репозиториев.
    Помогает сравнить текущий проект с лидерами рынка
    """
    with open("data/benchmark_repos.json", "r", encoding='utf-8') as f:
        data = json.load(f)
        return json.dumps(data, ensure_ascii=False)

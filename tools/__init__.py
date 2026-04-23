from .github_stats import get_github_repo_stats
from .github_issues import get_recent_github_issues
from .github_activity import get_commit_activity
from .benchmark import get_benchmark_data

all_tools = [
    get_github_repo_stats,
    get_recent_github_issues,
    get_commit_activity,
    get_benchmark_data
]